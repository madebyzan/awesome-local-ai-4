<p align="center">
  <img src=".github/social-preview.png" alt="Awesome local AI: tools, apps and models for running AI on your own computer" width="100%">
</p>

# Awesome Local AI [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Link check](https://github.com/samedayai/awesome-local-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/samedayai/awesome-local-ai/actions/workflows/ci.yml)
[![MIT licence](https://img.shields.io/badge/licence-MIT-0b0f1a)](LICENSE)

> A curated list of the best tools, apps and models for running AI on your own PC, laptop or Mac. Beginner-friendly.

Running AI locally means it works offline, your files never leave your computer and there is no monthly bill. This list sticks to things that are actively maintained, actually useful on normal hardware, and explained in plain English. Every link is checked automatically every week.

**New to this?** Install one app from [Desktop apps](#desktop-apps), pick a model from [Models for low-VRAM PCs](#models-for-low-vram-pcs), and check what your computer can handle with the [hardware guides](#hardware-guides).

## Contents

- [Desktop apps](#desktop-apps)
  - [Web interfaces you host yourself](#web-interfaces-you-host-yourself)
- [Runtimes and engines](#runtimes-and-engines)
- [Models for low-VRAM PCs](#models-for-low-vram-pcs)
- [Image, audio and video locally](#image-audio-and-video-locally)
  - [Images](#images)
  - [Speech and voice](#speech-and-voice)
  - [Music](#music)
  - [Video](#video)
- [Coding assistants that run locally](#coding-assistants-that-run-locally)
- [Hardware guides](#hardware-guides)
- [Learn](#learn)
- [Contributing](#contributing)

## Desktop apps

Point-and-click apps: download, pick a model, chat. No terminal needed.

- [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) - Desktop app for chatting with your own documents (PDFs, notes, websites) using local or cloud models.
- [Jan](https://github.com/janhq/jan) - Open-source ChatGPT-style app that runs models 100% offline, with a built-in model hub.
- [Knovum](https://github.com/madebyzan/knovum) - Knowledge workspace that transcribes recordings, OCRs scans and indexes notes on your machine, then answers with citations to the exact page, paragraph or timestamp; macOS and Windows only, answers need a model you configure (a local Ollama endpoint works), and release builds send one anonymous app-start event per day unless you switch it off in Settings.
- [KoboldCpp](https://github.com/LostRuins/koboldcpp) - One-file program for running GGUF models with a chat and story-writing interface; popular for creative writing.
- [LM Studio](https://lmstudio.ai) - Polished free app for Windows, Mac and Linux: search Hugging Face, download a model and chat. Not open source, but [its CLI is](https://github.com/lmstudio-ai/lms).
- [Pinokio](https://github.com/pinokiocomputer/pinokio) - One-click installer and launcher for many open-source AI apps, so you skip the setup steps.
- [Strata](https://github.com/Niko1221/Strata) - Free one-click app that runs big mixture-of-experts models on modest hardware by sharing the work between GPU, RAM and SSD; the less memory you have, the slower it gets. ([our guide](https://samedayai.co/guides/strata?utm_source=github&utm_medium=awesome&utm_campaign=awesome-local-ai))
- [Text Generation WebUI](https://github.com/oobabooga/textgen) - Feature-rich app for local LLMs with many backends, extensions and fine control over settings.

### Web interfaces you host yourself

Run a ChatGPT-like site on your own machine that talks to Ollama, llama.cpp or any OpenAI-compatible server.

- [LibreChat](https://github.com/LibreChat-AI/LibreChat) - Self-hosted chat platform that mixes local models with cloud APIs, with accounts and agents.
- [Open WebUI](https://github.com/open-webui/open-webui) - The most popular self-hosted chat interface; works with Ollama out of the box and adds document chat, users and plugins.
- [SillyTavern](https://github.com/SillyTavern/SillyTavern) - Chat front end for power users, focused on characters and role-play, with deep prompt controls.

## Runtimes and engines

The software that actually runs the model. Most apps above use one of these under the hood.

- [ExLlamaV3](https://github.com/turboderp-org/exllamav3) - Fast inference library for NVIDIA GPUs with its own efficient quantisation format.
- [ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp) - A llama.cpp fork with extra quantisation types and CPU/hybrid speed-ups; for tinkerers.
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - The engine behind most local AI: runs GGUF models on CPUs, NVIDIA, AMD, Intel and Apple GPUs, with an OpenAI-compatible server.
- [llamafile](https://github.com/mozilla-ai/llamafile) - Packs a model and the runtime into a single file that runs on most computers with no install.
- [LocalAI](https://github.com/mudler/LocalAI) - Drop-in, OpenAI-compatible local server for text, images, voice and more.
- [Magnitude](https://github.com/magnitudedev/magnitude) - Engine that spreads a model across GPU, RAM and SSD so very large models can run on a single gaming PC, at reduced speed. ([our guide](https://samedayai.co/guides/magnitude?utm_source=github&utm_medium=awesome&utm_campaign=awesome-local-ai))
- [MLX LM](https://github.com/ml-explore/mlx-lm) - Run and fine-tune LLMs on Apple Silicon with Apple's [MLX](https://github.com/ml-explore/mlx) framework; often the fastest option on a Mac.
- [Ollama](https://github.com/ollama/ollama) - The easiest way to start: one command downloads and runs a model, with a local API other apps can use.
- [SGLang](https://github.com/sgl-project/sglang) - High-throughput serving framework; best when you serve many requests at once on a strong GPU.
- [Unsloth](https://github.com/unslothai/unsloth) - Fine-tune and run open models locally on a single GPU with less memory; also publishes popular GGUF builds on Hugging Face.
- [vLLM](https://github.com/vllm-project/vllm) - Production-grade inference server with excellent throughput; needs a capable GPU and is overkill for one person chatting.

## Models for low-VRAM PCs

Good free models for graphics cards with 8 GB or less, laptops and Macs with 16 GB. Download sizes are the 4-bit GGUF file and come from the Hugging Face file lists (see [what fits your machine](https://github.com/samedayai/can-my-pc-run-ai)). Always check each model's licence before commercial use.

**Fits fully in 4-8 GB of VRAM**

- [Gemma 4 E2B](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF) - Google's small model with image understanding; about 3.2 GB, runs even on CPU-only laptops.
- [Gemma 4 E4B](https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF) - A step up from E2B with vision; about 5.1 GB, comfortable on 8 GB cards.
- [Nanbeige 4.3 3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF) - Tiny agent-focused model with strong reported scores; about 2.8 GB, but its looped design makes it slower than its size suggests.
- [Phi-4 mini](https://huggingface.co/unsloth/Phi-4-mini-instruct-GGUF) - Microsoft's 3.8B model, good at reasoning for its size; about 2.5 GB.
- [Qwen 3.5 4B](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF) - Capable all-rounder for older cards and laptops; about 2.9 GB.
- [Qwen 3.5 9B](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF) - Noticeably smarter than the 4B models and still fits an 8 GB card at 4-bit; about 6 GB.

**Bigger, but run on 8-12 GB cards with 32 GB of system RAM**

These are mixture-of-experts models: only a few billion parameters work on each word, so they stay quick even when part of the model sits in normal RAM.

- [gpt-oss 20B](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) - OpenAI's open-weight reasoning model (3.6B active); about 12 GB.
- [Qwen 3.6 35B-A3B](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF) - Strong general and coding model with only 3B active parameters; about 22 GB.
- [Qwen3 Coder 30B-A3B](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF) - Coding specialist with 3B active parameters; about 18 GB.

Browse more on [Hugging Face (GGUF)](https://huggingface.co/models?library=gguf) or the [Ollama library](https://ollama.com/search).

## Image, audio and video locally

### Images

- [ComfyUI](https://github.com/Comfy-Org/ComfyUI) - Node-based app for image and video generation; the most flexible option and first to support new models.
- [InvokeAI](https://github.com/invoke-ai/InvokeAI) - Polished creative studio with a canvas, layers and inpainting.
- [stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp) - Image (and some video) models in pure C/C++, like llama.cpp for pictures; runs on modest hardware.
- [SwarmUI](https://github.com/mcmonkeyprojects/SwarmUI) - Friendly interface with a simple mode on top of a ComfyUI backend.

### Speech and voice

- [Chatterbox](https://github.com/resemble-ai/chatterbox) - Open-source text-to-speech with voice cloning from a short sample.
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) - Whisper speech-to-text up to several times faster with less memory, for Python users.
- [Fish Speech](https://github.com/fishaudio/fish-speech) - Multilingual text-to-speech and voice cloning.
- [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) - Tiny (82M) open-weight text-to-speech model with natural voices that runs fast even on a CPU.
- [Piper](https://github.com/OHF-Voice/piper1-gpl) - Fast, lightweight local text-to-speech, great for home automation and Raspberry Pi.
- [whisper.cpp](https://github.com/ggml-org/whisper.cpp) - OpenAI's Whisper speech-to-text in C/C++; transcribes offline on almost any computer.

### Music

- [ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) - Turns a text prompt into a full song with vocals on your own computer, from an 8 GB GPU. ([our guide](https://samedayai.co/guides/ace-music-flash?utm_source=github&utm_medium=awesome&utm_campaign=awesome-local-ai))
- [ACE-Step](https://github.com/ACE-Music/ACE-Step) - Open music-generation foundation model from the same team, with editing and remixing.

### Video

Video generation is the most demanding local task; expect 12-24 GB of VRAM and minutes per clip.

- [HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) - Tencent's open video generation model.
- [LTX-Video](https://github.com/Lightricks/LTX-Video) - Fast open video model designed to run on consumer GPUs.
- [Wan 2.2](https://github.com/Wan-Video/Wan2.2) - Open text-to-video and image-to-video models; smaller variants fit mid-range cards. Works in ComfyUI.

## Coding assistants that run locally

Editor and terminal assistants you can point at a local model (via Ollama, llama.cpp or LM Studio).

- [Aider](https://github.com/Aider-AI/aider) - AI pair programming in your terminal that edits files and makes git commits.
- [Cline](https://github.com/cline/cline) - Autonomous coding agent for VS Code and the terminal; supports local models through Ollama and LM Studio.
- [Context Mode](https://github.com/mksglu/context-mode) - Not an assistant itself: a free local plugin that keeps tool output out of your coding agent's context window, so long sessions don't run out of room. ([our guide](https://samedayai.co/guides/context-mode?utm_source=github&utm_medium=awesome&utm_campaign=awesome-local-ai))
- [Continue](https://github.com/continuedev/continue) - Open-source coding agent for VS Code and JetBrains with first-class local model support.
- [Goose](https://github.com/aaif-goose/goose) - Extensible open-source agent that can run commands, edit code and use tools, with any model.
- [llama.vscode](https://github.com/ggml-org/llama.vscode) - Lightweight code completion in VS Code from the llama.cpp team, designed for local models.
- [Qwen Code](https://github.com/QwenLM/qwen-code) - Terminal coding agent tuned for Qwen coder models, which also run locally.

## Hardware guides

- [Can my PC run AI?](https://samedayai.co/tools/can-my-pc-run-ai?utm_source=github&utm_medium=awesome&utm_campaign=awesome-local-ai) - Free checker: pick your GPU or Mac and see which models run, with download sizes and estimated speed. ([open source](https://github.com/samedayai/can-my-pc-run-ai))
- [llmfit](https://github.com/AlexsJones/llmfit) - Command-line tool that reads your CPU, RAM and GPU and ranks hundreds of models by fit and speed on your machine, with an option to benchmark real speeds. For people comfortable with a terminal.
- [GPU AI specs](https://github.com/samedayai/gpu-ai-specs) - VRAM and memory bandwidth for consumer GPUs and Apple Silicon as JSON and CSV.
- [Performance of llama.cpp on Apple Silicon](https://github.com/ggml-org/llama.cpp/discussions/4167) - Community benchmark thread comparing every M-series chip.
- [AI API pricing](https://github.com/samedayai/ai-api-pricing) - When local isn't enough: what the cloud APIs cost, with sources.

## Learn

- [GGUF on Hugging Face](https://huggingface.co/docs/hub/gguf) - What the GGUF file format is and how quantisation levels (Q4, Q8...) work.
- [Hugging Face LLM course](https://huggingface.co/learn/llm-course) - Free course on how language models work, from the basics.
- [Introduction to ggml](https://huggingface.co/blog/introduction-to-ggml) - How the library behind llama.cpp and whisper.cpp works, for the curious.
- [llama.cpp server docs](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) - Run a local OpenAI-compatible API that other apps can use.
- [LM Studio docs](https://lmstudio.ai/docs) - Getting started, the local server and running models offline.
- [Ollama docs](https://docs.ollama.com) - Install, run models, import GGUF files and use the API.
- [Open WebUI docs](https://docs.openwebui.com) - Setting up a private, self-hosted ChatGPT-style interface.
- [Unsloth docs](https://docs.unsloth.ai) - Practical guides to running and fine-tuning new open models, often on launch day.
- [Use any GGUF from Hugging Face with Ollama](https://huggingface.co/docs/hub/en/ollama) - One command to run models that aren't in the Ollama library.

## Contributing

Suggestions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first: in short, the project must be actively maintained, useful to people running AI on their own hardware, and described honestly in one line.

Maintained by [Same Day AI](https://samedayai.co/?utm_source=github&utm_medium=awesome&utm_campaign=awesome-local-ai), where we explain new AI tools in plain English the day they land. Projects are listed on merit; nobody pays to be included.

## Licence

[MIT](LICENSE) © Same Day AI. Project names and logos belong to their owners.
