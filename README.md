# Amazon Ergo 1.0

Ergo is Amazon's first internally developed open-weight AI model. It is a 1.1 trillion parameter mixture-of-experts (MoE) model with 55 billion active parameters per token, built as an agentic reasoning model for software engineering, autonomous agent workflows, and professional work across business functions.

## Highlights

- **Open weights** on Hugging Face under `Amazon-FMR/Ergo`
- **1.1T total parameters**, 55B active per token (MoE)
- **Agentic focus:** designed for coding agents and multi-step, real-world work
- **Efficiency:** Amazon reports its base model is 19.6x more compute-efficient than Kimi K2 Base on code and 5.9x on documents
- **Available on Amazon Bedrock** as well as for self-hosting

## Model Overview

| Property | Value |
|---|---|
| Developer | Amazon |
| Architecture | Mixture-of-experts (MoE) |
| Total parameters | ~1.1 trillion |
| Active parameters per token | ~55 billion |
| Release | Version 1.0, December 2026 |
| Primary use cases | Software engineering, agentic workflows, enterprise tasks |
| Weight format | MXFP4 quantized weights available |

## Benchmarks

<table>
  <tr>
    <td><img src="assets/HYeKstuW0AECQtM.jpg" ></td>
    <td><img src="assets/HYeqzMfbMAAtl3b.jpg" ></td>
  </tr>
  <tr>
    <td><img src="assets/HYjrbq0XYAAnQto.jpg" ></td>
    <td><img src="assets/ysfl1x556p.png" ></td>
  </tr>
</table>

# Ergo Desktop

A desktop app for chatting with and running Amazon Ergo 1.0 on Windows, macOS, and Linux.

## Features

- Chat interface with conversation history, stored locally
- Coding mode with project folder access and file-diff previews
- Agent mode for multi-step tasks, with approval before each action
- Local or cloud inference, selectable per conversation
- Offline mode when a local model is installed

## Install

[View all releases](../../releases)

| Platform | Download | Run |
|---|---|---|
| **Windows x64** | [Amazon-Ergo-Setup-x64.7z](../../releases) | Run installer → launch Dots → sign in |
| **macOS Apple Silicon** | [Amazon-Ergo-macOS-arm64.dmg](../../releases) | Open DMG → drag to Applications → launch Dots → sign in |

## System Requirements

| | Cloud mode | Local mode |
|---|---|---|
| OS | Windows 11, macOS 14+, Ubuntu 22.04+ | Same |
| RAM | 8 GB | 512 GB+ (quantized weights) |
| Disk | 500 MB | ~600 GB free for model files |
| GPU | Not required | Multi-GPU workstation or server recommended |
| Network | Required | Only for the initial model download |

Local mode is intended for high-end workstations. Most PCs should use cloud mode.

## Getting Started

1. Install the app for your platform.
2. Sign in with an AWS account to use cloud mode, or choose **Local** to download the model.
3. Start a new chat or open a project folder.

## Local Model Setup

Open **Settings → Models → Download Ergo 1.0**. The app downloads the MXFP4 weights from the official Hugging Face repository and verifies their checksums before use. Downloads can be paused and resumed.

## Privacy

- Conversations are stored only on your device unless you enable sync.
- In cloud mode, prompts are sent to the selected Amazon endpoint. Review the provider's data terms before use.
- Local mode sends no data off your machine.

## Troubleshooting

- **Model fails to load:** Check available RAM and disk space against the requirements above.
- **Slow responses:** Lower the context length in Settings, or switch to cloud mode.
- **Sign-in fails:** Confirm your AWS account has access to Amazon Bedrock in your region.

## Links

- Model: [huggingface.co/Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)

## License

MIT
