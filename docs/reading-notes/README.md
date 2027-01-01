# Context-to-LoRA paper reading notes

These notes cover 69 papers in the four families and paper order of the [main taxonomy](../../README.md#taxonomy). For each paper, they summarize the contribution, describe **Context source**, **Carrier**, and **Runtime**, and tie the evidence to its evaluation conditions.

| Family | Papers | What to compare |
|---|---:|---|
| [Knowledge & Memory Internalization](memory.md) | 30 | What is encoded once, what is retrieved or regenerated per question, and where memory persists across updates. |
| [Task, Skill & Behavior Conditioning](skills.md) | 25 | How instructions or feedback change behavior, and whether the method compiles, loads, steers, or optimizes at runtime. |
| [Domain, User & Modality Specialization](specialization.md) | 8 | What the adapter generator reads and what input the adapted model handles. |
| [Executable Specialists & Weight-Space Programming](specialists.md) | 6 | Which generated objects run independently and which use a shared backbone or interpreter. |

## Compare methods by research question

- **What should be computed once per document?** Compare the reusable document adapters in Doc-to-LoRA and CLIK, the query-specific composition in Doc-to-Atom, and the document-cache reuse with per-query weight generation in Cache2LoRA. Account for document preparation, persistent storage, and per-query work separately. [Doc-to-LoRA](memory.md#doc-to-lora) · [CLIK](memory.md#clik) · [Doc-to-Atom](memory.md#doc-to-atom) · [Cache2LoRA](memory.md#cache2lora)
- **How does a fact reach the model after its source leaves the context window?** Trace how Doc-to-LoRA changes the model’s projections and how FWEM feeds a memory token back into the model during generation. [Doc-to-LoRA](memory.md#doc-to-lora) · [FWEM](memory.md#fwem)
- **What survives a sequence of edits?** Cortex measures how much earlier edits still help after later updates. ParameterWord checks whether editing one fact changes answers to other questions. Compare the role of query replay with the effect of updating a single block. [Cortex](memory.md#cortex) · [ParameterWord](memory.md#parameterword)
- **Where does long-term memory persist?** Compare how RPMem and MemDelta revise a recurrent state before decoding it to LoRA. Trace which details CLAM keeps in its episodic buffer and when TMEM updates LoRA with gradients. [RPMem](memory.md#rpmem) · [MemDelta](memory.md#memdelta) · [CLAM](memory.md#weight-space-consolidation) · [TMEM](memory.md#self-evolving-agents)
- **How much of a turn should a model write to memory?** Metis selects informative token positions. MemT-1.0 processes every token in order. Both read the state through memory attention. Compare their ablations with MemDelta, which decodes its state into a reusable LoRA. [Metis](memory.md#metis) · [MemT-1.0](memory.md#memt-1-0) · [MemDelta](memory.md#memdelta)
- **Where do associations go after the examples leave the prompt?** FAAST stores them in a separate fast-weight matrix. The Hebbian Update edits an existing MLP projection. Compare what each method must save or restore to switch tasks. [FAAST](skills.md#faast) · [Hebbian Update](memory.md#hebbian-update)
- **How can you tell whether the generator used the input?** Swap the task description while keeping the test examples fixed. For documents, compare a paraphrase with a single factual edit. Which changes show up in task accuracy, weight similarity, or answer probabilities? [LoRA Parameter Generation](skills.md#lora-parameter-generation) · [What the Weights Say](memory.md#weights-and-knowledge)
- **What does a compiled skill retain?** Compare LatentSkill's text-derived adapter, Skill-to-LoRA's demonstration-trained adapter, and SKILL2STEER's wrong-skill and matched-norm controls. Task success and fidelity to a particular skill are separate measures. [LatentSkill](skills.md#latentskill) · [Skill-to-LoRA](skills.md#skill-to-lora) · [SKILL2STEER](skills.md#skill2steer)
- **What does test-time adaptation cost?** Compare sampling from predicted LoRA distributions, initializing and then running gradient updates, and using supervisor feedback after a failed rollout. Record the generation, gradient, and interaction costs for the method that incurs them. [Distributions over Weight Updates](skills.md#predict-weight-updates) · [PrimeTTT](skills.md#primettt) · [vSFT](skills.md#vsft)
- **What does the generated model or adapter need to run?** Compare a standalone controller, a fuzzy program that runs on a shared interpreter, and a per-input update mounted on a base model. [TeNet](specialists.md#tenet) · [Program-as-Weights](specialists.md#program-as-weights) · [MoEGen](skills.md#moegen)

Use the [comparison matrix](../comparison.md) to scan the registry labels and the [taxonomy guide](../taxonomy.md) for their definitions.
