<div align="center">
  <img src="banner.png" alt="Awesome Context-to-LoRA — From Context to Parametric Capability" width="1000">
</div>

<div align="center">

![Memory](https://img.shields.io/badge/Memory-25-6E62A8?style=for-the-badge)
![Skill & Behavior](https://img.shields.io/badge/Skill%20%26%20Behavior-22-7B61FF?style=for-the-badge)
![Domain & Modality](https://img.shields.io/badge/Domain%20%26%20Modality-8-2E9CCA?style=for-the-badge)
![Executable Specialists](https://img.shields.io/badge/Executable%20Specialists-7-E08A3C?style=for-the-badge)

</div>

## Foresaw the Trend of Internalizing Context into Parameters

**AwesomeContext2LoRA** is an awesome list collecting and sorting papers that map natural-language context to LoRA adapters for reusable parametric capabilities.

The repo follows a single question: *what context is internalized, what parameterized carrier is produced, and how is it used at runtime?*

## Start here

| If you want to understand …                  | Read these first                                                                                |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Context becoming reusable memory            | [Knowledge & Memory Internalization](#knowledge--memory-internalization)                               |
| Skills and instructions becoming behavior   | [Task, Skill & Behavior Conditioning](#task-skill--behavior-conditioning)                              |
| Domain or user specialization               | [Domain, User & Modality Specialization](#domain-user--modality-specialization)                        |
| Whole specialists and weight-space programs | [Executable Specialists & Weight-Space Programming](#executable-specialists--weight-space-programming) |

## Landscape at a glance

<div align="center">
  <img src="assets/landscape-at-a-glance.png" alt="Context-to-LoRA landscape: the context-to-parameter pipeline, four research families, and the cross-cutting dimensions of context source, carrier, and runtime." width="1000">
</div>

## Taxonomy

### Knowledge & Memory Internalization

Documents, interaction histories, live data, or latent states are turned into portable, composable, or persistent memory. The central test is whether later answers can reuse the encoded information with less repeated context.

| Paper                                                                                                       | Context source                                     | Carrier      | Runtime               | Links                                                                                                           |
| ----------------------------------------------------------------------------------------------------------- | -------------------------------------------------- | ------------ | --------------------- | --------------------------------------------------------------------------------------------------------------- |
| 🌟 Generative Adapter: Contextualizing Language Models in Parameters with A Single Forward Pass | Documents, in-context demonstrations, or prior user conversations | low-rank-update | Accumulate second-order statistics as chunks arrive, refresh the update, and reuse it for later queries | [Paper](https://arxiv.org/abs/2411.05877) |
| StreamAdapter: Efficient Test Time Adaptation from Contextual Streams | Streaming in-context demonstrations or text evicted from a sliding window | low-rank-update | Update the recurrent state and low-rank weights as context blocks arrive | [Paper](https://arxiv.org/abs/2411.09289) |
| 🌟 SHINE: A Scalable In-Context Hypernetwork for Mapping Context to LoRA in a Single Pass | Source documents or text passages | LoRA | Generate once per context for reuse. SHINE-R processes chunks recurrently and concatenates their LoRAs | [Paper](https://proceedings.mlr.press/v306/liu26ek.html) · [Code](https://github.com/MuLabPKU/SHINE) |
| 🌟 Doc-to-LoRA: Learning to Instantly Internalize Contexts | Source documents or passages, with visual input in a zero-shot variant | LoRA | Generate a LoRA from the context once and reuse it across questions | [Paper](https://proceedings.mlr.press/v306/charakorn26a.html) · [Code](https://github.com/SakanaAI/doc-to-lora) |
| Context Distillation as Latent Memory Management | Source documents, each distilled separately | LoRA | Distill one LoRA per document. Retrieve and route to a single adapter per query, then gate its use | [Paper](https://arxiv.org/abs/2605.28889) |
| Scaling Self-Evolving Agents via Parametric Memory | Agent actions, observations, and feedback distilled into question–answer examples | Fast LoRA with a fixed A factor | At a memory-write boundary, update the LoRA B factor with gradients and use it in later rollout steps | [Paper](https://arxiv.org/abs/2606.04536) |
| 🌟 Doc-to-Atom: Learning to Compile and Compose Memory Atoms | Document passages decomposed into typed, evidence-bearing atoms | micro-LoRA with optional micro-KV | Compile document atoms once. Retrieve and compose the relevant atoms for each query | [Paper](https://arxiv.org/abs/2606.12400) |
| User as Engram: Internalizing Per-User Memory as Local Parametric Edits | Per-user facts represented as trigger–answer associations | Hash-addressed Engram table edits | Write local rows with a closed-form or gradient-based update. Read them by hashed trigger at inference | [Paper](https://arxiv.org/abs/2606.19172) |
| <a name="paper-agent-experience"></a>Sample-Efficient Learning from Agent Experience | Recorded agent trials used by a teacher to generate decisions at past branch points | Distilled student policy weights | Distill the teacher's decisions offline. A continual variant repeats experience collection and training | [Paper](https://arxiv.org/abs/2607.21051) |
| Metis: Memory Foundation Model | Interaction histories encoded as selected hidden states | Persistent local memory matrices with memory attention | Select informative tokens after each interaction and update memory through a gradient-free forward pass | [Paper](https://arxiv.org/abs/2607.26760) · [Code](https://github.com/MemTensor/Metis) |
| Towards Evolving Context Parameterization for Large Language Models | Documents and successive factual corrections | Separate global and local-evidence LoRAs | Refresh the global LoRA after corrections. Select and compile local evidence per query, then fuse the predictions | [Paper](https://arxiv.org/abs/2609.14168) |
| Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data | Document passages seed candidate codes. Subsequent turns supply routing evidence | Posterior over candidate codes and SHINE-style FFN LoRA | Compile evidence codes once. Update the posterior across turns and apply the selected low-rank weights | [Paper](https://arxiv.org/abs/2609.18842) |
| RPMem: Learning Long-Term Recurrent Parametric Memory Across Sessions for LLM Agents | Ordered sessions of user dialogue, task interactions, and agent tool use | Persistent latent memory and backbone-specific LoRA | Consolidate the latent memory after each session and decode it to LoRA for the target backbone | [Paper](https://arxiv.org/abs/2609.23466) |
| Doc2LoRA Provides Decodable Representations of Scientific Ideas | Documents, especially scientific abstracts used for retrieval and idea composition | Decodable document embedding and LoRA | Encode documents once. Retrieve, average, or interpolate embeddings, then decode selected representations to LoRA | [Paper](https://arxiv.org/abs/2609.38374) |
| Internalizer: Portable Context-to-Parameter Mapping for Very Large Language Models | Plain-text documents, including articles and books | LoRA | Generate LoRA blocks for document chunks and concatenate them into a reusable adapter | [Paper](https://arxiv.org/abs/2610.11715) |
| DPPM: Dual-Path Parametric Memory for Personalized Language Models | User interaction history with preferences and later corrections | Pooled evidence and recurrent associative state decoded to LoRA | Pool evidence and run ordered delta updates over the history, then decode the fused state to LoRA | [Paper](https://arxiv.org/abs/2610.11776) |
| Encoding Context into LLM Weights: What Makes It Context? | Document or text blocks, including facts or unanswered questions, associated with an identifier | Direct updates to the final FFN's original weights | Optimize the selected weights on each context chunk. Invoke the encoded context by ID and reset the weights after use | [Paper](https://arxiv.org/abs/2610.17686) |
| 🌟 Cache2LoRA: Understanding and Improving Context Internalization | Source document represented by its KV cache, plus the current question | LoRA | Reuse the document KV cache and generate a LoRA per question. A hybrid variant also reads selected document KV | [Paper](https://arxiv.org/abs/2610.24107) |
| MemT-1.0: Towards Memory-Native Evolution | Completed interaction turns containing user inputs and model responses | Multi-channel recurrent memory matrices with optional storage experts | Update memory token by token after each turn and read it through memory attention during subsequent inference | [Paper](https://arxiv.org/abs/2610.26825) · [Code](https://github.com/MemTensor/MemT-1.0) |
| Encode Once, Answer Many: Internalizing Context via Parametric Flow | Document passages encoded as cross-layer hidden states | FFN LoRA | Generate the adapter once per document and reuse it across questions | [Paper](https://arxiv.org/abs/2610.38356) |
| Recursive State-Augmented Language Models: Persistent Latent-State Adaptation of Pretrained Language Models | Sequential observations, including completed question–answer turns | Persistent latent state with a gated LoRA readout | Update state after each observation and use it to condition later predictions. Other readout interfaces are also evaluated | [Paper](https://arxiv.org/abs/2611.16375) |
| Instant Weight-Space Consolidation for Long-Term Memory in LLMs | Past conversation sessions encoded from backbone activations | Recurrent latent workspace and FFN LoRA | Consolidate each session in a forward pass. Reuse the cached LoRA and retrieve verbatim evidence per query | [Paper](https://arxiv.org/abs/2611.20759) |
| Latent Merger: Latent-Space Composition of Hypernetwork-Generated LoRAs | A given set of source documents | LoRA | Merge document embeddings and decode a single fixed-rank LoRA for the document set | [Paper](https://arxiv.org/abs/2611.33048) |
| How Far Can Associative Learning Take a Pretrained Language Model? | Synthetic facts, worked examples with optional rule definitions, and story text | Direct associative updates to selected MLP down-projection weights | Write from local activations and targets without backpropagation, then reuse the weights for recall or rule application | [Paper](https://arxiv.org/abs/2612.23547) |
| MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates | Ordered dialogue sessions containing user preferences and unrelated turns | Fixed-size recurrent state decoded into LoRA | Update the state after each session with selective delta-rule writes, then reuse the decoded LoRA across queries | [Paper](https://arxiv.org/abs/2612.32931) |

### Task, Skill & Behavior Conditioning

Instructions, policies, skills, trajectories, reasoning prompts, or style examples are compiled into a behaviorally useful update. This family includes LoRA generation and equivalent low-rank activation or gating carriers.

| Paper                                                                                                                           | Context source                            | Carrier          | Runtime           | Links                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ---------------- | ----------------- | -------------------------------------------------------------------------------------------------------------------------- |
| ICM-LoRA: In-Context Meta LoRA Generation | Task descriptions or visual examples encoded as task vectors | LoRA | Sample a task-conditioned LoRA with a conditional VAE and reuse it for that task | [Paper](https://arxiv.org/abs/2501.17635) · [Code](https://github.com/YihuaJerry/ICM-LoRA) |
| 🌟 Text-to-LoRA: Instant Transformer Adaption | Natural-language task descriptions, or task IDs for reconstructing known adapters | LoRA | Generate one LoRA per task condition and reuse it across task inputs | [Paper](https://arxiv.org/abs/2506.06105) · [Code](https://github.com/SakanaAI/text-to-lora) |
| LoRA-Gen: Specializing Large Language Model via Online LoRA Generation | Task-specific system prompts with descriptions, few-shot examples, role instructions, or conversation formats | LoRA | Assemble a task LoRA from routed experts in the cloud, then merge it into the edge model for reuse | [Paper](https://proceedings.mlr.press/v267/xiao25e.html) |
| Zhyper: Factorized Hypernetworks for Conditioned LLM Fine-Tuning | Descriptions of target tasks or cultural norms and values | LoRA with shared factors and context-dependent modulation | Generate the modulation coefficients once per condition and reuse the resulting update | [Paper](https://arxiv.org/abs/2510.19733) |
| Learn-To-Learn on Arbitrary Textual Conditioning: A Hypernetwork-Driven Meta-Gated LLM | Text describing a task, domain, persona, style, sentiment, or emotion | Layerwise β-SwiGLU gates | Predict the gate parameters from the text condition and apply them across inputs with that condition | [Paper](https://proceedings.mlr.press/v306/ji26i.html) · [Code](https://github.com/AaronJi/MeGan) |
| FAAST: Forward-Only Associative Learning via Closed-Form Fast Weights for Test-Time Supervised Adaptation | Labeled support examples or token sequences encoded as key–value pairs | Fixed-size associative fast-weight matrices with a residual readout for language models | Compute fast weights in closed form at test time and reuse them across queries | [Paper](https://arxiv.org/abs/2605.04651) · [Code](https://github.com/baoguangsheng/faast) |
| Good Agentic Friends Do Not Just Give Verbal Advice: They Can Update Your Weights | Current question and sender role prompts, encoded as sender hidden states | LoRA | Generate and fuse sender-specific LoRA updates for the question, then remove the patch after answering | [Paper](https://arxiv.org/abs/2605.13839) |
| Prompt2Fingerprint: Plug-and-Play LLM Fingerprinting via Text-to-Weight Generation | Text specifying a fingerprint's trigger and target response | LoRA | Generate and attach a reusable LoRA. Probe the resulting model with the trigger to verify the fingerprint | [Paper](https://arxiv.org/abs/2605.18474) |
| 🌟 LatentSkill: From In-Context Textual Skills to In-Weight Latent Skills for LLM Agents | Natural-language skill documents | LoRA | Compile skill documents into reusable LoRAs. Select or combine skills at inference | [Paper](https://arxiv.org/abs/2606.06087) · [Code](https://github.com/yuaofan0-oss/LatentSkill) |
| Skill-to-LoRA: From Using Skills to Learning Behaviors for Token-Efficient LLM Agents | Skill documents used to synthesize task–target response training pairs | LoRA | Train one LoRA per skill offline, then load it by skill ID | [Paper](https://arxiv.org/abs/2606.16769) |
| Parametric Skills | Skill documents, including skills revised from task feedback | LoRA | Compile and reuse skill LoRAs. An online variant recompiles revised skills and merges them across tasks | [Paper](https://arxiv.org/abs/2606.30015) |
| Sample-Efficient Learning from Agent Experience | Recorded agent trials used by a teacher to generate decisions at past branch points | Distilled student policy weights | Distill the teacher's decisions offline. A continual variant repeats experience collection and training | [Primary entry](#paper-agent-experience) |
| Compliance2LoRA: Personalizable On-Demand Safety Alignment on Arbitrary Policy Subsets via Hypernetwork-Generated LoRA Adapters | Descriptions of the selected safety policies | LoRA | Generate a LoRA for the chosen policy subset and reuse it across requests | [Paper](https://arxiv.org/abs/2607.27594) |
| MoEGen: Mixture-of-Experts for Instance-Adaptive LoRA Generation | Current input prompt | LoRA | Route among expert codes and generate an instance-specific LoRA for the frozen backbone | [Primary entry](#paper-moegen) |
| KV-Skill: Forging Expertise in the Model's Native Language | Authored skill text, or task outcomes for the reward-trained variant | External factorized associative operator | Load an operator prepared through text conversion and registration or through reward training | [Paper](https://arxiv.org/abs/2608.05475) |
| Learning to Predict Distributions over Weight Updates for Test-Time Adaptation | Current input query | LoRA | Predict a query-specific LoRA distribution and apply its mean or a sample | [Paper](https://arxiv.org/abs/2610.01934) |
| HyperThink: Text-to-Parameter Hypernetworks for Efficient Reasoning | Current reasoning question | bias-update | Predict and apply a bias update for each question | [Paper](https://arxiv.org/abs/2610.03039) |
| <a name="paper-style-adapter-prediction"></a>Predicting Steering Vectors and Adapter Weights for Few-Shot Author-Style Transfer | Three reference abstracts by the target author | LoRA, activation-shift | Predict a LoRA or a steering vector from the references and reuse it across writing requests | [Paper](https://doi.org/10.18653/2026.wnut-1.17) |
| DIAL: Steerable Language Models with Distilled Instruction-Adherence Levels | Instruction text and desired adherence level. Current and recent activations condition each edit | Classifier-based activation edits | Cache the instruction representation, then compute a new activation edit at each token | [Paper](https://arxiv.org/abs/2610.31438) |
| SKILL2STEER: One-Pass Hypernetwork for Mapping Natural-Language Skills to Low-Rank Post-Block Activation Shifts | Natural-language retrieval-agent skill documents | Nonlinear low-rank activation shift after transformer blocks | Compile the skill once for reuse, with optional stepwise control of injection strength | [Paper](https://arxiv.org/abs/2611.04497) |
| 🌟 vSFT: Learning to Verbally Tune Agents at Test Time | System prompt, few-shot demonstrations, and a bounded history of verbal skills and reflections | LoRA | After a failed trial, regenerate and replace the LoRA from supervisor feedback in a forward pass without gradient updates | [Paper](https://arxiv.org/abs/2611.34440) |
| HyperLoRA: Efficient Cross-task Generalization via Constrained Low-Rank Adapters Generation | Task instruction and few-shot demonstrations | LoRA | Generate a LoRA once per task for reuse. Further few-shot tuning is optional | [Paper](https://aclanthology.org/2024.findings-emnlp.956/) |
| LoRAGen: Structure-Aware Weight Space Learning for LoRA Generation | Natural-language task descriptions | LoRA | Sample a task-conditioned weight representation with latent diffusion, decode it to LoRA, and reuse it | [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/fc7c087b5e965075c8946b9ff57e3d64-Abstract-Conference.html) |
| PrimeTTT: Priming Test-Time Training for LLMs via Meta-Learned Initialization | Current long-context test prompt | LoRA | Initialize a prompt-specific LoRA, optimize its B factor with self-supervised SGD, and discard it after answering | [Paper](https://aclanthology.org/2026.emnlp-main.271/) |

### Domain, User & Modality Specialization

The condition identifies a domain, user, data stream, or modality. The output specializes a model without requiring a fresh full fine-tuning run for every domain or instance.

| Paper                                                                                            | Context source                 | Carrier | Runtime           | Links                                                                                    |
| ------------------------------------------------------------------------------------------------ | ------------------------------ | ------- | ----------------- | ---------------------------------------------------------------------------------------- |
| Instant Personalized Large Language Model Adaptation via Hypernetwork | A fixed user profile, or a history summary plus past interactions retrieved for the current request | LoRA | Reuse the LoRA for a fixed profile, or generate it from the profile assembled for the current request | [Paper](https://arxiv.org/abs/2510.16282) · [Code](https://github.com/TamSiuhin/P2P) |
| HyperAlign: Hypernetwork for Efficient Test-Time Alignment of Diffusion Models | Generation prompt, initial noise or current denoising latent, and timestep | LoRA | Generate LoRA at each denoising step by default, at selected stages, or once at the start of a sample | [Paper](https://arxiv.org/abs/2601.15968) |
| 🌟 Code2LoRA: Hypernetwork-Generated Adapters for Code Language Models under Software Evolution | Repository source snapshots or chronological production-code diffs | LoRA | Compile once per snapshot in Static, or update the GRU state and refresh the LoRA per commit in Evo | [Paper](https://arxiv.org/abs/2606.06492) · [Code](https://lilianahotsko.com/Code2LoRA/) |
| Prompt2Effect: Training-Free Image-to-Video Model Specialization via LoRA Generation | Text describing the video effect plus frozen base-weight tokens. The source image goes to the video model | LoRA | Generate and reuse one LoRA per effect, with optional test-time gradient refinement | [Paper](https://doi.org/10.1007/978-3-032-37383-0_28) |
| LoRA-generating hypernetworks for efficient on-device LLM generative personalization | Representative examples of a user's requests and desired responses | LoRA | Generate a personalized LoRA once or infrequently on-device and reuse it for later requests | [Paper](https://arxiv.org/abs/2609.24979) |
| Predicting Steering Vectors and Adapter Weights for Few-Shot Author-Style Transfer | Three reference abstracts by the target author | LoRA, activation-shift | Predict a LoRA or a steering vector from the references and reuse it across writing requests | [Primary entry](#paper-style-adapter-prediction) |
| In-Context Adapter Generation for Compositional Generalization in Large Audio Language Models | Text task instruction. The adapted model reads the audio | LoRA | Generate a LoRA for the requested instruction. The same instruction can reuse the same weights | [Paper](https://arxiv.org/abs/2610.34413) |
| WASP: Continual Weight Adaptation for Streaming LLM Personalization | Chronological chunks of user query–response interactions | Persistent preference tokens and personalized LoRA | Generate from the full history or refresh from a recurrent state. An optional surprise threshold batches updates | [Paper](https://arxiv.org/abs/2611.30134) |
| Text-Conditioned Low-Rank Adaptation of Time-Series Foundation Models for Multimodal Forecasting | External text facts available at forecast time. The forecaster reads the numerical history | LoRA | Generate a temporary LoRA for the current forecast. Use the base model when text is absent | [Paper](https://arxiv.org/abs/2611.34206) |

### Executable Specialists & Weight-Space Programming

Rules, programs, games, or fuzzy functions are compiled into compact networks, policy weights, or adapters that run with a shared interpreter.

| Paper                                                                                      | Context source        | Carrier        | Runtime           | Links                                            |
| ------------------------------------------------------------------------------------------ | --------------------- | -------------- | ----------------- | ------------------------------------------------ |
| TeNet: Text-to-Network for Compact Policy Synthesis | Natural-language robot-control task descriptions | Complete compact robot-control policy | Instantiate a policy once per task, then run the generated network directly in the control loop | [Paper](https://doi.org/10.24963/ijcai.2026/837) |
| Program-as-Weights: A Programming Paradigm for Fuzzy Functions | Natural-language fuzzy-function specification and its generated pseudo-program | LoRA plus a discrete pseudo-program | Compile once per function. Execute repeatedly with the LoRA and pseudo-program on a frozen shared interpreter | [Paper](https://arxiv.org/abs/2607.02512) |
| 🌟 Model of Models: When Does Emitting a Specialist Beat Attending, Adapting, or Tuning? A Controlled Cross-Domain Study of Amortized Weight Generation | Few-shot support examples, an initial RL rollout, or a text prefix, depending on the task | Complete small-network weights, FiLM modulation, or LoRA | Generate the specialist or adaptation once per support context and reuse it for held-out inputs | [Paper](https://arxiv.org/abs/2608.21386) |
| <a name="paper-moegen"></a>MoEGen: Mixture-of-Experts for Instance-Adaptive LoRA Generation | Current input prompt | LoRA | Route among expert codes and generate an instance-specific LoRA for the frozen backbone | [Paper](https://arxiv.org/abs/2608.03275) |
| On-the-fly Weight Generation: A Hypernetwork Proof of Concept on ARC-1D | Support-set input–output examples, optionally with a transformation ID | Complete standalone predictor | Generate the full predictor once per support set and reuse it for new inputs to the same transformation | [Paper](https://arxiv.org/abs/2610.00820) |
| Weight-Space Programming of Policies and Their Verification via Model Checking | PRISM environment model, PCTL property, and target network interface | Complete deterministic policy network | Write the policy weights, verify them with model checking, and repair them as needed before deployment | [Paper](https://arxiv.org/abs/2611.11604) |
| Compiling Known Rules into Compact Neural Agents: Weight-Space Programming on Unseen Games | Game mechanics source code, episode rules, and starting observations | Complete recurrent policy network | Write the policy once or revise it with execution feedback, then deploy the fixed weights | [Paper](https://arxiv.org/abs/2611.16981) |

## Detailed documents

- [Paper reading notes](docs/reading-notes/README.md) explain the mechanisms and experimental evidence for 62 papers and suggest which methods to read together.
- [Taxonomy guide](docs/taxonomy.md) explains how papers are assigned to the four families and how to read **Context source**, **Carrier**, and **Runtime**.
- [Comparison matrix](docs/comparison.md) puts all four families in one table and includes each paper's research role.
- [Paper registry](data/papers.yaml) provides structured metadata, full-text links, and the submission dates used for ordering.

## Contributing

To suggest a paper, share its full title, a link to the paper, and a short account of its **Context source**, **Carrier**, and **Runtime**. To correct an entry or reading note, identify the passage and point to the relevant section, figure, or table in the source. The [contribution guide](CONTRIBUTING.md) covers issues and pull requests.

## Citation

Use the BibTeX below to cite this repository. Machine-readable citation metadata is available in [`CITATION.cff`](CITATION.cff).

```bibtex
@misc{wen2026awesomecontexttolora,
  author       = {Wen, Qishuai},
  title        = {{Awesome Context-to-LoRA}},
  year         = {2026},
  howpublished = {GitHub repository},
  url          = {https://github.com/QishuaiWen/Awesome-Context-to-LoRA}
}
```

To cite an individual paper, use the citation from its publication or preprint page, accessible through the **Paper** link in its row. [Selected BibTeX entries](data/papers.bib) are also available.
