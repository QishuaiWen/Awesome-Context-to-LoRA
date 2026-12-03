# Executable Specialists & Weight-Space Programming

These papers generate or study specialists and programs represented in weights. The execution interface ranges from a standalone network to an update for a shared interpreter.

[Reading notes index](README.md) · [Comparison matrix](../comparison.md)

## Papers

- [TeNet: Text-to-Network for Compact Policy Synthesis](#tenet)
- [Program-as-Weights: A Programming Paradigm for Fuzzy Functions](#program-as-weights)
- [Model of Models: When Does Emitting a Specialist Beat Attending, Adapting, or Tuning? A Controlled Cross-Domain Study of Amortized Weight Generation](#model-of-models)
- [MoEGen: Mixture-of-Experts for Instance-Adaptive LoRA Generation](#moegen)
- [On-the-fly Weight Generation: A Hypernetwork Proof of Concept on ARC-1D](#on-the-fly-weight-generation)
- [Weight-Space Programming of Policies and Their Verification via Model Checking](#weight-space-policy-programming)
- [Compiling Known Rules into Compact Neural Agents: Weight-Space Programming on Unseen Games](#rules-to-neural-agents)

<a name="tenet"></a>

### TeNet: Text-to-Network for Compact Policy Synthesis

TeNet turns a language description into a compact robot controller that can run on its own after compilation.

- **Context source** — A text description specifies the control task. Expert behavior can supervise alignment between language and the policy representation.
- **Carrier** — A hypernetwork turns the text embedding into all the weights of a small policy network. The policy acts on a low-dimensional state vector.
- **Runtime** — The controller is instantiated once per task. The control loop then runs the generated policy directly.

On Meta-World MT50, Table 1 of the arXiv version reports 98% success for a 40,000-parameter controller, compared with 97% for the five-million-parameter trajectory-conditioned hypernetwork baseline. The controllers receive structured state vectors. Raw perception and real-world transfer call for different evaluations. [Paper](https://doi.org/10.24963/ijcai.2026/837) · [Full text](https://arxiv.org/html/2601.15912), §5.6 and Table 1.

<a name="program-as-weights"></a>

### Program-as-Weights: A Programming Paradigm for Fuzzy Functions

Program-as-Weights compiles natural-language descriptions of fuzzy functions into programs that a small shared language model can execute repeatedly.

- **Context source** — The input is a function specification, such as a text transformation. The compiler can also create a short discrete program with reformulations and examples.
- **Carrier** — The main artifact is a LoRA plus the discrete program. The frozen Qwen3-0.6B interpreter receives both at execution. A prefix-KV version provides an alternative.
- **Runtime** — The function is compiled once and applied to new inputs by the same interpreter. The cost of compilation can be shared across calls.

Table 1 compares the LoRA and prefix-tuning variants on FuzzyBench at matched training compute. The I/O cost and portability of the resulting program depend on the frozen interpreter and the discrete prefix that accompanies the weights. [Paper](https://arxiv.org/abs/2607.02512) · [Full text](https://arxiv.org/html/2607.02512), Table 1.

<a name="model-of-models"></a>

### Model of Models: When Does Emitting a Specialist Beat Attending, Adapting, or Tuning? A Controlled Cross-Domain Study of Amortized Weight Generation

Model of Models compares shared weights, in-context attention, test-time optimization, and weight emission to map when an emitted specialist is worth using.

- **Context source** — Support examples identify a task. The study compares several domains, including regression, generation, sequence modeling, control, and tabular prediction.
- **Carrier** — Depending on the task, the emitter produces a small specialist network or a low-rank update on a backbone.
- **Runtime** — The emission path compiles the support set once and reuses its weights. Other paths keep the support in context or run task-specific optimization.

Table 2 separates the gains from parallel decoding and from weight emission in shape generation. In high-dimensional sequence modeling, matched-budget one-pass emission recovers only part of the benefit of in-context attention. The case for emission depends on task structure and how often a specialist is reused. [Paper](https://arxiv.org/abs/2608.21386) · [Full text](https://arxiv.org/html/2608.21386), §4 and Table 2.

<a name="moegen"></a>

### MoEGen: Mixture-of-Experts for Instance-Adaptive LoRA Generation

MoEGen routes among compact expert codes to generate instance-specific LoRA weights.

- **Context source** — The input embedding conditions the router, alongside the destination layer and weight-matrix identity.
- **Carrier** — Expert codes drive generation of low-rank factors. The layer update combines routed A factors with a learned B factor.
- **Runtime** — Top-k routing and adapter generation run for each input. The source model remains frozen at inference.

The commonsense reasoning suite tests the generated adapters across three backbones. The cross-domain ablation in Section 4.4 varies the size of the code pool. The created object is an instance-specific update applied to the source model. [Paper](https://arxiv.org/abs/2608.03275) · [Full text](https://arxiv.org/html/2608.03275), §4.4.

<a name="on-the-fly-weight-generation"></a>

### On-the-fly Weight Generation: A Hypernetwork Proof of Concept on ARC-1D

This ARC-1D proof of concept synthesizes a full specialist network from examples of a transformation.

- **Context source** — A small support set contains input–output pairs. Some variants also receive a task ID. Evaluation inputs are reserved for the generated network.
- **Carrier** — A support-set encoder and weight decoder emit all parameters of a small predictive network.
- **Runtime** — The hypernetwork generates one specialist for the support set. The specialist can then run repeatedly on inputs for the same transformation.

Table 1 compares a task-ID model with a support-only model. Removing the ID improves transfer to unseen and composed transformations in the reported tests, with a cost to in-distribution accuracy. The evidence is specific to controlled one-dimensional tasks. [Paper](https://arxiv.org/abs/2610.00820) · [Full text](https://arxiv.org/html/2610.00820), Table 1.

<a name="weight-space-policy-programming"></a>

### Weight-Space Programming of Policies and Their Verification via Model Checking

This study has a language model write small neural policies and uses probabilistic model checking to verify specified properties.

- **Context source** — The compiler receives an environment model, a task description, and formal requirements. Some runs also provide example actions or verification feedback.
- **Carrier** — The output is a complete policy network that can take actions within the specified environment.
- **Runtime** — A language model proposes weights. The compiler can verify and revise them before deployment, after which the policy executes as an ordinary network.

The policy and the environment induce a Markov chain that Storm checks against the probabilistic temporal requirement. Table 2 reports that all 18 main runs reach the optimal probability before feedback. The repair experiments show that improving isolated action accuracy can reduce the probability of satisfying a temporal property. The verification applies to the specified environment and property. [Paper](https://arxiv.org/abs/2611.11604) · [Full text](https://arxiv.org/html/2611.11604), §5 and Table 2.

<a name="rules-to-neural-agents"></a>

### Compiling Known Rules into Compact Neural Agents: Weight-Space Programming on Unseen Games

This work tests whether a language model can compile game rules directly into small neural agents.

- **Context source** — The compiler reads simulator code for the paper's games with held-out levels removed. Some settings also provide feedback from tools.
- **Carrier** — The generated artifact is a complete recurrent policy network. The fixed architecture is about 57,000 parameters, while an exploratory setting permits custom architectures.
- **Runtime** — The model writes the weights during compilation. The resulting policy runs on unseen levels, renderings, or initial states without a language model in the control loop.

In the reported feedback setting, the best fixed-architecture neural policy succeeds on 56% of held-out levels, while the Python players reach 97–100%. The compilation input contains the simulator rules, which provide stronger supervision than examples of successful play alone. [Paper](https://arxiv.org/abs/2611.16981) · [Full text](https://arxiv.org/html/2611.16981), §4 and Table 1.
