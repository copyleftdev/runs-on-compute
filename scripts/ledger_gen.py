#!/usr/bin/env python3
"""Generator for "Runs on Compute" — TokenTip's living directory of the
open-source AI tools that burn inference, and how to fund the people who build
them.

Not another flat awesome-list: an opinionated, evidenced, categorized directory
generated from real GitHub signals. Every entry shows the project's OWN funding
links (Sponsors, Ko-fi, Open Collective, …) — the directory is useful and
even-handed first, which is what makes it citable rather than an ad. TokenTip is
the point of view, not the only road.

Emits crates/server/data/ledger.json for the server to render.
Public data only. Re-run monthly to keep it living.
"""
import json
import subprocess
import sys

CUTOFF = "2026-04-01"
OUT = "data/ledger.json"  # standalone repo: run from root
GEN_DATE = "2026-07-20"  # stamped into the page; bump on regeneration

TOPICS = ["llm", "ai-agents", "rag", "agents", "openai", "langchain",
          "llm-agent", "autonomous-agents", "llmops", "genai", "chatbot",
          "ai-tools", "llm-inference", "prompt-engineering", "ai"]

MEGA_ORGS = {
    "openai", "google", "google-research", "microsoft", "azure", "meta",
    "facebook", "facebookresearch", "aws", "amazon", "awslabs", "huggingface",
    "langchain-ai", "run-llama", "vercel", "cloudflare", "nvidia", "deepmind",
    "google-deepmind", "anthropics", "mistralai", "cohere-ai", "databricks",
    "elastic", "pytorch", "tensorflow", "apache", "kubernetes", "docker",
    "microsoft-research", "stability-ai", "salesforce", "ibm", "oracle",
}
# Hand-vetted exclusions — false positives the keyword filter can't catch:
# non-AI tools that merely carry an `ai` tag, and repos with a copied/mismatched
# FUNDING.yml (a fake "warm" signal). A living directory needs a human in the loop.
EXCLUDE = {
    "gitleaks/gitleaks",            # secrets scanner, not AI
    "blakeblackshear/frigate",      # security-camera NVR, local CV not LLM
    "jnMetaCode/agency-agents-zh",  # FUNDING.yml sponsors a different user
    # Off-brand for a trust/payments company that fights carding: tools whose
    # purpose is evading bot detection. (An AI scraper is fine; anti-detection
    # evasion is the line.)
    "CloakHQ/CloakBrowser",
    "vibheksoni/stealth-browser-mcp",
}

# Curation/star-farm patterns — high keyword score, no inference bill. Drop.
CURATION = {"awesome", "list", "papers", "curated", "roadmap", "handbook",
            "tutorial", "course", "book", "cheatsheet", "collection",
            "resources", "skills", "prompts", "prompt-list", "directory",
            "guide", "examples", "templates", "notebooks"}

# Categories, in priority order; first bucket whose keywords match wins.
CATEGORIES = [
    ("Inference engines & gateways",
     "Serve or route model calls — the maintainers here pay for GPUs or upstream API credit directly.",
     {"inference", "gateway", "router", "serving", "engine", "llama", "gguf",
      "vllm", "proxy", "openai-api", "endpoint"}),
    ("Agent frameworks & runtimes",
     "Orchestrate multi-step LLM calls — every run is inference the maintainer often foots during dev and CI.",
     {"agent", "agents", "agentic", "orchestration", "multi-agent", "autonomous",
      "swarm", "workflow", "crew"}),
    ("Coding agents & dev tools",
     "AI that writes, reviews, or drives your code — heavy per-invocation model spend.",
     {"cli", "shell", "devtools", "coding", "copilot", "code", "terminal",
      "editor", "ide", "review"}),
    ("RAG, memory & retrieval",
     "Embed, store, and retrieve for LLMs — embedding and query calls add up.",
     {"rag", "retrieval", "memory", "vector", "embeddings", "semantic-search",
      "knowledge"}),
    ("Chat & assistants",
     "Conversational UIs and assistants — user-facing inference at scale.",
     {"chat", "chatbot", "assistant", "conversational", "ui", "interface"}),
    ("Eval, observability & LLMOps",
     "Test, trace, and monitor model behaviour — evals are themselves inference runs.",
     {"eval", "evals", "observability", "monitoring", "tracing", "llmops",
      "benchmark", "testing", "guardrails"}),
]
FALLBACK = ("Everything else that runs on models",
            "Useful open-source tools built on top of AI inference.", set())

COMPUTE_KW = {
    "agent", "agents", "agentic", "llm", "llms", "rag", "inference", "openai",
    "anthropic", "claude", "gpt", "langchain", "llamaindex", "autonomous",
    "chatbot", "ai-agent", "prompt", "embeddings", "vector", "semantic-search",
    "coding-agent", "copilot", "eval", "evals", "fine-tuning", "llmops",
    "genai", "generative-ai", "ollama", "transformers", "multimodal", "whisper",
    "retrieval", "completions", "text-generation", "assistant", "gateway",
    "inference-engine", "serving",
}

