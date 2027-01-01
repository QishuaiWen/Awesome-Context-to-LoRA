# Task, Skill & Behavior Conditioning

These papers turn task descriptions, skills, policies, examples, or feedback into changes in behavior. Compare what the generator reads with the supervision used to train it.

[Reading notes index](README.md) · [Comparison matrix](../comparison.md)

## Papers

- [In-Context Meta LoRA Generation](#icm-lora)
- [Text-to-LoRA: Instant Transformer Adaption](#text-to-lora)
- [LoRA-Gen: Specializing Large Language Model via Online LoRA Generation](#lora-gen)
- [Zhyper: Factorized Hypernetworks for Conditioned LLM Fine-Tuning](#zhyper)
- [Learn-to-learn on Arbitrary Textual Conditioning: A Hypernetwork-Driven Meta-gated LLM](#learn-to-learn)
- [FAAST: Forward-Only Associative Learning via Closed-Form Fast Weights for Test-Time Supervised Adaptation](#faast)
- [Good Agentic Friends Do Not Just Give Verbal Advice: They Can Update Your Weights](#agentic-weight-updates)
- [Prompt2Fingerprint: Plug-and-Play LLM Fingerprinting via Text-to-Weight Generation](#prompt2fingerprint)
- [LatentSkill: From In-Context Textual Skills to In-Weight Latent Skills for LLM Agents](#latentskill)
- [Skill-to-LoRA: From Using Skills to Learning Behaviors for Token-Efficient LLM Agents](#skill-to-lora)
- [Parametric Skills](#parametric-skills)
- [Compliance2LoRA: Personalizable On-Demand Safety Alignment on Arbitrary Policy Subsets via Hypernetwork-Generated LoRA Adapters](#compliance2lora)
- [MoEGen: Mixture-of-Experts for Instance-Adaptive LoRA Generation](#moegen)
- [KV-Skill: Forging Expertise in the Model's Native Language](#kv-skill)
- [Learning to Predict Distributions over Weight Updates for Test-Time Adaptation](#predict-weight-updates)
- [HyperThink: Text-to-Parameter Hypernetworks for Efficient Reasoning](#hyperthink)
- [Predicting Steering Vectors and Adapter Weights for Few-Shot Author-Style Transfer](#style-adapter-prediction)
- [DIAL: Steerable Language Models with Distilled Instruction-Adherence Levels](#dial)
- [SKILL2STEER: One-Pass Hypernetwork for Mapping Natural-Language Skills to Low-Rank Post-Block Activation Shifts](#skill2steer)
- [vSFT: Learning to Verbally Tune Agents at Test Time](#vsft)
- [PICLAlign: Safety Alignment for Parametric In-Context Learning](#piclalign)
- [LoRA Parameter Generation: What Works and What Comes Next](#lora-parameter-generation)
- [HyperLoRA: Efficient Cross-task Generalization via Constrained Low-Rank Adapters Generation](#hyperlora)
- [LoRAGen: Structure-Aware Weight Space Learning for LoRA Generation](#loragen-structure-aware)
- [PrimeTTT: Priming Test-Time Training for LLMs via Meta-Learned Initialization](#primettt)

<a name="icm-lora"></a>

### In-Context Meta LoRA Generation

ICM-LoRA compresses a library of task adapters into a conditional variational autoencoder that learns shared structure across adapter weights.

- **Context source** — Task vectors condition generation. The reconstruction experiments describe using CLIP-encoded task descriptions, and the method overview also discusses task vectors derived from examples.
- **Carrier** — A conditional decoder combines the task vector with a sampled latent code to generate LoRA factors for the matching backbone.
- **Runtime** — The generator is trained on existing adapters. A task adapter is generated at deployment and reused on inputs for that task.

Tables 1 and 2 evaluate generated adapters on Florence-2 visual tasks and Llama-3-8B language-modeling subsets. These experiments primarily measure reconstruction for tasks represented in the adapter library. Storage savings depend on the size and rank of the library being replaced. [Paper](https://arxiv.org/abs/2501.17635) · [Full text](https://arxiv.org/html/2501.17635), Tables 1 and 2.

<a name="text-to-lora"></a>

### Text-to-LoRA: Instant Transformer Adaption

Text-to-LoRA converts natural-language task descriptions into LoRA adapters in a single hypernetwork forward pass.

- **Context source** — A short task description conditions the generator. Training uses either pretrained task LoRAs as reconstruction targets or downstream supervised examples.
- **Carrier** — The hypernetwork takes task, layer, and module embeddings and emits standard low-rank factors for a frozen Transformer.
- **Runtime** — Generation happens at the task level. The same weights serve multiple instances, including when the generator receives a description of a new task.

Table 2 tests zero-shot generation on 10 held-out benchmark tasks. The benchmark measures task specialization from descriptions, with performance depending on the relation between the new task and the training tasks. [Paper](https://arxiv.org/abs/2506.06105) · [Full text](https://arxiv.org/html/2506.06105), Table 2.

<a name="lora-gen"></a>

### LoRA-Gen: Specializing Large Language Model via Online LoRA Generation

LoRA-Gen turns a system prompt into a small model's task adapter by using a larger cloud model to combine low-rank experts.

- **Context source** — A system prompt defines the task. The specialized edge model receives the subsequent user inputs.
- **Carrier** — Layerwise meta tokens from the cloud model control a mixture of LoRA experts. The resulting low-rank update can be merged into the edge model.
- **Runtime** — The cloud model generates weights on demand at task switch time, and the edge model reuses them across requests.

The reasoning and agent benchmarks evaluate task performance under different cloud and edge pairings. The inference-time analysis separates cloud preparation from edge execution, so the benefit depends on how many requests reuse the resulting adapter. [Paper](https://proceedings.mlr.press/v267/xiao25e.html) · [Full text](https://arxiv.org/html/2506.11638), §4.3.

<a name="zhyper"></a>

### Zhyper: Factorized Hypernetworks for Conditioned LLM Fine-Tuning

Zhyper factorizes a text-conditioned hypernetwork to lower the parameter cost of emitting LoRA adapters.

- **Context source** — Written conditions describe tasks, styles, or cultural preferences. The cultural-alignment evaluation also includes conditions held out during training.
- **Carrier** — The factorized generator shares parameters across conditions and emits a standard LoRA for the selected condition.
- **Runtime** — After generator training, each condition produces an adapter that can serve multiple requests.

The cultural-alignment results table compares text-conditioned generation with role prompts, culture-specific LoRA, and Text-to-LoRA, including held-out cultures. The scores measure agreement with the benchmark's reference responses under the supplied descriptions. [Paper](https://arxiv.org/abs/2510.19733) · [Full text](https://arxiv.org/html/2510.19733), §3.2.

<a name="learn-to-learn"></a>

### Learn-to-learn on Arbitrary Textual Conditioning: A Hypernetwork-Driven Meta-gated LLM

MeGan makes a single language model responsive to natural-language conditions by letting a hypernetwork set its feed-forward gates.

- **Context source** — The hypernetwork reads descriptions of tasks, domains, personas, styles, or other evaluated conditions.
- **Carrier** — Its output is the beta parameter in the backbone's SwiGLU blocks. Changing beta changes the feed-forward nonlinearity.
- **Runtime** — The model generates a gate for the active condition and can reuse it while the condition remains fixed.

The paper evaluates low-resource and unseen conditions across several task families, including held-out personas and styles described in Table 3. The generator depends on a backbone equipped with the meta-gating interface. [Paper](https://proceedings.mlr.press/v306/ji26i.html) · [Full text](https://arxiv.org/html/2605.01973), §6.5.

<a name="faast"></a>

### FAAST: Forward-Only Associative Learning via Closed-Form Fast Weights for Test-Time Supervised Adaptation

FAAST compiles support examples into a fixed-size matrix so later queries can use the task information without replaying the examples.

- **Context source** — A classifier pairs inputs with labels. For language models, hidden states at consecutive token positions form key–value pairs at each adapted layer.
- **Carrier** — Each layer stores associations in a fast-weight matrix. A residual readout, trained once across tasks, maps its output back into the language model.
- **Runtime** — A closed-form solve computes the fast weights from the support set. The backbone and readout stay fixed during adaptation. Later queries reuse the matrices without test-time backpropagation.

In the one-shot SST-2 experiment with GPT-2 XL, FAAST reached 78.5% accuracy and in-context learning reached 59.6%. The zero-shot model scored 74.3%, so the improvement over the unadapted model was 4.2 percentage points. [Paper](https://arxiv.org/abs/2605.04651) · [Full text](https://arxiv.org/html/2605.04651), §§4.1–4.2, §5.2 and Table 3. [Code](https://github.com/baoguangsheng/faast)

<a name="agentic-weight-updates"></a>

### Good Agentic Friends Do Not Just Give Verbal Advice: They Can Update Your Weights

TFlow passes information from sender agents to a receiver as query-specific weight updates.

- **Context source** — The sender models process the current query under their assigned roles. Their hidden activations provide the communication signal.
- **Carrier** — A learned mapper converts sender activations into LoRA factors for the receiver. The method aggregates updates from multiple senders. [§§3.3–3.4](https://arxiv.org/html/2605.13839#S3.SS3)
- **Runtime** — Each query triggers a new update. The receiver uses that temporary adaptation while generating its answer.

In the three-agent Qwen3-4B experiment, the paper reports up to 83.27% fewer processed tokens and up to 4.6 times the inference speed of text communication, with competitive accuracy on four of five benchmarks. Those are best-case savings across the measured tasks, and the mapper targets a specific receiver architecture. [Paper](https://arxiv.org/abs/2605.13839) · [Full text](https://arxiv.org/html/2605.13839), §4.2 and Table 1.

<a name="prompt2fingerprint"></a>

### Prompt2Fingerprint: Plug-and-Play LLM Fingerprinting via Text-to-Weight Generation

Prompt2Fingerprint amortizes model fingerprint insertion by generating a reusable weight update from a textual fingerprint specification.

- **Context source** — A description of the fingerprint conditions the generator. Verification queries are used later to test whether the fingerprint is present.
- **Carrier** — A transformer conditions on token-level embeddings of the specification and predicts blocks of LoRA parameters. [§3.2](https://arxiv.org/html/2605.18474#S3.SS2)
- **Runtime** — One forward generation produces an adapter for a given fingerprint. The adapter can be loaded again for the same specification.

Table 1 measures fingerprint insertion success across several model families and sizes. Separate evaluations assess task performance and resilience to the model transformations tested in the paper. [Paper](https://arxiv.org/abs/2605.18474) · [Full text](https://arxiv.org/html/2605.18474), §4.2 and Table 1.

<a name="latentskill"></a>

### LatentSkill: From In-Context Textual Skills to In-Weight Latent Skills for LLM Agents

LatentSkill compiles a textual skill into a reusable adapter for an agent.

- **Context source** — The compiler reads the full skill document. Reconstruction and completion teach text retention, while skill-guided teacher trajectories supervise action selection.
- **Carrier** — A skill-specific LoRA is generated by a shared hypernetwork. It can be loaded and scaled independently.
- **Runtime** — The agent loads a precompiled adapter for the selected skill and reuses it while active. The main experiments use a fixed mapping from tasks to skills.

On Qwen3-8B, ALFWorld success improves over in-context skill prompting by 21.4 percentage points on seen tasks and 13.4 points on unseen tasks. The separate experiments on skill composition measure specific adapter pairings. [Paper](https://arxiv.org/abs/2606.06087) · [Full text](https://arxiv.org/html/2606.06087), Table 1 and the skill composition experiments.

<a name="skill-to-lora"></a>

### Skill-to-LoRA: From Using Skills to Learning Behaviors for Token-Efficient LLM Agents

Skill-to-LoRA distills the behavior elicited by a complete skill prompt into a separately trained adapter for that skill.

- **Context source** — A teacher sees the full skill file and generates demonstrations. The student uses task requests and interaction history to learn the resulting behavior.
- **Carrier** — Each skill has a separate LoRA trained on its skill-guided demonstrations.
- **Runtime** — Demonstration generation and supervised training run offline. The agent dynamically loads a previously trained adapter during the task.

Section 5.1 reports a 5.2 percentage point pass-rate gain over full skill text on the evaluated SWE-Skills-Bench subset and a 6.6% reduction in per-step token cost. The wrong-skill and generic-adapter controls in Section 5.2 show that choosing the adapter matters. [Paper](https://arxiv.org/abs/2606.16769) · [Full text](https://arxiv.org/html/2606.16769), §§5.1–5.2.

<a name="parametric-skills"></a>

### Parametric Skills

Parametric Skills learns to generate LoRA modules that capture both the contents of a skill and how to use it in an agent workflow.

- **Context source** — The generator reads skill documents. Supervision includes skill reconstruction, single- and multi-turn use, and long-horizon coding traces collected with OpenCode.
- **Carrier** — Each skill compiles to a separate LoRA. The generated modules can be stored and managed independently.
- **Runtime** — Each skill can be compiled once and loaded as needed. In the online variant, feedback guides revisions to the skill text. The system recompiles the revised skill and merges updates from solved tasks into a shared adapter.

On SkillEval with Qwen3-8B, the generated skills score 48.89 compared with 18.05 for SHINE under the same OpenCode harness and execution budget. SkillEval measures application in that environment, while the reconstruction experiment measures what the adapter retains. [Paper](https://arxiv.org/abs/2606.30015) · [Full text](https://arxiv.org/html/2606.30015), Table 2 and Figure 4.

<a name="compliance2lora"></a>

### Compliance2LoRA: Personalizable On-Demand Safety Alignment on Arbitrary Policy Subsets via Hypernetwork-Generated LoRA Adapters

Compliance2LoRA conditions a shared generator on selected policy subsets to adapt a reasoning model on demand.

- **Context source** — The generator receives natural-language policies and a selection identifying the rules active for the current configuration.
- **Carrier** — It emits a policy-conditioned LoRA for the target reasoning model.
- **Runtime** — A new policy configuration can be compiled on demand. Requests with the same configuration can reuse its adapter.

The policy-masking and unseen-subset experiments compare how different configurations affect empirical compliance on the tested prompts. The results concern the policy sets, model sizes, and evaluation criteria used in the paper. [Paper](https://arxiv.org/abs/2607.27594) · [Full text](https://arxiv.org/html/2607.27594), §4.

<a name="moegen"></a>

### MoEGen: Mixture-of-Experts for Instance-Adaptive LoRA Generation

MoEGen routes among compact expert codes to generate instance-specific LoRA weights.

- **Context source** — The input embedding conditions the router, alongside the destination layer and weight-matrix identity.
- **Carrier** — Expert codes drive generation of low-rank factors. The layer update combines routed A factors with a learned B factor.
- **Runtime** — Top-k routing and adapter generation run for each input. The source model remains frozen at inference.

The commonsense reasoning suite tests the generated adapters across three backbones. The cross-domain ablation in Section 4.4 varies the size of the code pool. The created object is an instance-specific update applied to the source model. [Paper](https://arxiv.org/abs/2608.03275) · [Full text](https://arxiv.org/html/2608.03275), §4.4.

<a name="kv-skill"></a>

### KV-Skill: Forging Expertise in the Model's Native Language

KV-Skill gives a frozen language model a shared interface for reading external skill operators.

- **Context source** — A registration path starts from written skills, while a reward-learning path uses task outcomes and can operate without authored skill text.
- **Carrier** — The carrier is a factorized external operator and a learned interface shared across tasks for each backbone. Loading an operator consumes no additional prompt positions.
- **Runtime** — Registration or reward learning prepares the operator offline. In deployment, operators are loaded as needed.

Section 4.1 reports Qwen3.5-4B LiveMath accuracy of 77.2 for the registered operator, 52.0 for the matched SkillOpt text, and 64.5 for SoftSkill. Reward-trained operators use a separate learning protocol, so matched comparisons keep supervision and parameter budgets aligned. [Paper](https://arxiv.org/abs/2608.05475) · [Full text](https://arxiv.org/html/2608.05475), §4.1.

<a name="predict-weight-updates"></a>

### Learning to Predict Distributions over Weight Updates for Test-Time Adaptation

This work predicts a distribution over LoRA updates from a single query, allowing test-time ensembling over adapted models.

- **Context source** — The current query conditions the hypernetwork. Held-out-query experiments test whether adaptations transfer across related requests.
- **Carrier** — The hypernetwork produces a distribution over low-rank updates, using regression or combinations of learned LoRA components. Inference can use the mean or sample multiple updates.
- **Runtime** — One forward computation parameterizes the distribution per query. Sampling more weights increases the number of adapted generations without a test-time optimization loop.

Figure 4 compares weight sampling and token sampling across five models and seven benchmarks. The comparison depends on the sampling and decoding budgets, including the generations required for each set of sampled adapters. [Paper](https://arxiv.org/abs/2610.01934) · [Full text](https://arxiv.org/html/2610.01934), §5.3 and Figure 4.

<a name="hyperthink"></a>

### HyperThink: Text-to-Parameter Hypernetworks for Efficient Reasoning

HyperThink learns to encode some of a teacher's long-form reasoning benefit in a parameter update generated from the current question.

- **Context source** — A question is the runtime input. Correct responses from the backbone's thinking mode supervise training.
- **Carrier** — The main setup emits query-specific bias updates constrained by a vector-quantized codebook. The shared codebook supports multiple distinct updates.
- **Runtime** — The generator runs once per question. The adapted model then emits a short solution and answer.

The reasoning results compare accuracy and output length across thinking and low-budget settings, with detailed AIME results in Appendix D. Full-budget thinking remains stronger in difficult settings, and each new question still incurs an update-generation pass. [Paper](https://arxiv.org/abs/2610.03039) · [Full text](https://arxiv.org/html/2610.03039), §4.2 and Appendix D.

<a name="style-adapter-prediction"></a>

### Predicting Steering Vectors and Adapter Weights for Few-Shot Author-Style Transfer

This study predicts how to steer a language model toward an author's style from a few scientific abstracts.

- **Context source** — Three reference abstracts represent each author. Topic-matched neutral text helps control for differences in content.
- **Carrier** — The predictor can emit a steering vector or LoRA weights. The experiments also include a directly constructed activation direction.
- **Runtime** — An author-level intervention can be computed once and reused to write abstracts from different outlines.

The seen- and unseen-author evaluation measures style, topic preservation, and writing quality separately. Per-author fine-tuning can increase style match while hurting fluency. The experiments cover abstracts, so the portability of an intervention to other genres remains a separate question. [Paper](https://doi.org/10.18653/2026.wnut-1.17) · [Full text](https://arxiv.org/html/2610.03163), §6.

<a name="dial"></a>

### DIAL: Steerable Language Models with Distilled Instruction-Adherence Levels

DIAL learns a reusable steering mechanism that lets users control the strength of instruction adherence during generation.

- **Context source** — The method uses the instruction, a target adherence level, and the model's current hidden state. On-policy distillation uses a frozen teacher with classifier-free guidance.
- **Carrier** — A lightweight adapter produces a closed-form edit to hidden activations, using a classifier-derived control signal.
- **Runtime** — The shared adapter can be applied to new instructions without fitting a new module. Its intervention changes during token-by-token decoding.

Concept scores rise with requested adherence on the held-out concepts evaluated in the paper. Response fluency is measured separately, so a higher concept score need not mean a better response overall. [Paper](https://arxiv.org/abs/2610.31438) · [Full text](https://arxiv.org/html/2610.31438), §4.

<a name="skill2steer"></a>

### SKILL2STEER: One-Pass Hypernetwork for Mapping Natural-Language Skills to Low-Rank Post-Block Activation Shifts

SKILL2STEER compiles natural-language skills into compact activation shifts and tests what those shifts carry.

- **Context source** — Skill documents condition the compiler. The evaluation also deliberately supplies mismatched skills and pooled skills.
- **Carrier** — The hypernetwork emits low-rank shifts added to decoder block outputs.
- **Runtime** — The shifts can be generated ahead of time, loaded during retrieval steps, or averaged into a shared bundle.

On the seven-dataset SearchQA evaluation, the paper reports 37.9 exact match. In Table 5, a wrong skill and an averaged bundle perform similarly to the routed skill, while a same-norm random direction falls to baseline. These controls support a learned retrieval behavior in this setting and leave the fidelity of individual skill procedures unresolved. [Paper](https://arxiv.org/abs/2611.04497) · [Full text](https://arxiv.org/html/2611.04497), Tables 3 and 5.

<a name="vsft"></a>

### vSFT: Learning to Verbally Tune Agents at Test Time

vSFT turns a supervisor's verbal feedback after failed attempts into weight updates that change the agent's next attempt.

- **Context source** — A supervisor reads failed trajectories and produces feedback. The generator conditions on task instructions, demonstrations, and a bounded history of recent feedback.
- **Carrier** — The hypernetwork generates trial-specific LoRA factors. The feedback history is retained as explicit input for subsequent compilation. [§3.1](https://arxiv.org/html/2611.34440#S3.SS1)
- **Runtime** — The system prompt and demonstrations produce an initial LoRA before the first trial. After a failure, the hypernetwork uses supervisor feedback to replace the LoRA without gradient updates.

Tables 2 and 4 compare vSFT with Reflexion and gradient-based approaches on ALFWorld and WebShop. The feedback-to-weight step is a forward computation. Total adaptation time also includes failed rollouts and supervisor inference. [Paper](https://arxiv.org/abs/2611.34440) · [Full text](https://arxiv.org/html/2611.34440), §4 and Tables 2 and 4.

<a name="piclalign"></a>

### PICLAlign: Safety Alignment for Parametric In-Context Learning

PICLAlign studies how to preserve a model’s refusal behavior when a new document changes its weights.

- **Context source** — During alignment, the model receives adapters generated from sampled documents. Refusal examples train the safety behavior, while question–answer examples help preserve the model’s ability to use the document.
- **Carrier** — PICLAlign-L learns one reusable safety LoRA. PICLAlign-H fine-tunes the hypernetwork that produces document LoRAs.
- **Runtime** — For each new document, the L variant combines its adapter with the safety LoRA. The H variant generates an aligned adapter in one step.

On D2L-Gemma2-2B-IT, PICLAlign-L reduced mean attack success from 35.7% to 0.0% across six conditions pairing WildGuardTest, DirectHarm or DAN prompts with SQuAD or ICA documents. The mean utility score across SQuAD, ROPES, HotpotQA-L and 2Wiki-L went from 53.1 to 52.8. [Paper](https://arxiv.org/abs/2612.31772) · [Full text](https://arxiv.org/html/2612.31772), §3.2, §4.1 and Table 3.

<a name="lora-parameter-generation"></a>

### LoRA Parameter Generation: What Works and What Comes Next

The authors test whether a generator uses the supplied task description by changing the description while keeping the evaluation examples fixed.

- **Context source** — Text-to-LoRA and LoRAGen read task descriptions. DnD reads examples from the task. A separate set of experiments gives source documents to [SHINE](memory.md#shine) and [Generative Adapter](memory.md#generative-adapter).
- **Carrier** — The study compares generated LoRAs and low-rank updates. One baseline averages 220 adapters fine-tuned separately on the training tasks.
- **Runtime** — The generator produces an adapter for each condition. The Text-to-LoRA test compares the correct description, a description from another task, and random text on the same held-out tasks.

On 36 unseen Super-Natural Instructions tasks with Qwen3-1.7B-Base, [Text-to-LoRA](#text-to-lora) averaged 54.10% exact match with the correct description, 54.45% with another task’s description, and 55.37% with random text. In this experiment, the average score barely changed when the description was wrong. A single accuracy score would have hidden that result. [Paper](https://arxiv.org/abs/2612.32552) · [Full text](https://arxiv.org/html/2612.32552), §3.2, §4, §6.2 and Figure 6.

<a name="hyperlora"></a>

### HyperLoRA: Efficient Cross-task Generalization via Constrained Low-Rank Adapters Generation

HyperLoRA trains a constrained hypernetwork to generate LoRA for few-shot cross-task generalization.

- **Context source** — Task instructions and a small set of examples condition learned layer queries. Instruction-following data and held-out-style tasks supervise different training stages.
- **Carrier** — The generator emits layer-specific LoRA factors for the target model.
- **Runtime** — Task information produces an adapter that can be reused for downstream predictions. The paper also uses gradient-based example selection during its generalization phase.

The P3, Super-NaturalInstructions, BBH, and SuperGLUE experiments evaluate transfer across task sets. The selection procedure and the generation pass are distinct costs when comparing use on a new task. [Paper](https://aclanthology.org/2024.findings-emnlp.956/) · [Full text](https://aclanthology.org/2024.findings-emnlp.956.pdf), §4 and Table 1.

<a name="loragen-structure-aware"></a>

### LoRAGen: Structure-Aware Weight Space Learning for LoRA Generation

LoRAGen learns a structure-aware latent diffusion model that generates adapters from natural-language task descriptions.

- **Context source** — The generator conditions on the task description. A library of trained LoRA updates provides supervision across several types of model modules.
- **Carrier** — The training target is the weight update itself, which can correspond to multiple equivalent factor pairs. A module-specific decoder emits low-rank updates from sampled latents.
- **Runtime** — Latent diffusion samples an adapter for the task, and the resulting adapter is reusable across inputs.

Table 2 compares unseen-task performance across architectures. The training and reconstruction results also measure recovery of the reference adapter performance. Sampling cost matters when comparing this generator with a feed-forward hypernetwork. [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/fc7c087b5e965075c8946b9ff57e3d64-Abstract-Conference.html) · [Full text](https://proceedings.iclr.cc/paper_files/paper/2026/file/fc7c087b5e965075c8946b9ff57e3d64-Paper-Conference.pdf), Table 2.

<a name="primettt"></a>

### PrimeTTT: Priming Test-Time Training for LLMs via Meta-Learned Initialization

PrimeTTT meta-learns a prompt-specific initialization for test-time training.

- **Context source** — The current prompt supplies both the condition and text for a self-supervised inner loop. Gold answers supervise the meta-objective during training.
- **Carrier** — A hypernetwork generates initial LoRA weights. Subsequent gradient steps update those same weights.
- **Runtime** — The model generates the initialization, optimizes it on the prompt with a masked next-token objective, then answers using the adapted weights.

PrimeTTT achieves the highest overall score on all three backbones in Table 2, with its clearest gains on the RULER length sweep. Larger-budget vanilla test-time training remains competitive on LongBench-v2. The inference budget includes both the initialization pass and the online gradient steps. [Paper](https://aclanthology.org/2026.emnlp-main.271/) · [Full text](https://aclanthology.org/2026.emnlp-main.271.pdf), Table 2.
