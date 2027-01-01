# Taxonomy guide

Each paper has one primary family based on the capability it produces or studies. **Context source**, **Carrier**, and **Runtime** describe how that capability is obtained and used. These tags let readers compare papers across families.

## Four primary families

| Family | Main contribution | Example |
|---|---|---|
| [Knowledge & Memory Internalization](../README.md#knowledge--memory-internalization) | Encodes knowledge or experience as memory that can be recalled, reused, composed, or updated. | [Doc-to-Atom](https://arxiv.org/abs/2606.12400) |
| [Task, Skill & Behavior Conditioning](../README.md#task-skill--behavior-conditioning) | Encodes instructions, skills, or examples as a change in how a model performs a task or behaves. | [DIAL](https://arxiv.org/abs/2610.31438) |
| [Domain, User & Modality Specialization](../README.md#domain-user--modality-specialization) | Adapts a model to a particular domain, user, data stream, or modality. | [HyperAlign](https://arxiv.org/abs/2601.15968) |
| [Executable Specialists & Weight-Space Programming](../README.md#executable-specialists--weight-space-programming) | Produces or studies executable specialists, policies, or programs represented in weights. | [TeNet](https://doi.org/10.24963/ijcai.2026/837) |

Choose the family that matches the primary contribution when the same input appears in several families. **User as Engram** uses a profile to preserve per-user knowledge, so it belongs in Knowledge & Memory Internalization. **Profile-to-PEFT** uses a profile to adapt a model to a user, so it belongs in Domain, User & Modality Specialization. Both use the `profile/history` tag. [User as Engram](https://arxiv.org/abs/2606.19172) · [Profile-to-PEFT](https://arxiv.org/abs/2510.16282)

What runs after generation also matters. [MoEGen](https://arxiv.org/html/2608.03275#S3) routes among expert codes to produce a LoRA for each input. The original language model applies that update, so the paper belongs to Task, Skill & Behavior Conditioning. [TeNet](reading-notes/specialists.md#tenet) produces a complete policy that can control a robot on its own.

## Reading the two tables

The [README](../README.md#taxonomy) gives a short description for each method. The [comparison matrix](comparison.md) explains the mechanism and lists each paper once, with its primary family first. A secondary listing in the README links back to the main entry and does not increase the badge counts.

- **Context source** names the input to the writer or generator. For [Code2LoRA](reading-notes/specialization.md#code2lora), Evo starts from a repository snapshot and then reads code changes.
- **Carrier** names what stores or applies the capability. Use `LoRA` when the difference is a layer choice or a training rule. Use `→` for conversion, `+` for parts used together and `or` for alternatives. For [MemDelta](reading-notes/memory.md#memdelta), `State → LoRA` shows that new observations update a persistent state and the model uses a decoded adapter.
- **Runtime** says when the model creates, selects, updates or reuses the carrier. Distinguish one adapter per document from one per query. Mention optimization when adaptation requires it.

## Context source, Carrier, and Runtime

| Dimension | What it describes | Tags |
|---|---|---|
| **Context source** | The content encoded or used to condition the method. Specify the input to the writer and name any intermediate representation, downstream input, or training signal when it matters. | `document`, `text-evidence`, `task-description`, `instruction/policy`, `skill`, `profile/history`, `trajectory/experience`, `query`, `prompt`, `demonstrations`, `verbal-feedback`, `reward`, `rules/specification`, `code`, `multimodal`, `denoising-state` |
| **Carrier** | The object used to store or execute the capability. Name the persistent state and its execution interface when both matter. | `LoRA`, `micro-LoRA`, `low-rank-update`, `adapter`, `bias-update`, `fast-weights`, `activation-shift`, `FFN-gate`, `FiLM`, `latent-state`, `operator`, `Engram-edit`, `full-network`, `policy-weights` |
| **Runtime** | How the carrier is prepared, selected, updated, and reused. Specify the trigger, whether it uses gradients, and what is reusable. | `one-shot-reusable`, `query-conditioned`, `instance-conditioned`, `step-conditioned`, `retrieval-routing`, `retrieval-composition`, `composition`, `recurrent`, `online-update`, `offline-distillation`, `offline-training`, `TTT`, `program-synthesis` |

Use multiple tags within a dimension when they describe distinct parts of the paper's mechanism. For example, a reusable adapter is `one-shot-reusable`, while an update generated for each input query is `query-conditioned`.

Use the most specific carrier supported by the paper. Use `LoRA` when the method applies LoRA factors, including when a hypernetwork generates them. Use `low-rank-update` for custom additive low-rank weight updates, such as the projections of context statistics in Generative Adapter and the recurrent state absorption in StreamAdapter. Use `adapter` for separate adaptation modules such as bottleneck adapters. [Generative Adapter §2.4](https://arxiv.org/html/2411.05877#S2.SS4) · [StreamAdapter §3.3](https://arxiv.org/html/2411.09289#S3.SS3)

The [comparison matrix](comparison.md) also includes **Role**. Its tags are `method`, `memory-system`, `behavior-control`, `domain-adaptation`, `analysis`, `benchmark`, and `framework`. For example, *Model of Models* studies when emitting a specialist is useful and is tagged `analysis`. [Paper](https://arxiv.org/abs/2608.21386)

For field and ordering conventions, see the [contribution guide](../CONTRIBUTING.md). The [paper registry](../data/papers.yaml) contains the full metadata for each entry.
