# Knowledge & Memory Internalization

These papers encode, retrieve, and revise memory. Compare what stays resident between writes, and whether a new question needs new weights.

[Reading notes index](README.md) · [Comparison matrix](../comparison.md)

## Papers

- [Generative Adapter: Contextualizing Language Models in Parameters with A Single Forward Pass](#generative-adapter)
- [StreamAdapter: Efficient Test Time Adaptation from Contextual Streams](#streamadapter)
- [SHINE: A Scalable In-Context Hypernetwork for Mapping Context to LoRA in a Single Pass](#shine)
- [Doc-to-LoRA: Learning to Instantly Internalize Contexts](#doc-to-lora)
- [From Context Distillation to Latent Memory Management: Selecting and Activating Distilled Memories](#context-distillation)
- [Scaling Self-Evolving Agents via Parametric Memory](#self-evolving-agents)
- [Doc-to-Atom: Learning to Compile and Compose Memory Atoms](#doc-to-atom)
- [User as Engram: Internalizing Per-User Memory as Local Parametric Edits](#user-as-engram)
- [Sample-Efficient Learning from Agent Experience](#agent-experience)
- [Metis: Memory Foundation Model](#metis)
- [Towards Evolving Context Parameterization for Large Language Models](#evolving-context-parameterization)
- [Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data](#infinite-parameter-llms)
- [RPMem: Learning Long-Term Recurrent Parametric Memory Across Sessions for LLM Agents](#rpmem)
- [Doc2LoRA Provides Decodable Representations of Scientific Ideas](#doc2lora)
- [Internalizer: Portable Context-to-Parameter Mapping for Very Large Language Models](#internalizer)
- [DPPM: Dual-Path Parametric Memory for Personalized Language Models](#dppm)
- [Test-time Context Encoding](#context-into-weights)
- [Cortex: Consolidating Context into Parametric Memory](#cortex)
- [Cache2LoRA: Understanding and Improving Context Internalization](#cache2lora)
- [MemT-1.0: Towards Memory-Native Evolution](#memt-1-0)
- [Encode Once, Answer Many: Internalizing Context via Parametric Flow](#clik)
- [Recursive State-Augmented Language Models: Persistent Latent-State Adaptation of Pretrained Language Models](#recursive-state-augmented-lm)
- [Instant Weight-Space Consolidation for Long-Term Memory in LLMs](#weight-space-consolidation)
- [Latent Merger: Latent-Space Composition of Hypernetwork-Generated LoRAs](#latent-merger)
- [How Far Can Associative Learning Take a Pretrained Language Model?](#hebbian-update)
- [Online Context Distillation: Learning from a Single Forward Pass](#online-context-distillation)
- [Fast Weight External Memory](#fwem)
- [ParameterWord: A Word-like System for Parametric Documents](#parameterword)
- [MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates](#memdelta)
- [What the Weights Say and What the Model Knows](#weights-and-knowledge)

<a name="generative-adapter"></a>

### Generative Adapter: Contextualizing Language Models in Parameters with A Single Forward Pass

Generative Adapter trains one generator to turn documents, demonstrations, and user conversations into additive weight updates for a frozen language model.

- **Context source** — The generator reads hidden states computed from background text, labeled input–output examples, or a user's conversation history.
- **Carrier** — A bilinear projection and SVD normalization turn accumulated second-order statistics into an additive low-rank weight update. The streaming variant retains the statistics in a fixed-size accumulator. [§§2.2–2.4](https://arxiv.org/html/2411.05877#S2.SS2)
- **Runtime** — A forward pass generates an adapter for static context. When context arrives in chunks, each chunk contributes to the accumulated statistics and refreshes the adapter.

Figure 2 reports StreamingQA F1 of 31.5 at 32K context tokens, compared with 19.5 for supervised fine-tuning. The comparison uses the same test questions as context length increases. [Paper](https://arxiv.org/abs/2411.05877) · [Full text](https://arxiv.org/html/2411.05877), §4.1 and Figure 2.

<a name="streamadapter"></a>

### StreamAdapter: Efficient Test Time Adaptation from Contextual Streams

StreamAdapter absorbs a stream of demonstrations or text into a recurrent state that modifies the model's effective weights.

- **Context source** — Inputs include in-context learning demonstrations and, for continuous generation, key–value (KV) states for chunks displaced from a sliding window.
- **Carrier** — Learned queries summarize each block's KV states. The frozen linear layer receives an additive low-rank weight update formed by placing the recurrent context state between two learned matrices. [§3.3](https://arxiv.org/html/2411.09289#S3.SS3)
- **Runtime** — Each incoming block is written in a forward pass. Predictions then use the current weights and the active window.

On PG19, Table 2 reports perplexity of 9.21 for StreamAdapter and 9.50 for the sliding-window baseline at the 256K truncation setting. The fixed state bounds the cost of reading the absorbed history during prediction. Writing new blocks still incurs compute. [Paper](https://arxiv.org/abs/2411.09289) · [Full text](https://arxiv.org/html/2411.09289), Table 2.

<a name="shine"></a>

### SHINE: A Scalable In-Context Hypernetwork for Mapping Context to LoRA in a Single Pass

SHINE uses the target language model to read the document and a separate transformer to generate a multilayer LoRA from its memory states.

- **Context source** — The frozen backbone reads the source text and appended learnable memory embeddings.
- **Carrier** — A Meta LoRA helps the backbone extract per-layer representations at memory positions. The Memory-to-Parameter Transformer aggregates across layers and positions to emit the context-specific answer LoRA.
- **Runtime** — Document encoding and weight generation happen once. The same adapter supports multiple questions, and the multi-turn setup can still retain dialogue history.

On MS MARCO MQA, Table 1 of the arXiv version reports F1 of 55.6 and 0.3 seconds of amortizable preparation, compared with 33.0 and 29.3 seconds for per-context fine-tuning. Full-context prompting reaches 69.4 F1 in that setup. [Paper](https://proceedings.mlr.press/v306/liu26ek.html) · [Full text](https://arxiv.org/html/2602.06358), Table 1.

<a name="doc-to-lora"></a>

### Doc-to-LoRA: Learning to Instantly Internalize Contexts

Doc-to-LoRA amortizes per-document distillation in a hypernetwork that generates a reusable answer adapter.

- **Context source** — The compiler reads the document or long prompt. Questions and teacher answers provide training supervision, while a new question arrives after the document has been encoded.
- **Carrier** — The hypernetwork emits a document-specific LoRA for a frozen answering model. Distillation trains the student's token distribution to match a teacher that sees the original context.
- **Runtime** — At deployment, one forward pass compiles the document. Later questions reuse the mounted adapter.

Figure 2 shows that the adapter can retain a synthetic needle beyond the answering model's native context window. That test isolates specific information retrieval. The paper's document QA and knowledge-interference experiments probe how the same carrier handles more complex questions and conflicting prior knowledge. [Paper](https://proceedings.mlr.press/v306/charakorn26a.html) · [Full text](https://arxiv.org/html/2602.15902), Figure 2.

<a name="context-distillation"></a>

### From Context Distillation to Latent Memory Management: Selecting and Activating Distilled Memories

This work organizes separately distilled contexts as a memory bank with retrieval, routing, and a decision about when to activate a memory.

- **Context source** — Each source context is distilled separately. At inference, a question serves as the lookup key.
- **Carrier** — The memory bank stores one LoRA per context. The document adapter is the object that the answering model actually loads.
- **Runtime** — Retrieval narrows the candidates, a router selects an adapter, and Self-Gating decides whether to use it or fall back to the base model.

The NarrativeQA and mixed CommonsenseQA experiments show how retrieved adapters can help document questions while gating protects unrelated questions. Oracle routing and realistic retrieval distinguish failures to pick the right memory from information lost within an adapter. [Paper](https://arxiv.org/abs/2605.28889) · [Full text](https://arxiv.org/html/2605.28889v2), §3 and Table 2.

<a name="self-evolving-agents"></a>

### Scaling Self-Evolving Agents via Parametric Memory

TMEM converts experience collected during an agent rollout into supervision for fast weight updates within the episode.

- **Context source** — The agent extracts training targets from the current episode's interactions, feedback, and experience.
- **Carrier** — Explicit memory and fast LoRA coexist. The main configuration uses rank-six LoRA on feed-forward projections in the last four layers and updates one factor in an SVD-initialized subspace.
- **Runtime** — The rollout triggers memory extraction and gradient updates. Later actions use the updated policy. Outer training also teaches the agent how to act and how to extract useful supervision.

The main experiments compare TMEM with summarization and retrieval on LoCoMo, LongMemEval-S, multi-objective search, and CL-Bench. Read the filtered CL-Bench results alongside the unfiltered results in Appendix C when assessing the benefit of online backpropagation. [Paper](https://arxiv.org/abs/2606.04536) · [Full text](https://arxiv.org/html/2606.04536), §5 and Appendix C.

<a name="doc-to-atom"></a>

### Doc-to-Atom: Learning to Compile and Compose Memory Atoms

Doc-to-Atom compiles documents into small, separately addressable memory units and assembles an adapter for each question.

- **Context source** — Documents are split into typed semantic units. The query determines which units to use.
- **Carrier** — Each unit has a micro-LoRA and a retrieval key with provenance. The method can also keep a small KV prototype.
- **Runtime** — Document processing builds the bank ahead of time. At inference, a lightweight router retrieves and combines the top-ranked atoms into a LoRA for the frozen backbone.

Across six QA benchmarks on two frozen backbones, Doc-to-Atom improves accuracy over the evaluated document-level Doc-to-LoRA variants while retaining a gap to full-context prompting. Semantic splitting, indexing, and per-query assembly contribute to the cost of gaining finer-grained memory access. [Paper](https://arxiv.org/abs/2606.12400) · [Full text](https://arxiv.org/html/2606.12400), §4 and Tables 1–3.

<a name="user-as-engram"></a>

### User as Engram: Internalizing Per-User Memory as Local Parametric Edits

User as Engram stores user-specific facts in local memory edits and lets a shared adapter supply reasoning over those facts.

- **Context source** — The stored material consists of user facts that can be associated with trigger token sequences.
- **Carrier** — Hash-addressed Engram table rows hold the content. A shared adapter provides skills for reasoning over the retrieved facts.
- **Runtime** — Writes edit selected memory rows. During inference, matching token n-grams trigger gated reads into the model's residual stream.

The shared reasoning adapter plus local edits delivers 5.6 times the indirect-reasoning accuracy of per-user LoRA on average in the controlled comparison. Sections 5.6 and 6 show how multi-hop reasoning depends on the shared skill and how recall depends on effective trigger coverage. [Paper](https://arxiv.org/abs/2606.19172) · [Full text](https://arxiv.org/html/2606.19172), §§5.6 and 6.3.

<a name="agent-experience"></a>

### Sample-Efficient Learning from Agent Experience

Experience Distillation transfers the benefit of rereading trial-and-error histories into a student policy using recorded interaction alone.

- **Context source** — The teacher reads collected observations, actions, outcomes, and feedback. The student predicts the next action from the observations and actions recorded up to that decision. [§3.2, Eq. 2](https://arxiv.org/html/2607.21051#S3.SS2)
- **Carrier** — The durable artifact is the distilled student-policy update. The trajectories provide supervision for constructing it.
- **Runtime** — A teacher proposes single-step decisions at branch points in logged trajectories. Offline distillation trains the student on those decisions, without executing the hypothetical teacher branches.

In Table 1, the method retains 64.8% of the in-context learning gain on 749 curated software-engineering tasks and 93.4% on six TaleSuite tasks. The efficiency claim concerns environment interactions. Teacher inference and student optimization still carry a compute cost. [Paper](https://arxiv.org/abs/2607.21051) · [Full text](https://arxiv.org/html/2607.21051), Table 1.

<a name="metis"></a>

### Metis: Memory Foundation Model

Metis learns which parts of a completed interaction to keep. Later queries read that memory directly through an attention branch in the model.

- **Context source** — A learned scorer ranks token positions in the input and response. The writer selects hidden states whose combined importance reaches a threshold and projects them into keys and values.
- **Carrier** — Each memory layer maintains a local memory matrix and a normalization vector. The hyper memory block supplies the learned parameters for reading and writing, which stay fixed during interaction.
- **Runtime** — After each interaction, a gated delta update revises the local state without gradients. On later turns, the model combines the memory readout with the output of its original attention layer.

Metis-4B averaged 33.14 across MemOps (Gold), the Metis test set, LoCoMo (Gold), and NextMem. Storing only the final token's hidden state reduced the average to 12.93. Keeping adaptive selection and replacing the gated update with a linear one gave 32.95. In this comparison, the choice of tokens mattered more than the update rule. [Paper](https://arxiv.org/abs/2607.26760) · [Full text](https://arxiv.org/html/2607.26760v2), §§3.2–3.3, §6.3 and Table 7. [Code](https://github.com/MemTensor/Metis)

<a name="evolving-context-parameterization"></a>

### Towards Evolving Context Parameterization for Large Language Models

PLUME combines a global representation of context revisions with local evidence chosen for each query.

- **Context source** — Inputs include earlier context, later revisions, and evidence spans. The current question controls which local evidence is selected.
- **Carrier** — A pretrained Doc-to-LoRA compiler supplies global and query-specific views. The method combines the two LoRA-conditioned predictions during decoding.
- **Runtime** — The global view is refreshed when the source changes. Local retrieval and adapter construction run for each query, then decoding uses both views.

In the sequential-update setting of MUSE-Bench, the paper reports relative gains over Doc-to-LoRA of about 30% in mean ROUGE-L recall and 55% under its LLM judge. The method depends on the document compiler's fidelity and on retrieving the current evidence. [Paper](https://arxiv.org/abs/2609.14168) · [Full text](https://arxiv.org/html/2609.14168), §5.2 and Table 1.

<a name="infinite-parameter-llms"></a>

### Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data

Infinite-Parameter LLMs generates effective model weights from a latent belief that changes as new data arrives.

- **Context source** — A write-side encoder maps incoming facts, corrections, instructions, or examples to latent observations.
- **Carrier** — A Bayesian belief over generator codes provides persistent state. Low-rank feed-forward modulation is the object that changes the model's computation.
- **Runtime** — Incoming evidence updates the belief, which then drives weight generation or selection. Low-rank factors can be applied directly to avoid constructing dense matrices.

Section 4.3 and Table 5 evaluate routing across frozen codes against lexical and dense retrieval baselines. The comparison measures selection within a prepared code pool. Long-term conflict resolution depends on how the system accumulates evidence and represents alternatives. [Paper](https://arxiv.org/abs/2609.18842) · [Full text](https://arxiv.org/html/2609.18842), §4.3 and Table 5.

<a name="rpmem"></a>

### RPMem: Learning Long-Term Recurrent Parametric Memory Across Sessions for LLM Agents

RPMem maintains recurrent memory across sessions and decodes it into adapters for different target backbones.

- **Context source** — Conversation sessions arrive in order. Each is compiled separately, and later questions query the consolidated memory.
- **Carrier** — A fixed-size latent state stores the accumulated memory. A backbone-specific mapping turns it into a LoRA that the answering model can use.
- **Runtime** — A learned recurrent gate combines each session representation with the existing state. Reading into a new backbone requires the corresponding output mapping.

The main PERMA results report 85.52% for Qwen3-8B. Table 2 shows that the learned gate outperforms the fixed consolidation rules evaluated in that experiment. Portability covers the stored representation and still requires a compatible mapping for each target backbone. [Paper](https://arxiv.org/abs/2609.23466) · [Full text](https://arxiv.org/html/2609.23466), §3.2 and Table 2.

<a name="doc2lora"></a>

### Doc2LoRA Provides Decodable Representations of Scientific Ideas

The paper studies document LoRAs as decodable coordinates for retrieving, aggregating, and interpolating scientific ideas.

- **Context source** — The Doc-to-LoRA hypernetwork encodes the titles and abstracts of scientific papers.
- **Carrier** — Each document has a LoRA with a weight-space representation. An invertible transform can reshape the space for retrieval while preserving access to the decoder.
- **Runtime** — Retrieval uses a pooled representation of each paper. Generation decodes the full representation, or a combination of full representations, into LoRA. [§2.2](https://arxiv.org/html/2609.38374#S2.SS2)

Figure 1 traces decoded abstracts across 13 interpolation points and compares their semantic alignment with the endpoint papers. The experiment measures how generated text tracks the blend. Scientific validity would require evaluating the generated ideas separately. [Paper](https://arxiv.org/abs/2609.38374) · [Full text](https://arxiv.org/html/2609.38374), §3 and Figure 1.

<a name="internalizer"></a>

### Internalizer: Portable Context-to-Parameter Mapping for Very Large Language Models

Internalizer transfers most of a document-to-LoRA generator trained with smaller backbones to a 284B target model.

- **Context source** — The compiler takes unseen plain-text documents. The main results aggregate across documents up to 4,096 tokens.
- **Carrier** — A shared generator trunk and lightweight backbone-specific input and output layers produce a document LoRA for the target model.
- **Runtime** — Training transfers the shared trunk and adapts the backbone-specific layers. At deployment, one forward compilation produces the document adapter.

In the document reproduction evaluation, teacher-forced top-1 accuracy is 84.9% versus 63.4% for the base model. The protocol supplies the correct preceding tokens, so the result measures next-token recovery under a known prefix. [Paper](https://arxiv.org/abs/2610.11715) · [Full text](https://arxiv.org/html/2610.11715), §6.

<a name="dppm"></a>

### DPPM: Dual-Path Parametric Memory for Personalized Language Models

DPPM combines accumulated evidence and ordered preference revisions in a personalized adapter.

- **Context source** — User interactions arrive over multiple sessions and can contain both established preferences and later corrections.
- **Carrier** — The Evidence path pools encoded interactions. The Delta path updates an associative state sequentially. Their fused representation decodes to a history-conditioned LoRA.
- **Runtime** — The state and adapter are refreshed when new history arrives. The frozen compiler encodes each segment without per-segment optimization.

Table 1 reports 54.22% on PersonaMem-v2 and 86.79% on PrefEval for Qwen3-4B. These aggregate scores cover the paper's tested preference distributions and update sequences. [Paper](https://arxiv.org/abs/2610.11776) · [Full text](https://arxiv.org/html/2610.11776), §4.2 and Table 1.

<a name="context-into-weights"></a>

### Test-time Context Encoding

This study tests whether information written into weights can be deliberately retrieved and used as context, and proposes addressable context encoding.

- **Context source** — Addressable Context Encoding (ACE) assigns each chunk of text a unique identifier. A later prompt refers to the relevant identifiers.
- **Carrier** — ACE temporarily updates a subset of the model’s existing weights. The main experiments use the final feed-forward layer.
- **Runtime** — The model optimizes the selected weights for each chunk. Later requests can reuse the encoded context until the original weights are restored.

The recall, recognition, and RULER experiments evaluate access to the stored text separately from its use in an answer. The identifier and inference prompt are part of the mechanism, and the gradient work belongs in any estimate of write cost. [Paper](https://arxiv.org/abs/2610.17686) · [Full text](https://arxiv.org/html/2610.17686v2), §§4–6 and Appendix C.

<a name="cortex"></a>

### Cortex: Consolidating Context into Parametric Memory

Can a model still use a new API after the documentation leaves the prompt? Cortex uses this and four other tasks to measure how much of the benefit of context survives in the model’s weights.

- **Context source** — Given a factual edit, API documentation, instructions, or agent experience, the model generates questions that might come up later and answers them with the context in view.
- **Carrier** — Cortex-Synaptic learns LoRA factors for existing feed-forward projections. Cortex-Structural adds nonlinear channels that can be folded into a wider feed-forward network.
- **Runtime** — The frozen model reads the source context and serves as the teacher. A student without that context learns to match its output distributions and hidden states. Each successive edit trains a new adapter while keeping previous ones frozen. During training, the model can revisit stored questions and generate fresh answers.

After 50 sequential zsRE edits on Qwen2.5-14B-Instruct, Cortex-Structural recovered 88.9% of the performance gain from the original context when training included query replay. Without replay, it recovered 45.9%. The replay variant retained 99.8% of baseline performance on non-target tasks. The authors averaged three runs and withheld both the source contexts and the replay buffer at evaluation. [Paper](https://arxiv.org/abs/2610.20399) · [Full text](https://arxiv.org/pdf/2610.20399), §§3, 5.2 and B.3.3, Figures 6 and 21. [Code](https://github.com/zjunlp/Cortex)

<a name="cache2lora"></a>

### Cache2LoRA: Understanding and Improving Context Internalization

Cache2LoRA caches a document once and generates a question-specific LoRA from evidence read out of that cache.

- **Context source** — The writer reads the frozen document KV cache, the current question, and a short memory-token suffix. The answer prompt can supply separate formatting instructions.
- **Carrier** — A shared writer adapter extracts evidence into memory states. The resulting answer LoRA targets down projections, and the document cache can remain available to the answer model in a hybrid mode.
- **Runtime** — The document KV cache is reused across questions. Each new question runs the suffix and generates its own answer adapter.

The main 17-task comparison on Qwen3-4B reports macro F1 of 0.663 against 0.671 for full-context prompting. Cache2LoRA reaches 5.9 times the full-context decoding throughput at 32K document tokens, 256 output tokens, and batch size 16. End-to-end timing also includes cache access and adapter construction. [Paper](https://arxiv.org/abs/2610.24107) · [Full text](https://arxiv.org/html/2610.24107), Table 1 and Figure 9.

<a name="memt-1-0"></a>

### MemT-1.0: Towards Memory-Native Evolution

MemT-1.0 revises memory one token at a time within each completed turn. This lets a later token revise an association written earlier in the same turn.

- **Context source** — The writer processes the hidden states of the input and the model's response in sequence. [Metis](#metis) first selects a subset of token positions.
- **Carrier** — Each memory layer holds a set of matrices, one per memory channel. Mixture-of-Storage can expand the layer into multiple experts. All experts receive the writes, and a router combines their readouts.
- **Runtime** — A completed turn triggers a write. A stabilized Gated DeltaNet-2 rule updates the matrices token by token without gradients. Memory attention reads the resulting state on subsequent turns.

Across 11 memory benchmarks, MemT-1.0-Nano averaged 46.97 with token-level writes and 40.98 with one aggregate update per turn. Switching to Gated DeltaNet while retaining token-level writes gave 46.72. The main Nano, Flash, and Pro evaluations used one expert per memory layer. The report evaluates capacity expansion separately. [Paper](https://arxiv.org/abs/2610.26825) · [Full text](https://arxiv.org/html/2610.26825v6), §§2.2–2.3, §6.4.1 and Tables 5 and 7. [Code](https://github.com/MemTensor/MemT-1.0)

<a name="clik"></a>

### Encode Once, Answer Many: Internalizing Context via Parametric Flow

CLIK reads a document with a frozen model and maps its cross-layer representations to a reusable LoRA for answering.

- **Context source** — The compiler reads the document before the question is known. During training, it learns from a teacher that reads the original text.
- **Carrier** — Cross-layer hidden states are inputs to the compiler. Structured LoRA factors on feed-forward projections carry the document during answering.
- **Runtime** — The adapter is generated once per document in a forward pass. Later questions use the mounted adapter and can supply their own output instructions.

Table 2 separates single-hop precision, recall, and F1 on SQuAD, DROP, and ROPES. CLIK improves precision over the evaluated Doc-to-LoRA baseline, with recall varying by dataset and prompting protocol. Query-independent generation makes the same write cost reusable across questions. [Paper](https://arxiv.org/abs/2610.38356) · [Full text](https://arxiv.org/html/2610.38356), Table 2.

<a name="recursive-state-augmented-lm"></a>

### Recursive State-Augmented Language Models: Persistent Latent-State Adaptation of Pretrained Language Models

Recursive SALM adapts a frozen language model through a persistent, recurrent state carried across observations.

- **Context source** — The model sees sequential observations and their representations. Older observations reach the decoder through the recurrent state in the core experiments.
- **Carrier** — A fixed-dimensional latent vector stores history, and an adaptation interface reads it. The paper tests latent-gated LoRA alongside other interfaces.
- **Runtime** — The model predicts from the current state and updates it when a new observation arrives. The empirical study focuses on deterministic state updates.

The frozen GPT-2 experiments show that gated LoRA can approach a trained full-context interface on a short hypothesis-inference task. The unseen-codeword experiment improves candidate ranking while exact generation remains difficult, exposing a difference between decision support and verbatim recall. [Paper](https://arxiv.org/abs/2611.16375) · [Full text](https://arxiv.org/html/2611.16375), §13.5.

<a name="weight-space-consolidation"></a>

### Instant Weight-Space Consolidation for Long-Term Memory in LLMs

CLAM consolidates patterns from past conversations into LoRA and keeps an episodic buffer for details that benefit from literal retrieval.

- **Context source** — The memory builder consumes backbone activations from an interaction and keeps source spans in a separate retrieval system.
- **Carrier** — A gated recurrent state emits a LoRA. The episodic buffer adds a second persistent carrier for source evidence.
- **Runtime** — Consolidation uses one hypernetwork pass per conversation without online gradient updates or generative extraction calls. Answering can also retrieve text.

On LoCoMo and LongMemEval-S across three backbones, the paper reports memory construction 3 to 151 times as fast as the extraction systems it evaluates. That comparison concerns the build stage. Retrieval, storage, and answering costs also depend on the episodic buffer. [Paper](https://arxiv.org/abs/2611.20759) · [Full text](https://arxiv.org/html/2611.20759), §6.

<a name="latent-merger"></a>

### Latent Merger: Latent-Space Composition of Hypernetwork-Generated LoRAs

Latent Merger combines documents inside a pretrained hypernetwork and decodes their merged representation into one fixed-rank LoRA.

- **Context source** — The merger takes the individual pre-decoding representations produced by Doc-to-LoRA or SHINE for a set of documents.
- **Carrier** — The intermediate carrier is a fused hypernetwork representation. Its decoded output is a single adapter with the original fixed rank.
- **Runtime** — Documents can be encoded separately. A selected set is merged when needed, then the resulting adapter can be reused.

In multi-document QA, latent fusion outperforms the tested weight-space and factor-space merging baselines for both compilers while preserving one fixed-rank adapter. Deployment requires access to the compiler's intermediate states and output head. [Paper](https://arxiv.org/abs/2611.33048) · [Full text](https://arxiv.org/html/2611.33048), §4.3.

**Further reading on knowledge retention.** Jinyu Tian's *Weight Averaging Silently Drops Exclusive Knowledge: Retention and Allocation in Language Model Merging* audits equal-weight averages of full fine-tuned checkpoints. In the Llama-3-8B pair, the merged model retained 97.2% of items both parents answered correctly, 51.4% of those only Instruct answered correctly, and 66.9% of those only MAmmoTH2 answered correctly. The result motivates measuring retention of facts unique to each source document when evaluating LoRA composition. [Paper, Table 3](https://arxiv.org/html/2612.30467v1#S5.T3)

<a name="hebbian-update"></a>

### How Far Can Associative Learning Take a Pretrained Language Model?

The Hebbian Update tests whether a language model can apply a new rule to unseen inputs after writing examples directly into its MLP weights.

- **Context source** — The model reads invented facts, worked examples of new operators, or stories. In the rule-guided setting, it reads each example with and without the definition and uses the difference in block outputs as a teaching signal.
- **Carrier** — Local activations supply the keys for additive edits to existing MLP down projections. The update can grow in rank as more associations are written.
- **Runtime** — The writer sums outer products for facts and uses a regularized solve for rule practice and stories. The edits require no backpropagation. Test prompts omit the rule.

Across nine rule–symbol pairs and 2,304 held-out expressions, Qwen2.5-1.5B-Instruct scored 3.0% frozen, 66.5% after examples-only writes, and 81.0% after rule-guided writes. The authors reset the model for each pair. In the separate fact test, they reset it every 32 facts. Recall reached 504/512 with the original wording and fell to 41.0% and 49.6% on two rewordings. [Paper](https://arxiv.org/abs/2612.23547) · [Full text](https://arxiv.org/html/2612.23547), §§2–3.3 and Table 1.

<a name="online-context-distillation"></a>

### Online Context Distillation: Learning from a Single Forward Pass

Online Context Distillation learns the effect of a shared document while a model answers requests that use it.

- **Context source** — For each query token, masking the document in the recorded attention weights estimates how that layer would respond without the document. The difference from the observed output supplies a training target.
- **Carrier** — An adapter predicts the correction to each selected attention output. The ridge variant accumulates regression statistics. The direct variant updates one low-rank factor per request after warm-up.
- **Runtime** — Fitting spans multiple requests. During fitting in the timed experiment, the service runs every tenth request again without the document to check the adapter. After the switch, requests use the adapter in place of the shared document.

On a 250-request stream mixing GSM8K questions with unrelated requests, Mistral-7B-Instruct-v0.3 used 24.4% less GPU time than the cached-document baseline on one L40S. This run used rank-256 direct updates in the first 20 layers and switched after request 70. On the 144 arithmetic questions after the switch, accuracy was 46.5% with the adapter and 50.0% with the cached document. [Paper](https://arxiv.org/abs/2612.26372) · [Full text](https://arxiv.org/html/2612.26372), §§3.1–3.2, §4.2 and Table 3. [Code](https://github.com/MidbrainAI/online-context-distillation)

<a name="fwem"></a>

### Fast Weight External Memory

FWEM stores older context in an external MLP and lets the language model decide when to read from it during generation.

- **Context source** — In the streaming experiments, the model keeps the most recent 8,192 tokens. A learned writer processes older text in chunks of 4,096 tokens, using both the chunk and the current memory weights.
- **Carrier** — Each stream has a 52.4M-parameter memory MLP. The writer adds updates to both weight matrices in a forward pass. The authors use LoRA during the third training stage to teach the language model to answer questions from memory.
- **Runtime** — Writes require no test-time gradients. At each decoding step, a learned gate can send the current hidden state to the memory MLP. The reader projects its output into a memory token that becomes the model’s next input.

When the authors removed the entire 60K-token LongHealth document from the prompt after writing it to memory, Qwen3.5-4B with FWEM scored 45.2% accuracy. The same backbone scored 39.0% without the document and 78.8% with the full text in context. On QuALITY, FWEM scored 39.9%, slightly below the 40.9% no-document baseline. [Paper](https://arxiv.org/abs/2612.27029) · [Full text](https://arxiv.org/html/2612.27029v1), §§2–3 and Table 4. [Code](https://github.com/sdkyuanpanda/FWEM)

<a name="parameterword"></a>

### ParameterWord: A Word-like System for Parametric Documents

ParameterWord lets an editor revise a fact in a compiled document and roll back that change without rebuilding the entire document.

- **Context source** — Each text block keeps a link to its source. An edit identifies the block that owns a fact and can supply a question paired with the replacement answer.
- **Carrier** — The compiler stores versioned LoRA updates or key–value prefixes. One variant initializes the updates with a frozen [Doc-to-LoRA](#doc-to-lora) generator and optionally refines only the final layer’s LoRA factors.
- **Runtime** — The reader selects blocks for each query and can fall back to the source. An edit creates a new version of the affected block, keeping the previous version available for rollback.

Across 380 edits to 75 documents with frozen Qwen3.5-4B, ParameterWord with direct Doc-to-LoRA generation scored 0% exact match on the target writes. Supervised refinement raised that score to 100%, but 9.74% of edits still caused at least one control answer to regress. The authors used the same target questions for supervision and evaluation, so this score leaves generalization to new questions open. [Paper](https://arxiv.org/abs/2612.32195) · [Full text](https://arxiv.org/html/2612.32195), §§4.2–4.4, §5.1 and Table 1. [Code](https://github.com/FengxianJi/ParameterWord)

<a name="memdelta"></a>

### MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates

MemDelta separates which parts of an agent's memory to revise from how much of each proposed change to accept.

- **Context source** — A frozen compiler encodes each dialogue session in order. New sessions can introduce a preference, revise an earlier one, or contain unrelated conversation.
- **Carrier** — A recurrent state stores the history. For Qwen3-8B, the packed state takes 352 KiB and the decoded LoRA takes 36 MiB. New writes resume from the state.
- **Runtime** — The writer subtracts projections along two learned directions per slot and merges the new content. A separate gate scales each slot's update. The main evaluation decodes one adapter per history before any queries and keeps answers out of memory.

Across PERMA, PersonaMem-v2, and PrefEval, MemDelta averaged 70.63% macro accuracy over three seeds. The authors' [RPMem](#rpmem) reproduction scored 64.39% with the same frozen compiler, decoder, and Qwen3-8B reader. The ablations attribute most of the gain to directional revision. The gate helped when the mix of distractors changed. [Paper](https://arxiv.org/abs/2612.32931) · [Full text](https://arxiv.org/html/2612.32931), §§2–3.3 and Table 1.

<a name="weights-and-knowledge"></a>

### What the Weights Say and What the Model Knows

Does a document adapter change more when the wording changes or when a fact changes? The answer depends on whether the comparison uses weights or predictions.

- **Context source** — The authors construct 192 reference documents about fictional people and companies. For each reference, they compare a paraphrase that preserves the facts with an edit that changes one fact while keeping the wording fixed.
- **Carrier** — [Doc-to-LoRA](#doc-to-lora) generates both low-rank factors. A second hypernetwork generates a 32 × 32 matrix per layer between shared factors. Both adapt the same frozen Gemma-2-2B-IT model.
- **Runtime** — Each document variant produces one adapter. The authors compare the effective weight updates by cosine similarity and the answer distributions by Jensen–Shannon divergence, holding the four questions fixed.

With the released Doc-to-LoRA checkpoint, the paraphrase ranked closer to the reference than the factual edit for 0% of references by weight similarity and 100% by answer distribution. Each question had 12 candidate answers. The probe leaves open how well weight similarity predicts changes in free-form answers. [Paper](https://arxiv.org/abs/2612.35664) · [Full text](https://arxiv.org/html/2612.35664), §§2–4 and Figure 1.
