# Runs on Compute [![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)

> The open-source AI tools that run on inference — and how to fund the people who build them.

Open source used to cost maintainers their time. It still does — but a second bill arrived, paid in **compute**: the agents, evals, and models these tools call every day. This is a curated, living directory of open-source projects that run on inference, and the people who quietly pay for it.

**Each project links its own funding first** — GitHub Sponsors, Ko-fi, Open Collective, wherever the maintainer already is. Support them however you can.

Published by **[TokenTip](https://tokentip.to)** — the way readers can fund a maintainer's compute directly, every fee shown. See the [rendered directory](https://tokentip.to/runs-on-compute). _Generated 2026-07-20 · 64 projects · refreshed monthly._

[![Fund the compute your work runs on](https://tokentip.to/badge/copyleftdev.svg?logo=1)](https://tokentip.to/@copyleftdev)

## Contents

- [Inference engines & gateways](#inference-engines-gateways)
- [Agent frameworks & runtimes](#agent-frameworks-runtimes)
- [Coding agents & dev tools](#coding-agents-dev-tools)
- [RAG, memory & retrieval](#rag-memory-retrieval)
- [Chat & assistants](#chat-assistants)
- [Eval, observability & LLMOps](#eval-observability-llmops)
- [Everything else that runs on models](#everything-else-that-runs-on-models)
- [Contributing](#contributing)
- [License](#license)

## Inference engines & gateways

> Serve or route model calls — the maintainers here pay for GPUs or upstream API credit directly.

- **[Josh-XT/AGiXT](https://github.com/Josh-XT/AGiXT)** 3.2k★ · `Python` — AGiXT is a dynamic AI Agent Automation Platform that seamlessly orchestrates instruction management and complex task execution across diverse AI providers. Combining adaptive memory, smart features, and a versatile plugin system, AGiXT delivers efficient and comprehensive AI solutions. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/Josh-XT)
- **[Michael-A-Kuykendall/shimmy](https://github.com/Michael-A-Kuykendall/shimmy)** 5.7k★ · `Rust` — ⚡ Pure-Rust WebGPU inference engine — OpenAI-API compatible, GGUF native, runs on any GPU. No Python. No llama.cpp. Single binary. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/Michael-A-Kuykendall)
- **[yamadashy/repomix](https://github.com/yamadashy/repomix)** 27.3k★ · `TypeScript` — 📦 Repomix is a powerful tool that packs your entire repository into a single, AI-friendly file. Perfect for when you need to feed your codebase to Large Language Models (LLMs) or other AI tools like Claude, ChatGPT, DeepSeek, Perplexity, Gemini, Gemma, Llama, Grok, and more. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/yamadashy)
- **[TheR1D/shell_gpt](https://github.com/TheR1D/shell_gpt)** 12.2k★ · `Python` — A command-line productivity tool powered by AI large language models like GPT-5, will help you accomplish your tasks faster and more efficiently. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/TheR1D)
- **[lyogavin/airllm](https://github.com/lyogavin/airllm)** 23.8k★ · `Jupyter Notebook` — AirLLM 70B inference with single 4GB GPU. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/lyogavin)
- **[langroid/langroid](https://github.com/langroid/langroid)** 4.1k★ · `Python` — Harness LLMs with Multi-Agent Programming. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/langroid)
- **[AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot)** 37.1k★ · `Python` — AI Agent Assistant & development framework that integrates lots of IM platforms, LLMs, plugins and AI feature, and can be your openclaw alternative. ✨. [![Open Collective](https://img.shields.io/badge/donate-Open%20Collective-2ea043?style=flat-square)](https://opencollective.com/astrbot)
- **[langchain4j/langchain4j](https://github.com/langchain4j/langchain4j)** 12.6k★ · `Java` — LangChain4j is an idiomatic, open-source Java library for building LLM-powered applications on the JVM. It offers a unified API over popular LLM providers and vector stores, and makes implementing tool calling (including MCP support), agents and RAG easy. It integrates seamlessly with enterprise Java frameworks like Quarkus and Spring Boot. [![Open Collective](https://img.shields.io/badge/donate-Open%20Collective-2ea043?style=flat-square)](https://opencollective.com/langchain4j)
- **[nguyenphutrong/quotio](https://github.com/nguyenphutrong/quotio)** 4.6k★ · `Swift` — Stop juggling AI accounts. Quotio is a beautiful native macOS menu bar app that unifies your Claude, Gemini, OpenAI, Qwen, and Antigravity subscriptions – with real-time quota tracking and smart auto-failover for AI coding tools like Claude Code, OpenCode, and Droid. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/nguyenphutrong)
- **[mcp-router/mcp-router](https://github.com/mcp-router/mcp-router)** 2.1k★ · `TypeScript` — A Unified MCP Server Management App (MCP Manager). [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/fjm2u)

## Agent frameworks & runtimes

> Orchestrate multi-step LLM calls — every run is inference the maintainer often foots during dev and CI.

- **[eugeniughelbur/obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain)** 3.4k★ · `Python` — Cross-CLI skill for Obsidian: turn your vault into a living AI-first second brain across Claude Code, Codex, Gemini, OpenCode, Antigravity, Hermes, and Pi. 45 commands - self-rewriting notes, hybrid semantic search, key-less web research, /obsidian-architect codebase docs, and scheduled agents that maintain the vault while you sleep. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/eugeniughelbur)
- **[kyegomez/swarms](https://github.com/kyegomez/swarms)** 7.0k★ · `Python` — The Enterprise-Grade Production-Ready Multi-Agent Orchestration Framework. Website: https://swarms.ai. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/kyegomez)
- **[Fosowl/agenticSeek](https://github.com/Fosowl/agenticSeek)** 26.6k★ · `Python` — Fully Local Manus AI. No APIs, No $200 monthly bills. Enjoy an autonomous agent that thinks, browses the web, and code for the sole cost of electricity. Also checkout AgenticSeek successor 3Toks! https://github.com/Fosowl/3toks. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/Fosowl)
- **[rohitg00/agentmemory](https://github.com/rohitg00/agentmemory)** 25.4k★ · `TypeScript` — #1 Persistent memory for AI coding agents based on real-world benchmarks. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/rohitg00)
- **[VoltAgent/voltagent](https://github.com/VoltAgent/voltagent)** 10.1k★ · `TypeScript` — AI Agent Engineering Platform built on an Open Source TypeScript AI Agent Framework. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/VoltAgent)
- **[PurpleAILAB/Decepticon](https://github.com/PurpleAILAB/Decepticon)** 4.9k★ · `Python` — Autonomous Hacking Agent for Red Team. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/PurpleCHOIms)
- **[openlit/openlit](https://github.com/openlit/openlit)** 2.6k★ · `TypeScript` — Open source platform for AI Engineering: OpenTelemetry-native LLM Observability, GPU Monitoring, Guardrails, Evaluations, Prompt Management, Vault, Playground. 🚀💻 Integrates with 50+ LLM Providers, VectorDBs, Agent Frameworks and GPUs. [![Open Collective](https://img.shields.io/badge/donate-Open%20Collective-2ea043?style=flat-square)](https://opencollective.com/openlit)
- **[2FastLabs/agent-squad](https://github.com/2FastLabs/agent-squad)** 7.7k★ · `Swift` — Flexible and powerful framework for managing multiple AI agents and handling complex conversations. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/2FastLabs)
- **[Nano-Collective/nanocoder](https://github.com/Nano-Collective/nanocoder)** 2.2k★ · `TypeScript` — An open coding agent for your terminal, built by a community collective rather than a company. Bring your own model, keep your code on your machine, and owe nothing to anyone. [![Open Collective](https://img.shields.io/badge/donate-Open%20Collective-2ea043?style=flat-square)](https://opencollective.com/nano-collective)
- **[neuron-core/neuron-ai](https://github.com/neuron-core/neuron-ai)** 2.0k★ · `PHP` — The Agentic Framework of the PHP ecosystem to build production-ready AI driven applications. Connect components (LLMs, Tools, vector DBs, memory) to agents that interact with your data and UI. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/neuron-core)

## Coding agents & dev tools

> AI that writes, reviews, or drives your code — heavy per-invocation model spend.

- **[matt1398/claude-devtools](https://github.com/matt1398/claude-devtools)** 3.7k★ · `TypeScript` — The missing DevTools for Claude Code — inspect session logs, tool calls, token usage, subagents, and context window in a visual UI. Free, open source. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/matt1398)
- **[diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)** 21.8k★ · `TypeScript` — Never stop coding. Free MIT AI gateway: one endpoint, 268+ providers (50+ free), 500+ models — Claude, GPT, Gemini, Kimi K3, GLM, DeepSeek. Works with Claude Code, Codex, Cursor, Cline & Copilot. Quota-aware auto-fallback, RTK+Caveman compression saves 15-95% tokens, MCP/A2A, multimodal, Desktop/PWA. Built by 500+ contributors. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/diegosouzapw)
- **[sirmalloc/ccstatusline](https://github.com/sirmalloc/ccstatusline)** 11.9k★ · `TypeScript` — 🚀 Beautiful highly customizable statusline for Claude Code CLI with powerline support, themes, and more. [![Buy Me a Coffee](https://img.shields.io/badge/donate-Buy%20Me%20a%20Coffee-2ea043?style=flat-square)](https://buymeacoffee.com/sirmalloc)
- **[mufeedvh/code2prompt](https://github.com/mufeedvh/code2prompt)** 7.5k★ · `Rust` — A CLI tool to convert your codebase into a single LLM prompt with source tree, prompt templating, and token counting. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/mufeedvh/code2prompt)
- **[1186258278/OpenClawChineseTranslation](https://github.com/1186258278/OpenClawChineseTranslation)** 3.8k★ · `JavaScript` — 🦞 OpenClaw (Clawdbot/Moltbot) 汉化版 - 开源个人 AI 助手中文版 | Claude/ChatGPT LLM 接入 | WhatsApp/Telegram/Discord 多平台 | 每小时自动同步 | CLI + Dashboard 全中文 | 全流程搭建教程，以及排错指南！. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/1186258278/OpenClawChineseTranslation)
- **[jgravelle/jcodemunch-mcp](https://github.com/jgravelle/jcodemunch-mcp)** 2.0k★ · `Python` — Cut AI token costs 95%+ on code exploration. The leading MCP server for precise, symbol-level GitHub code retrieval via tree-sitter AST. Works with Claude Code, Cursor & any MCP client. 313B+ tokens saved. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/jgravelle/jcodemunch-mcp)
- **[decolua/9router](https://github.com/decolua/9router)** 22.8k★ · `JavaScript` — Unlimited FREE AI coding. Connect Claude Code, Codex, Cursor, Cline, Copilot, Antigravity to FREE Claude/GPT/Gemini via 40+ providers. Auto-fallback, RTK -40% tokens, never hit limits. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/decolua/9router)
- **[Helicone/helicone](https://github.com/Helicone/helicone)** 6.0k★ · `TypeScript` — 🧊 Open source LLM observability platform. One line of code to monitor, evaluate, and experiment. YC W23 🍓. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/Helicone/helicone)
- **[assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui)** 11.2k★ · `TypeScript` — Typescript/React Library for AI Chat💬🚀. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/assistant-ui/assistant-ui)
- **[CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp)** 12.7k★ · `C#` — Unity MCP acts as a bridge between AI assistants and your Unity Editor. Give your LLM tools to manage assets, control scenes, edit scripts, and automate tasks within Unity. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/CoplayDev/unity-mcp)

## RAG, memory & retrieval

> Embed, store, and retrieve for LLMs — embedding and query calls add up.

- **[rag-web-ui/rag-web-ui](https://github.com/rag-web-ui/rag-web-ui)** 3.1k★ · `TypeScript` — RAG Web UI is an intelligent dialogue system based on RAG (Retrieval-Augmented Generation) technology. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/JohannLai)
- **[ScrapeGraphAI/Scrapegraph-ai](https://github.com/ScrapeGraphAI/Scrapegraph-ai)** 28.5k★ · `Python` — Python scraper based on AI. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/ScrapeGraphAI)
- **[ConardLi/easy-dataset](https://github.com/ConardLi/easy-dataset)** 14.7k★ · `JavaScript` — A powerful tool for creating datasets for LLM fine-tuning 、RAG and Eval. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/ConardLi/easy-dataset)
- **[RyanCodrai/turbovec](https://github.com/RyanCodrai/turbovec)** 13.6k★ · `Python` — A vector index built on TurboQuant, written in Rust with Python bindings. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/RyanCodrai/turbovec)
- **[datawhalechina/all-in-rag](https://github.com/datawhalechina/all-in-rag)** 9.7k★ · `Python` — 🔍大模型应用开发实战一：RAG 技术全栈指南，在线阅读地址：https://datawhalechina.github.io/all-in-rag/. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/datawhalechina/all-in-rag)
- **[neo4j-labs/llm-graph-builder](https://github.com/neo4j-labs/llm-graph-builder)** 5.0k★ · `Jupyter Notebook` — Neo4j graph construction from unstructured data using LLMs. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/neo4j-labs/llm-graph-builder)
- **[agentset-ai/agentset](https://github.com/agentset-ai/agentset)** 2.0k★ · `TypeScript` — The open-source RAG platform: built-in citations, deep research, 22+ file formats, partitions, MCP server, and more. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/agentset-ai/agentset)
- **[aws-samples/aws-genai-llm-chatbot](https://github.com/aws-samples/aws-genai-llm-chatbot)** 1.4k★ · `TypeScript` — A modular and comprehensive solution to deploy a Multi-LLM and Multi-RAG powered chatbot (Amazon Bedrock, Anthropic, HuggingFace, OpenAI, Meta, AI21, Cohere, Mistral) using AWS CDK on AWS. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/aws-samples/aws-genai-llm-chatbot)
- **[cactus-compute/cactus](https://github.com/cactus-compute/cactus)** 5.5k★ · `C++` — Tiny AI for tiny devices. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/cactus-compute/cactus)
- **[SakanaAI/doc-to-lora](https://github.com/SakanaAI/doc-to-lora)** 781★ · `Python` — Hypernetworks that update LLMs to remember factual information. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/SakanaAI/doc-to-lora)

## Chat & assistants

> Conversational UIs and assistants — user-facing inference at scale.

- **[OvidijusParsiunas/deep-chat](https://github.com/OvidijusParsiunas/deep-chat)** 3.7k★ · `TypeScript` — Fully customizable AI chatbot component for your website. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/OvidijusParsiunas)
- **[leon-ai/leon](https://github.com/leon-ai/leon)** 17.4k★ · `TypeScript` — 🧠 Leon is your open-source personal assistant. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/louistiti)
- **[baptisteArno/typebot.io](https://github.com/baptisteArno/typebot.io)** 10.2k★ · `TypeScript` — 💬 Typebot is a powerful chatbot builder that you can self-host. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/baptisteArno)
- **[BlinkDL/ChatRWKV](https://github.com/BlinkDL/ChatRWKV)** 9.5k★ · `Python` — ChatRWKV is like ChatGPT but powered by RWKV (100% RNN) language model, and open source. [![Ko-fi](https://img.shields.io/badge/donate-Ko--fi-2ea043?style=flat-square)](https://ko-fi.com/rwkv_lm)
- **[vynect/venom](https://github.com/vynect/venom)** 6.6k★ · `TypeScript` — Venom is a high-performance system developed with JavaScript to create a bot for WhatsApp, support for creating any interaction, such as customer service, media sending, sentence recognition based on artificial intelligence and all types of design architecture for WhatsApp. [![Ko-fi](https://img.shields.io/badge/donate-Ko--fi-2ea043?style=flat-square)](https://ko-fi.com/orkestral)
- **[nonebot/nonebot2](https://github.com/nonebot/nonebot2)** 7.6k★ · `Python` — 跨平台 Python 异步聊天机器人框架 / Asynchronous multi-platform chatbot framework written in Python. [![Open Collective](https://img.shields.io/badge/donate-Open%20Collective-2ea043?style=flat-square)](https://opencollective.com/nonebot)
- **[HuLaSpark/HuLa](https://github.com/HuLaSpark/HuLa)** 7.5k★ · `Vue` — 🍀 A cross-platform instant messaging desktop application with exceptional performance built on Rust + Vue3, compatible with Windows, macOS, Linux, Android, and iOS（一款基于Rust+Vue3极致性能的跨平台即时通讯桌面应用，兼容Windows、MacOS、Linux、Android、IOS）. [![Open Collective](https://img.shields.io/badge/donate-Open%20Collective-2ea043?style=flat-square)](https://opencollective.com/HuLaSpark)
- **[Cog-Creators/Red-DiscordBot](https://github.com/Cog-Creators/Red-DiscordBot)** 5.6k★ · `Python` — A multi-function Discord bot. [![Patreon](https://img.shields.io/badge/donate-Patreon-2ea043?style=flat-square)](https://patreon.com/Red_Devs)
- **[TelegramBots/Telegram.Bot](https://github.com/TelegramBots/Telegram.Bot)** 3.6k★ · `C#` — .NET Client for Telegram Bot API. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/wiz0u)
- **[father-bot/chatgpt_telegram_bot](https://github.com/father-bot/chatgpt_telegram_bot)** 5.5k★ · `Python` — 💬 Telegram bot with ChatGPT & Claude Python-based, using OpenAI's API. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/father-bot/chatgpt_telegram_bot)

## Eval, observability & LLMOps

> Test, trace, and monitor model behaviour — evals are themselves inference runs.

- **[traceloop/openllmetry](https://github.com/traceloop/openllmetry)** 7.3k★ · `Python` — Open-source observability for your GenAI or LLM application, based on OpenTelemetry. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/traceloop/openllmetry)
- **[Kiln-AI/Kiln](https://github.com/Kiln-AI/Kiln)** 5.0k★ · `Python` — Build, Evaluate, and Optimize AI Systems. Includes evals, RAG, agents, fine-tuning, synthetic data generation, dataset management, MCP, and more. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/Kiln-AI/Kiln)
- **[bionic-gpt/bionic-gpt](https://github.com/bionic-gpt/bionic-gpt)** 2.3k★ · `Rust` — Bionic is an on-premise replacement for ChatGPT, offering the advantages of Generative AI while maintaining strict data confidentiality. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/bionic-gpt/bionic-gpt)
- **[langfuse/langfuse](https://github.com/langfuse/langfuse)** 31.5k★ · `TypeScript` — 🪢 Open source AI engineering platform: LLM evals, observability, metrics, prompt management, playground, datasets. Integrates with OpenTelemetry, LangChain, OpenAI SDK, LiteLLM, and more. 🍊YC W23. [![on GitHub](https://img.shields.io/badge/support-on%20GitHub-2ea043?style=flat-square)](https://github.com/langfuse/langfuse)

## Everything else that runs on models

> Useful open-source tools built on top of AI inference.

- **[simonw/llm](https://github.com/simonw/llm)** 12.2k★ · `Python` — Access large language models from the command-line. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/simonw)
- **[0xNyk/council-of-high-intelligence](https://github.com/0xNyk/council-of-high-intelligence)** 3.7k★ · `Shell` — Structured multi-perspective deliberation for hard decisions. Run full councils, focused triads, or duo debates across Claude Code, Codex, Gemini CLI, and OpenCode. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/0xNyk)
- **[MadsLorentzen/ai-job-search](https://github.com/MadsLorentzen/ai-job-search)** 24.4k★ · `TypeScript` — The job search that runs on your machine. AI job application framework built on Claude Code: evaluate postings, tailor CVs, write cover letters, prep interviews. Fork it and own it. [![Ko-fi](https://img.shields.io/badge/donate-Ko--fi-2ea043?style=flat-square)](https://ko-fi.com/madslorentzen)
- **[AsyncFuncAI/deepwiki-open](https://github.com/AsyncFuncAI/deepwiki-open)** 17.4k★ · `Python` — Open Source DeepWiki: AI-Powered Wiki Generator for GitHub/Gitlab/Bitbucket Repositories. Join the discord: https://discord.gg/gMwThUMeme. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/AsyncFuncAI)
- **[567-labs/instructor](https://github.com/567-labs/instructor)** 13.6k★ · `Python` — structured outputs for llms. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/jxnl)
- **[lightningpixel/modly](https://github.com/lightningpixel/modly)** 4.3k★ · `TypeScript` — Desktop app to generate 3D models from images using local AI — runs entirely on your GPU. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/lightningpixel)
- **[GetBindu/Bindu](https://github.com/GetBindu/Bindu)** 7.8k★ · `Python` — Bindu: The identity, communication, and payments layer for AI agents. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/GetBindu)
- **[DayuanJiang/next-ai-draw-io](https://github.com/DayuanJiang/next-ai-draw-io)** 33.7k★ · `TypeScript` — A next.js web application that integrates AI capabilities with draw.io diagrams. This app allows you to create, modify, and enhance diagrams through natural language commands and AI-assisted visualization. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/DayuanJiang)
- **[dolthub/dolt](https://github.com/dolthub/dolt)** 23.9k★ · `Go` — Dolt – Git for Data. [![GitHub Sponsors](https://img.shields.io/badge/donate-GitHub%20Sponsors-2ea043?style=flat-square)](https://github.com/dolthub)
- **[AI4Finance-Foundation/FinGPT](https://github.com/AI4Finance-Foundation/FinGPT)** 20.9k★ · `Jupyter Notebook` — FinGPT: Open-Source Financial Large Language Models!  Revolutionize 🔥    We release the trained model on HuggingFace. [![Donate](https://img.shields.io/badge/donate-Donate-2ea043?style=flat-square)](paypal.me/Hongyang)

## Contributing

Know an open-source project that **runs on compute** and **accepts funding**? Open a pull request — or open an issue with the repo link. Inclusion criteria: genuinely calls model inference (not a link collection), active, and has a real funding link. We exclude mega-corp repos (they don't need tips) and tools whose purpose is evading detection.

Maintain something here and want readers to fund your **compute** directly? [Claim a TokenTip page](https://tokentip.to) and add the badge.

## License

[CC0-1.0](LICENSE) — public domain. Share it, fork it, build on it.
