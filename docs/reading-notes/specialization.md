# Domain, User & Modality Specialization

These papers specialize a model for users, repositories, or modalities. The condition used to generate weights can differ from the data the adapted model processes.

[Reading notes index](README.md) · [Comparison matrix](../comparison.md)

## Papers

- [Instant Personalized Large Language Model Adaptation via Hypernetwork](#profile-to-peft)
- [HyperAlign: Hypernetwork for Efficient Test-Time Alignment of Diffusion Models](#hyperalign)
- [Code2LoRA: Hypernetwork-Generated Adapters for Code Language Models under Software Evolution](#code2lora)
- [Prompt2Effect: Training-Free Image-to-Video Model Specialization via LoRA Generation](#prompt2effect)
- [LoRA-generating hypernetworks for efficient on-device LLM generative personalization](#personalization-hypernetwork)
- [In-Context Adapter Generation for Compositional Generalization in Large Audio Language Models](#audio-adapter-generation)
- [WASP: Continual Weight Adaptation for Streaming LLM Personalization](#wasp)
- [Text-Conditioned Low-Rank Adaptation of Time-Series Foundation Models for Multimodal Forecasting](#timeseries-text-conditioned-lora)

<a name="profile-to-peft"></a>

### Instant Personalized Large Language Model Adaptation via Hypernetwork

Profile-to-PEFT uses one hypernetwork to personalize a language model for users whose profiles were unseen during training.

- **Context source** — The generator receives an encoded user profile or a summary of past behavior. The personalized model receives the downstream request.
- **Carrier** — The hypernetwork outputs a user-specific parameter-efficient update, demonstrated with LoRA.
- **Runtime** — The generator is trained across users, then runs a forward pass for each new profile. Requests can reuse the adapter while the profile is current.

The personalization experiments compare inference-time prompting and per-user optimization, including OPPU, and stratify results by user activity. They test generalization given a profile. Producing that profile and deciding when it needs to be refreshed are separate system steps. [Paper](https://arxiv.org/abs/2510.16282) · [Full text](https://arxiv.org/html/2510.16282), §§5–6.

<a name="hyperalign"></a>

### HyperAlign: Hypernetwork for Efficient Test-Time Alignment of Diffusion Models

HyperAlign predicts low-rank changes to a diffusion denoiser to align its trajectory with a target reward.

- **Context source** — The hypernetwork uses the generation prompt and, in state-dependent variants, the current denoising state. Rewards and preference data supervise training.
- **Carrier** — The carrier is a low-rank update to the denoiser. The current image latent supplies conditioning for state-dependent generation.
- **Runtime** — The paper compares one update at initialization, periodic updates, and an update at every denoising step.

Tables 1 and 2 compare evaluation rewards and generation time for Stable Diffusion and FLUX. Stepwise generation can respond to the trajectory as it evolves, and the frequency of updates determines how much overhead it adds. [Paper](https://arxiv.org/abs/2601.15968) · [Full text](https://arxiv.org/html/2601.15968), Tables 1 and 2.

<a name="code2lora"></a>

### Code2LoRA: Hypernetwork-Generated Adapters for Code Language Models under Software Evolution

Code2LoRA generates repository-specific adapters and extends the approach to repositories that evolve commit by commit.

- **Context source** — The static version reads a repository snapshot. The evolutionary version reads an ordered stream of commit diffs. Ordinary code context can still enter the base model at the task level.
- **Carrier** — Both variants emit a repository LoRA. The evolutionary version keeps a GRU state that summarizes the processed diffs.
- **Runtime** — The static version compiles once and reuses the adapter. The evolutionary version updates its state as commits arrive and generates a refreshed adapter.

On the RepoPeftBench cross-repository evaluations, the static method reaches 63.8% exact match and the evolutionary method reaches 60.3%. Each result belongs to a separate track with a different repository-information protocol, so compare each against its own baselines. [Paper](https://arxiv.org/abs/2606.06492) · [Full text](https://arxiv.org/html/2606.06492), §6.

<a name="prompt2effect"></a>

### Prompt2Effect: Training-Free Image-to-Video Model Specialization via LoRA Generation

Prompt2Effect synthesizes an effect-specific adapter for an image-to-video model from a text description.

- **Context source** — The generator reads the desired visual effect and uses the frozen backbone weights to condition the layerwise prediction. The input image is supplied to the video model at inference.
- **Carrier** — The output is a LoRA for the effect. Training uses SVD to put reference low-rank updates in a common form.
- **Runtime** — A trained generator emits a new effect adapter in a single forward pass. The generated adapter can also initialize further tuning.

The Wan2.1-I2V experiments compare effect consistency and video quality with conventionally trained LoRA. The training-free deployment claim concerns creating a new adapter with the pretrained generator. Video denoising and initial generator training have their own costs. [Paper](https://doi.org/10.1007/978-3-032-37383-0_28) · [Full text](https://arxiv.org/html/2606.13971), Table 3.

<a name="personalization-hypernetwork"></a>

### LoRA-generating hypernetworks for efficient on-device LLM generative personalization

This work generates personalized LoRA on the device using shared components and the user's local text history.

- **Context source** — The device uses historical context tokens representing stable patterns in a user's writing or behavior.
- **Carrier** — The hypernetwork predicts a user-specific combination of trained adapter components. The design reuses weights from the target decoder-only backbone to limit extra storage.
- **Runtime** — Shared components are trained ahead of deployment. The device compiles the local context with forward computation and reuses the resulting adapter for generation.

On LaMP and LongLaMP generation tasks, the hypernetwork improves ROUGE-1 for the largest share of users across the tested methods. Fewer recurrent prompt tokens and the removal of on-device backpropagation affect different parts of the cost. Device latency and energy depend on the platform and context length. [Paper](https://arxiv.org/abs/2609.24979) · [Full text](https://arxiv.org/html/2609.24979), §5.5 and Figures 3–4.

<a name="audio-adapter-generation"></a>

### In-Context Adapter Generation for Compositional Generalization in Large Audio Language Models

T2L-ICAG adapts audio language models from the full token sequence of a task instruction to improve generalization to new combinations of known operations.

- **Context source** — Textual instruction tokens condition the generator. Audio is processed by the adapted model. SIFT-50M supplies the training instances.
- **Carrier** — A bidirectional transformer uses layer- and module-specific queries to emit LoRA factors. The conditioning preserves token-level structure in the instruction.
- **Runtime** — The hypernetwork generates adapters for the requested instruction. Different compositions of operations can produce different weights.

On Kimi-Audio, T2L-ICAG improves the relative performance score by nine points over rank-four static LoRA on tasks whose exact form is held out. The overlap partitions distinguish familiarity with individual operations from familiarity with the complete task. [Paper](https://arxiv.org/abs/2610.34413) · [Full text](https://arxiv.org/html/2610.34413), Tables 1 and 3.

<a name="wasp"></a>

### WASP: Continual Weight Adaptation for Streaming LLM Personalization

WASP maintains a per-user state that updates with streaming interactions and generates personalized adapters from it.

- **Context source** — The writer receives chronological user interactions and changing preferences. A hand-built profile is unnecessary for the recurrent mode.
- **Carrier** — A fixed set of latent user tokens stores the history. A user-specific LoRA derived from that state carries personalization into generation.
- **Runtime** — For each new interaction, state tokens attend to the newly encoded evidence. A forward update refreshes the user state and emits the current LoRA.

Table 1 reports random-split LaMP and LongLaMP results, while the continual experiments evaluate chronological streams. A fixed state bounds the dependence of update cost on prior history length. The retention of old preferences depends on what remains in that state. [Paper](https://arxiv.org/abs/2611.30134) · [Full text](https://arxiv.org/html/2611.30134), §6 and Table 1.

<a name="timeseries-text-conditioned-lora"></a>

### Text-Conditioned Low-Rank Adaptation of Time-Series Foundation Models for Multimodal Forecasting

C2LoRA-TS conditions a time-series forecaster on external text that may contain information absent from the numerical history.

- **Context source** — The generator takes text available at the forecast origin. The frozen time-series backbone separately receives the numerical series.
- **Carrier** — A frozen text encoder and a learned mapper produce a temporary LoRA for selected matrices of the forecaster.
- **Runtime** — The system generates an adapter for the current forecast and text. In the no-text case, it uses the original backbone forecast.

The Time-MMD study evaluates nine domains and three forecasting architectures. The paper reports lower aggregate error than the frozen and static-LoRA baselines for each architecture and seed. At deployment, time-stamping the text at the forecast origin is necessary to reproduce this evaluation condition. [Paper](https://arxiv.org/abs/2611.34206) · [Full text](https://arxiv.org/pdf/2611.34206), Figure 2 and Appendix D.