GQL = """
query($q:String!){ search(query:$q, type:REPOSITORY, first:50){ nodes{
  ... on Repository{
    nameWithOwner url stargazerCount pushedAt isArchived isFork
    description homepageUrl
    primaryLanguage{ name }
    repositoryTopics(first:20){ nodes{ topic{ name } } }
    fundingLinks{ platform url }
    owner{ __typename login
      ... on User{ websiteUrl twitterUsername }
      ... on Organization{ websiteUrl } } } } } }
"""


def gh(q):
    r = subprocess.run(["gh", "api", "graphql", "-f", f"query={GQL}", "-F", f"q={q}"],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print(f"  ! {q!r}: {r.stderr[:100]}", file=sys.stderr)
        return []
    try:
        return json.loads(r.stdout)["data"]["search"]["nodes"]
    except Exception:
        return []


def words(repo):
    topics = [t["topic"]["name"].lower()
              for t in (repo.get("repositoryTopics") or {}).get("nodes", [])]
    desc = (repo.get("description") or "").lower()
    name = repo["nameWithOwner"].lower()
    return topics, desc, name, (set(topics)
                                | set(desc.replace("-", " ").split())
                                | set(name.replace("/", " ").replace("-", " ").split()))


def categorize(w):
    for name, blurb, kws in CATEGORIES:
        if kws & w:
            return name, blurb
    return FALLBACK[0], FALLBACK[1]


def score(repo, w):
    funding = repo.get("fundingLinks") or []
    is_user = (repo.get("owner") or {}).get("__typename") == "User"
    stars = repo.get("stargazerCount", 0)
    s = (35 if funding else 0) + min(28, len(COMPUTE_KW & w) * 8) + (16 if is_user else 6)
    s += 10 if 400 <= stars <= 12000 else (5 if 100 <= stars <= 40000 else 1)
    return s


def why(cat, w):
    line = next((b for n, b, _ in CATEGORIES if n == cat), FALLBACK[1])
    return line


def main():
    pool = {}
    for t in TOPICS:
        print(f"  sweep topic:{t}", file=sys.stderr)
        for repo in gh(f"topic:{t} stars:150..40000 pushed:>{CUTOFF} sort:stars"):
            if repo and repo.get("nameWithOwner") not in pool:
                pool[repo["nameWithOwner"]] = repo

    buckets = {}
    for repo in pool.values():
        if repo.get("isArchived") or repo.get("isFork"):
            continue
        if repo["nameWithOwner"] in EXCLUDE:
            continue
        owner = (repo.get("owner") or {}).get("login", "").lower()
        if owner in MEGA_ORGS or repo.get("stargazerCount", 0) < 150:
            continue
        topics, desc, name, w = words(repo)
        blob = " ".join(topics) + " " + desc + " " + name
        if any(c in blob for c in CURATION):        # drop star-farmed collections
            continue
        funding = repo.get("fundingLinks") or []
        if not funding and len(COMPUTE_KW & w) < 3:  # need real funding OR strong fit
            continue
        cat, _ = categorize(w)
        o = repo.get("owner") or {}
        entry = {
            "repo": repo["nameWithOwner"],
            "url": repo["url"],
            "owner": o.get("login", ""),
            "solo": o.get("__typename") == "User",
            "stars": repo.get("stargazerCount", 0),
            "lang": ((repo.get("primaryLanguage") or {}) or {}).get("name") or "",
            "desc": (repo.get("description") or "").strip(),
            "funding": [{"platform": f["platform"].lower(), "url": f["url"]} for f in funding],
            "site": o.get("websiteUrl") or repo.get("homepageUrl") or "",
            "x": o.get("twitterUsername") or "",
            "_score": score(repo, w),
        }
        buckets.setdefault(cat, []).append(entry)

    # Order categories as defined; cap entries per category for signal.
    order = [c[0] for c in CATEGORIES] + [FALLBACK[0]]
    cats = []
    total = 0
    for name in order:
        items = sorted(buckets.get(name, []), key=lambda e: e["_score"], reverse=True)[:10]
        for e in items:
            e.pop("_score", None)
        if items:
            blurb = next((b for n, b, _ in CATEGORIES if n == name), FALLBACK[1])
            cats.append({"name": name, "blurb": blurb, "entries": items})
            total += len(items)

    out = {"generated": GEN_DATE, "count": total, "categories": cats}
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print(f"\n  {total} entries across {len(cats)} categories → {OUT}")
    for c in cats:
        print(f"    {len(c['entries']):>2}  {c['name']}")


if __name__ == "__main__":
    main()
