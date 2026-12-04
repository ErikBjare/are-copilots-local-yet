<!--

Hey, you!
Are you reading this in the generated README.md? Then you're in the wrong place!

The template is `README.md.in` and the data is in `data/data.yaml`.

The README.md is generated using the following command: make

-->

# 🛠️ Are Copilots Local Yet?

Current trends and state of the art for using open & local LLM models as copilots to complete code, generate projects, act as shell assistants, automatically fix bugs, and more. Also a history: nothing is removed for being old.

📝 *Help keep this list relevant and up-to-date by [making edits][edit]!*

[edit]: https://github.com/ErikBjare/are-copilots-local-yet/edit/master/data/data.yaml

## Table of Contents

- [Summary](#-summary)
- [Background](#-background)
- [Completion](#-completion)
- [Editor Agents](#-editor-agents)
- [IDEs](#-ides)
- [CLI Agents](#-cli-agents)
- [Autonomous](#-autonomous)
- [Chat Interfaces](#-chat-interfaces)
- [Runtimes](#-runtimes)
- [Other](#-other)
- [Models](#-models)
- [Datasets](#-datasets)
- [Suggested Setup](#-suggested-setup)
- [History](#-history)
- [Stats](#-stats)

## 📋 Summary

**Yes, if you pick your hardware and expectations.** *(Written December 2026.)*

- **The tools are ready.** Completion, chat and full coding agents all run against a local model, and most open-source agents treat Ollama, llama.cpp or any OpenAI-compatible server as just another provider. Even the original went local: [VS Code chat accepts local models][vscode-byok].
- **The models are useful.** Open-weight models around 24-36B parameters can drive an agent on a single high-end consumer GPU or a Mac with enough memory. Small fill-in-the-middle models give fast completion on much less.
- **The gap is still there.** The strongest open-weight models need server-class memory, and cloud models keep a lead on long, open-ended tasks.

The other lesson of these years is churn. Of the 51 tools tracked here, 23 are active, 2 are slow-moving, 17 are abandoned, 9 are archived (stars and activity as of 2026-12-01).

[vscode-byok]: https://code.visualstudio.com/docs/agent-customization/model-providers

## 📚 Background

In 2021, GitHub released Copilot, which quickly became popular among devs. It was closed and cloud-hosted, and once LLMs that run on consumer machines became available it seemed only a matter of time before Copilot would go local. This list started in 2023 to track that.

What going local gets you:

- 🌐 Offline & private use
- ⚡ No network latency, rate limits or per-token bill
- 🎯 The ability to run models specialized for a particular language/task
- 🔒 [Constraining the LLM output](https://twitter.com/ErikBjare/status/1656731582001020928) to fit a particular format/syntax
- 🧊 A model that doesn't change or disappear under you

## How to read the tables

Tools are sorted by stars. 🐌 means no push in 4-12 months. Projects that are archived, superseded or without a push for 12 months are folded away under each table, and everything is in the [History](#-history). Activity is the latest push to the repository.

## 🧩 Completion

Editor extensions and servers that complete code using LLMs.

| Name | Editors | :star: | Released | Last activity | Notes |
| ---- | ------- | ------ | -------- | ------------- | ----- |
| [Tabby](https://github.com/TabbyML/tabby) 🐌 | vscode, vim, jetbrains | 33944 | 2023-09 | 2026-06 | Completes the cursor selection |
| [GitHub Copilot](https://github.com/github/copilot.vim) | vscode, vim | 11729 | 2021-06 | 2026-08 | The GitHub Original, not open-source. Local models (Ollama, BYOK) supported in VS Code chat. |
| [twinny](https://github.com/rjmacarthy/twinny) | vscode | 3712 | 2024-01 | 2026-11 | The most no-nonsense locally hosted AI code completion plugin for VS Code |
| [llama.vscode](https://github.com/ggml-org/llama.vscode) | vscode | 1564 | 2025-01 | 2026-11 | llama.cpp's own extension: FIM completion against a local llama.cpp server |
| [llm-vscode](https://github.com/huggingface/llm-vscode) | vscode | 1315 | 2023-06 | 2026-09 | Fork of Tabnine; renamed from huggingface-vscode, local completion via llm-ls |

<details>
<summary>7 inactive</summary>

| Name | Status | :star: | Released | Last activity | Notes |
| ---- | ------ | ------ | -------- | ------------- | ----- |
| [Fauxpilot](https://github.com/fauxpilot/fauxpilot) | abandoned | 14640 | 2022-09 | 2024-04 | Early local PoC |
| [turbopilot](https://github.com/ravenscroftj/turbopilot) | archived | 3757 | 2023-04 | 2023-09 | Completions with FIM support, inspired by fauxpilot |
| [Llama Coder](https://github.com/ex3ndr/llama-coder) | abandoned | 2080 | 2023-11 | 2024-05 | Uses Ollama |
| [WizardCoder-VSC](https://github.com/mzbac/wizardCoder-vsc) | abandoned | 147 | 2023-06 | 2023-08 | PoC, article available |
| [StarcoderEx](https://github.com/Lisoveliy/StarCoderEx) | archived | 98 | 2023-05 | 2024-04 | Completes the cursor selection |
| [LocalCompletion](https://github.com/lufixSch/LocalCompletion) | abandoned | 30 | 2023-11 | 2024-07 | Inline completion with support for any OpenAI compatible backend |
| [KoboldAIConnect](https://github.com/Phiality-dot/KoboldAIConnect-VSCODE) | abandoned |  | 2023-10 |  | Copilot clone using local KoboldAI backend — Upstream repository no longer resolves (404 on 2026-11-06); link kept as history |

</details>

## 💬 Editor Agents

Chat and agent extensions inside your editor.

| Name | Editors | :star: | Released | Last activity | Notes |
| ---- | ------- | ------ | -------- | ------------- | ----- |
| [Cline](https://github.com/cline/cline) | vscode | 72029 | 2024-07 | 2026-12 | Autonomous agent in VS Code; BYOK, local models via Ollama/LM Studio |
| [Kilo Code](https://github.com/Kilo-Org/kilocode) | vscode, jetbrains | 28176 | 2025-03 | 2026-12 | Open-source agentic platform built on the Cline/Roo lineage |
| [avante.nvim](https://github.com/avante-corp/avante.nvim) | vim | 18219 | 2024-08 | 2026-11 | Cursor-style Neovim plugin; provider-configurable, local backends supported |
| [CodeCompanion.nvim](https://github.com/olimorris/codecompanion.nvim) | vim | 6963 | 2023-12 | 2026-11 | Neovim AI plugin with chat, inline and agent modes; Ollama adapter |

<details>
<summary>8 inactive</summary>

| Name | Status | :star: | Released | Last activity | Notes |
| ---- | ------ | ------ | -------- | ------------- | ----- |
| [continue](https://github.com/continuedev/continue) | archived | 36599 | 2023-05 | 2026-11 | VSCode & JetBrains extension with chat, tab-autocomplete, and actions. — Final 2.0.0 released; README says no longer maintained and read-only (checked 2026-12-03). |
| [Roo Code](https://github.com/RooCodeInc/Roo-Code) | archived | 24235 | 2024-10 | 2026-05 | Cline fork that grew into a team-of-agents extension; archived 2026 |
| [Refact.AI](https://github.com/smallcloudai/refact) | archived | 3530 | 2023-10 | 2026-05 | Full self-hostable code completion, chat and training service, complete with VSCode extension. — Development moved to JegernOUTT/refact. |
| [rift](https://github.com/morph-labs/rift) | abandoned | 3051 | 2023-06 |  | VSCode extension. Lets you write code by chatting, makes your IDE agentic, AI engineer that works alongside you. — Upstream repository no longer resolves (404 on 2026-11-06); link kept as history |
| [gen.nvim](https://github.com/David-Kunz/gen.nvim) | abandoned | 1524 | 2023-10 | 2025-05 | Edit selection using custom prompts |
| [Privy](https://github.com/srikanth235/privy) | abandoned | 991 | 2024-01 | 2024-05 | A privacy-first coding assistant. |
| [uniteai](https://github.com/freckletonj/uniteai) | abandoned | 338 | 2023-08 | 2025-02 |  |
| [wingman](https://github.com/nvms/wingman) | archived | 70 | 2023-12 | 2024-06 | Prompts. Presets. Modes. |

</details>

## 💻 IDEs

Editors with built-in LLM support.

| Name | Editors | :star: | Released | Last activity | Notes |
| ---- | ------- | ------ | -------- | ------------- | ----- |
| [Zed](https://github.com/zed-industries/zed) | zed | 96138 | 2023-03 | 2026-12 | Native editor with Ollama/LM Studio providers and an agent panel |
| [Cursor](https://github.com/cursor/cursor) | vscode | 33372 | 2023-03 | 2026-05 | Fork of VSCode, not open-source — Closed source; the repository is only an issue tracker, so its push date says nothing. |

<details>
<summary>1 inactive</summary>

| Name | Status | :star: | Released | Last activity | Notes |
| ---- | ------ | ------ | -------- | ------------- | ----- |
| [Void](https://github.com/voideditor/void) | archived | 28695 | 2024-09 | 2026-06 | Open-source Cursor alternative (VSCode fork); archived 2026 |

</details>

## 🐚 CLI Agents

Terminal-based coding agents.

| Name | Editors | :star: | Released | Last activity | Notes |
| ---- | ------- | ------ | -------- | ------------- | ----- |
| [OpenCode](https://github.com/anomalyco/opencode) |  | 230440 | 2025-04 | 2026-12 | Provider-agnostic terminal agent with local provider support |
| [Codex CLI](https://github.com/openai/codex) |  | 136998 | 2025-04 | 2026-12 | OpenAI's terminal agent; --oss runs it against a local open-weight model |
| [Goose](https://github.com/aaif-goose/goose) |  | 57202 | 2024-08 | 2026-12 | Extensible local agent with MCP extensions; install, execute, edit, test |
| [aider](https://github.com/paul-gauthier/aider) 🐌 |  | 50338 | 2023-06 | 2026-05 | AI pair programming in your terminal, works well with pre-existing, larger codebases |
| [Qwen Code](https://github.com/QwenLM/qwen-code) |  | 31068 | 2025-06 | 2026-12 | Qwen's terminal agent, tuned for open-weight Qwen coder models |
| [Crush](https://github.com/charmbracelet/crush) |  | 29257 | 2025-05 | 2026-12 | Charm's glamorous terminal agent; any provider including local |
| [gptme](https://github.com/ErikBjare/gptme) |  | 4498 | ~2023-03 | 2026-12 | Supporting open models. Developed by me, @ErikBjare |

<details>
<summary>2 inactive</summary>

| Name | Status | :star: | Released | Last activity | Notes |
| ---- | ------ | ------ | -------- | ------------- | ----- |
| [Plandex](https://github.com/plandex-ai/plandex) | abandoned | 15934 | 2024-03 | 2025-10 | Plan-then-execute terminal agent aimed at large, real-world tasks |
| [mentat](https://github.com/biobootloader/mentat) | archived | 2534 | 2023-07 | 2025-01 | Mentat coordinates edits across multiple locations and files. |

</details>

## 🏭 Autonomous

Tools that try to generate projects/features from specification.

| Name | Editors | :star: | Released | Last activity | Notes |
| ---- | ------- | ------ | -------- | ------------- | ----- |
| [OpenHands](https://github.com/OpenHands/OpenHands) |  | 94688 | 2024-03 | 2026-12 | AI-driven development platform; runs locally or in sandboxed containers |
| [SWE-agent](https://github.com/SWE-agent/SWE-agent) |  | 20901 | 2024-04 | 2026-11 | Issue-to-patch research agent (NeurIPS 2024); works with any LM |

<details>
<summary>3 inactive</summary>

| Name | Status | :star: | Released | Last activity | Notes |
| ---- | ------ | ------ | -------- | ------------- | ----- |
| [gpt-engineer](https://github.com/AntonOsika/gpt-engineer) | archived | 54929 | 2023-06 | 2025-05 | Specify what you want it to build, the AI asks for clarification, and then builds it. |
| [gpt-pilot](https://github.com/Pythagora-io/gpt-pilot) | abandoned | 33631 | 2023-07 | 2026-06 | Very similar to gpt-engineer — Unmaintained. Shipped a credential stealer from 2025-08 to 2026-06: read the notice in its README before running. |
| [clippinator](https://github.com/ennucore/clippinator) | abandoned | 411 | 2023-04 | 2024-05 | Uses a team of agents to plan, write, debug, and test |

</details>

## 💭 Chat Interfaces

Chat interfaces with shell/REPL/notebook access.
Similar to/inspired by ChatGPT's "Advanced Data Analysis" feature (previously "Code Interpreter").

| Name | Editors | :star: | Released | Last activity | Notes |
| ---- | ------- | ------ | -------- | ------------- | ----- |
| [Open WebUI](https://github.com/open-webui/open-webui) |  | 159980 | 2023-10 | 2026-12 | Self-hosted chat UI for Ollama and OpenAI-compatible backends |
| [open-interpreter](https://github.com/KillianLucas/open-interpreter) |  | 69015 | ~2023-07 | 2026-12 | open-source, locally running implementation of OpenAI's Code Interpreter |

<details>
<summary>3 inactive</summary>

| Name | Status | :star: | Released | Last activity | Notes |
| ---- | ------ | ------ | -------- | ------------- | ----- |
| [octogen](https://github.com/dbpunk-labs/octogen) | abandoned | 280 | ~2023-09 | 2024-08 | Local Code Interpreter executing in Docker environment. |
| [terminal-x](https://github.com/davidfant/terminal-x) | abandoned | 36 | ~2021-09 | 2021-09 | Very early prototype that converts natural language into shell commands, unmaintained since Sept. 2021 |
| [DODA](https://github.com/agentcasa/doda) | abandoned |  |  |  | Electron based GUI for a local OpenAI Dev Assistant — Upstream repository no longer resolves (404 on 2026-11-06); link kept as history |

</details>

## 🔌 Runtimes

Local model servers.

| Name | Editors | :star: | Released | Last activity | Notes |
| ---- | ------- | ------ | -------- | ------------- | ----- |
| [ollama](https://github.com/jmorganca/ollama) |  | 188748 | 2023-08 | 2026-12 | Easily get up and running with large language models locally. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) |  | 136915 | 2023-03 | 2026-12 | C/C++ inference for GGUF models; the local backend behind many tools |
| [vLLM](https://github.com/vllm-project/vllm) |  | 97970 | 2023-06 | 2026-12 | High-throughput serving engine for open-weight models |

## 🧰 Other

Misc relevant useful tools.

*None active.*

<details>
<summary>2 inactive</summary>

| Name | Status | :star: | Released | Last activity | Notes |
| ---- | ------ | ------ | -------- | ------------- | ----- |
| [localpilot](https://github.com/danielgross/localpilot) | abandoned | 3328 | 2023-10 | 2024-02 | Utility for easily hosting models locally, for use with official Copilot extension using custom API endpoint. |
| [Clipboard Conqueror](https://github.com/aseichter2007/ClipboardConqueror) | abandoned | 444 | 2023-12 | 2025-01 | Copy-paste copilot alternative usable from any editor. No autocomplete, no integration; manual context management made easy. |

</details>

## 🤖 Models

Open-weight models relevant for local Copilot-use, most recent first.

| Name | Size | Languages | :star: | Released | Notes |
| ---- | ---- | --------- | ------ | -------- | ----- |
| [Qwen3.6 27B](https://huggingface.co/Qwen/Qwen3.6-27B) | 27B | Many | 2343 | 2026-04 |  |
| [Qwen3.6 35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | 35B (MoE, 3B active) | Many | 3222 | 2026-04 |  |
| [Devstral Small 2](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | 24B | Many | 690 | 2025-12 |  |
| [gpt-oss](https://huggingface.co/openai/gpt-oss-120b) | 20/120B (MoE) | Many | 5587 | 2025-08 | OpenAI's open-weight models; designed for single-GPU local inference |
| [Qwen3-Coder](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct) | 480B (35B active) | Many | 1397 | 2025-07 |  |
| [Devstral Small 2507](https://huggingface.co/mistralai/Devstral-Small-2507) | 24B | Many | 377 | 2025-07 | Mistral agentic coding model; runs on a single 24GB GPU |
| [Deepseek R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) | 671B | Many | 14501 | 2025-01 |  |
| [Qwen 2.5 Coder](https://github.com/QwenLM/Qwen2.5-Coder) | 32b | 92 different languages | 16875 | 2024-11 |  |
| [DeepSeek-Coder-V2](https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Instruct) | 16/236B (MoE, 2.4/21B active) | 338 | 719 | 2024-06 |  |
| [StarCoder2](https://huggingface.co/bigcode/starcoder2-15b) | 3/7/15B | 600+ | 684 | 2024-02 |  |
| [Phind CodeLlama v2](https://huggingface.co/Phind/Phind-CodeLlama-34B-v2) | 34B | Many | 837 | 2023-08 |  |
| [WizardCoder-Python](https://huggingface.co/WizardLM/WizardCoder-Python-34B-V1.0) | 7/13/34B | Python | 774 | 2023-08 |  |
| [WizardCoder](https://huggingface.co/WizardLM/WizardCoder-15B-V1.0) | 15B | 80+ | 761 | 2023-06 | Fine-tuning of Starcoder |
| [replit-v1-3b](https://huggingface.co/replit/replit-code-v1-3b) | 3B | 20+ | 748 | 2023-05 |  |
| [SantaCoder](https://huggingface.co/bigcode/santacoder) | 1.1B | Python, Java, JavaScript | 337 | 2023-04 | Tiny model selectively trained on 3 languages from 'The Stack' |

<details>
<summary>3 inactive</summary>

| Name | Status | Size | Languages | :star: | Released | Notes |
| ---- | ------ | ---- | --------- | ------ | -------- | ----- |
| [CodeLlama](https://github.com/facebookresearch/codellama) | archived | 7/13/34B | Many | 16191 | 2023-08 |  |
| [replit-glaive](https://huggingface.co/sahil2801/replit-code-instruct-glaive) | abandoned | 3B | 1? | 88 | 2023-07 | Small model fine-tuned on high-quality data with impressive performance. — Model page no longer resolves (401 on 2026-12-01); link kept as history |
| [Starcoder](https://github.com/bigcode-project/starcoder) | superseded by StarCoder2 | 15B | 80+ | 7497 | 2023-05 |  |

</details>

**Note:** due to the pace of new model releases, this section is doomed to be out of date.

## 📦 Datasets

Datasets relevant for training models.

| Name | Size | Languages | :star: | Released | Notes |
| ---- | ---- | --------- | ------ | -------- | ----- |
| [The Stack v2](https://huggingface.co/datasets/bigcode/the-stack-v2) | 67.5TB (raw) | 600+ | 737 | 2024-02 | Successor to The Stack; adds Software Heritage archive sources |

<details>
<summary>1 inactive</summary>

| Name | Status | Size | Languages | :star: | Released | Notes |
| ---- | ------ | ---- | --------- | ------ | -------- | ----- |
| [The Stack](https://huggingface.co/datasets/bigcode/the-stack) | superseded by The Stack v2 | 3TB/6TB | 358 | 1188 | 2022-10 | Excludes weak-copyleft licenses (MPL, LGPL, EGL) since v1.1 |

</details>

## 🚀 Suggested Setup

*December 2026. One way to get going; any of the tools above will do.*

1. **Runtime**: install [Ollama](https://ollama.com/) and pull a model that fits your memory, e.g. `ollama pull qwen3.6`.
2. **Chat/agent in the editor**: in VS Code, install the [Ollama extension](https://docs.ollama.com/integrations/vscode) and pick your model in Chat.
3. **Agent in the terminal**: point any of the [CLI agents](#-cli-agents) at it, e.g. `codex --oss`.
4. **Completion**: install [llama.vscode](https://github.com/ggml-org/llama.vscode), which sets up llama.cpp and picks a small fill-in-the-middle model for your VRAM.

## 📜 History

Every entry in this list, oldest first. `~` marks a repository creation date, used when the first release is unknown.

| Released | Name | Category | Status | Last activity | Status note |
| -------- | ---- | -------- | ------ | ------------- | ----------- |
| 2021-06 | [GitHub Copilot](https://github.com/github/copilot.vim) | Completion | active | 2026-08 |  |
| ~2021-09 | [terminal-x](https://github.com/davidfant/terminal-x) | Chat | abandoned | 2021-09 |  |
| 2022-09 | [Fauxpilot](https://github.com/fauxpilot/fauxpilot) | Completion | abandoned | 2024-04 |  |
| 2022-10 | [The Stack](https://huggingface.co/datasets/bigcode/the-stack) | Dataset | superseded by The Stack v2 | 2026-08 |  |
| 2023-03 | [llama.cpp](https://github.com/ggml-org/llama.cpp) | Runtime | active | 2026-12 |  |
| 2023-03 | [Cursor](https://github.com/cursor/cursor) | IDE | active | 2026-05 | Closed source; the repository is only an issue tracker, so its push date says nothing. |
| 2023-03 | [Zed](https://github.com/zed-industries/zed) | IDE | active | 2026-12 |  |
| ~2023-03 | [gptme](https://github.com/ErikBjare/gptme) | CLI agent | active | 2026-12 |  |
| 2023-04 | [SantaCoder](https://huggingface.co/bigcode/santacoder) | Model |  | 2023-10 |  |
| 2023-04 | [turbopilot](https://github.com/ravenscroftj/turbopilot) | Completion | archived | 2023-09 |  |
| 2023-04 | [clippinator](https://github.com/ennucore/clippinator) | Autonomous | abandoned | 2024-05 |  |
| 2023-05 | [replit-v1-3b](https://huggingface.co/replit/replit-code-v1-3b) | Model |  | 2023-07 |  |
| 2023-05 | [Starcoder](https://github.com/bigcode-project/starcoder) | Model | superseded by StarCoder2 | 2024-02 |  |
| 2023-05 | [StarcoderEx](https://github.com/Lisoveliy/StarCoderEx) | Completion | archived | 2024-04 |  |
| 2023-05 | [continue](https://github.com/continuedev/continue) | Editor agent | archived | 2026-11 | Final 2.0.0 released; README says no longer maintained and read-only (checked 2026-12-03). |
| 2023-06 | [WizardCoder](https://huggingface.co/WizardLM/WizardCoder-15B-V1.0) | Model |  | 2024-01 |  |
| 2023-06 | [gpt-engineer](https://github.com/AntonOsika/gpt-engineer) | Autonomous | archived | 2025-05 |  |
| 2023-06 | [aider](https://github.com/paul-gauthier/aider) | CLI agent | maintained-slowly | 2026-05 |  |
| 2023-06 | [llm-vscode](https://github.com/huggingface/llm-vscode) | Completion | active | 2026-09 |  |
| 2023-06 | [WizardCoder-VSC](https://github.com/mzbac/wizardCoder-vsc) | Completion | abandoned | 2023-08 |  |
| 2023-06 | [rift](https://github.com/morph-labs/rift) | Editor agent | abandoned |  | Upstream repository no longer resolves (404 on 2026-11-06); link kept as history |
| 2023-06 | [vLLM](https://github.com/vllm-project/vllm) | Runtime | active | 2026-12 |  |
| 2023-07 | [replit-glaive](https://huggingface.co/sahil2801/replit-code-instruct-glaive) | Model | abandoned |  | Model page no longer resolves (401 on 2026-12-01); link kept as history |
| ~2023-07 | [open-interpreter](https://github.com/KillianLucas/open-interpreter) | Chat | active | 2026-12 |  |
| 2023-07 | [gpt-pilot](https://github.com/Pythagora-io/gpt-pilot) | Autonomous | abandoned | 2026-06 | Unmaintained. Shipped a credential stealer from 2025-08 to 2026-06: read the notice in its README before running. |
| 2023-07 | [mentat](https://github.com/biobootloader/mentat) | CLI agent | archived | 2025-01 |  |
| 2023-08 | [CodeLlama](https://github.com/facebookresearch/codellama) | Model | archived | 2024-08 |  |
| 2023-08 | [WizardCoder-Python](https://huggingface.co/WizardLM/WizardCoder-Python-34B-V1.0) | Model |  | 2024-01 |  |
| 2023-08 | [ollama](https://github.com/jmorganca/ollama) | Runtime | active | 2026-12 |  |
| 2023-08 | [Phind CodeLlama v2](https://huggingface.co/Phind/Phind-CodeLlama-34B-v2) | Model |  | 2023-08 |  |
| 2023-08 | [uniteai](https://github.com/freckletonj/uniteai) | Editor agent | abandoned | 2025-02 |  |
| ~2023-09 | [octogen](https://github.com/dbpunk-labs/octogen) | Chat | abandoned | 2024-08 |  |
| 2023-09 | [Tabby](https://github.com/TabbyML/tabby) | Completion | maintained-slowly | 2026-06 |  |
| 2023-10 | [gen.nvim](https://github.com/David-Kunz/gen.nvim) | Editor agent | abandoned | 2025-05 |  |
| 2023-10 | [localpilot](https://github.com/danielgross/localpilot) | Other | abandoned | 2024-02 |  |
| 2023-10 | [Open WebUI](https://github.com/open-webui/open-webui) | Chat | active | 2026-12 |  |
| 2023-10 | [Refact.AI](https://github.com/smallcloudai/refact) | Editor agent | archived | 2026-05 | Development moved to JegernOUTT/refact. |
| 2023-10 | [KoboldAIConnect](https://github.com/Phiality-dot/KoboldAIConnect-VSCODE) | Completion | abandoned |  | Upstream repository no longer resolves (404 on 2026-11-06); link kept as history |
| 2023-11 | [LocalCompletion](https://github.com/lufixSch/LocalCompletion) | Completion | abandoned | 2024-07 |  |
| 2023-11 | [Llama Coder](https://github.com/ex3ndr/llama-coder) | Completion | abandoned | 2024-05 |  |
| 2023-12 | [wingman](https://github.com/nvms/wingman) | Editor agent | archived | 2024-06 |  |
| 2023-12 | [CodeCompanion.nvim](https://github.com/olimorris/codecompanion.nvim) | Editor agent | active | 2026-11 |  |
| 2023-12 | [Clipboard Conqueror](https://github.com/aseichter2007/ClipboardConqueror) | Other | abandoned | 2025-01 |  |
| 2024-01 | [Privy](https://github.com/srikanth235/privy) | Editor agent | abandoned | 2024-05 |  |
| 2024-01 | [twinny](https://github.com/rjmacarthy/twinny) | Completion | active | 2026-11 |  |
| 2024-02 | [StarCoder2](https://huggingface.co/bigcode/starcoder2-15b) | Model |  | 2024-06 |  |
| 2024-02 | [The Stack v2](https://huggingface.co/datasets/bigcode/the-stack-v2) | Dataset |  | 2026-08 |  |
| 2024-03 | [OpenHands](https://github.com/OpenHands/OpenHands) | Autonomous | active | 2026-12 |  |
| 2024-03 | [Plandex](https://github.com/plandex-ai/plandex) | CLI agent | abandoned | 2025-10 |  |
| 2024-04 | [SWE-agent](https://github.com/SWE-agent/SWE-agent) | Autonomous | active | 2026-11 |  |
| 2024-06 | [DeepSeek-Coder-V2](https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Instruct) | Model |  | 2024-08 |  |
| 2024-07 | [Cline](https://github.com/cline/cline) | Editor agent | active | 2026-12 |  |
| 2024-08 | [avante.nvim](https://github.com/avante-corp/avante.nvim) | Editor agent | active | 2026-11 |  |
| 2024-08 | [Goose](https://github.com/aaif-goose/goose) | CLI agent | active | 2026-12 |  |
| 2024-09 | [Void](https://github.com/voideditor/void) | IDE | archived | 2026-06 |  |
| 2024-10 | [Roo Code](https://github.com/RooCodeInc/Roo-Code) | Editor agent | archived | 2026-05 |  |
| 2024-11 | [Qwen 2.5 Coder](https://github.com/QwenLM/Qwen2.5-Coder) | Model |  | 2026-03 |  |
| 2025-01 | [Deepseek R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) | Model |  | 2025-03 |  |
| 2025-01 | [llama.vscode](https://github.com/ggml-org/llama.vscode) | Completion | active | 2026-11 |  |
| 2025-03 | [Kilo Code](https://github.com/Kilo-Org/kilocode) | Editor agent | active | 2026-12 |  |
| 2025-04 | [Codex CLI](https://github.com/openai/codex) | CLI agent | active | 2026-12 |  |
| 2025-04 | [OpenCode](https://github.com/anomalyco/opencode) | CLI agent | active | 2026-12 |  |
| 2025-05 | [Crush](https://github.com/charmbracelet/crush) | CLI agent | active | 2026-12 |  |
| 2025-06 | [Qwen Code](https://github.com/QwenLM/qwen-code) | CLI agent | active | 2026-12 |  |
| 2025-07 | [Devstral Small 2507](https://huggingface.co/mistralai/Devstral-Small-2507) | Model |  | 2025-08 |  |
| 2025-07 | [Qwen3-Coder](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct) | Model |  | 2025-08 |  |
| 2025-08 | [gpt-oss](https://huggingface.co/openai/gpt-oss-120b) | Model |  | 2025-08 |  |
| 2025-12 | [Devstral Small 2](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | Model |  | 2026-11 |  |
| 2026-04 | [Qwen3.6 27B](https://huggingface.co/Qwen/Qwen3.6-27B) | Model |  | 2026-11 |  |
| 2026-04 | [Qwen3.6 35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | Model |  | 2026-11 |  |
|  | [DODA](https://github.com/agentcasa/doda) | Chat | abandoned |  | Upstream repository no longer resolves (404 on 2026-11-06); link kept as history |

This list was [announced on Twitter][announce] in July 2023.

[announce]: https://twitter.com/ErikBjare/status/1681616666600394753

## 📈 Stats

Stargazers over time:

[![Stargazers over time](https://starchart.cc/ErikBjare/are-copilots-local-yet.svg)](https://starchart.cc/ErikBjare/are-copilots-local-yet)
