# Open-Weight Model Licenses Compared

**In one line:** Read any open-weight model licence clause by clause, match it to your use case (SaaS, fine-tune, distil, redistribute, embed in a product), and decide in minutes whether you can ship.
**Last reviewed:** 2026-12-19

---

This is not legal advice. It is a reading guide. For anything with real money or risk attached, have a lawyer read the actual licence file for the exact model version you use.

## The short answer

Open-weight licences fall into three families. Which family a model is in tells you most of what you need.

| Family | Examples | What it means in practice |
|---|---|---|
| **Permissive** | Apache 2.0, MIT | Use, modify, host, sell and redistribute. You keep a notice and a copy of the licence. No usage caps, no naming rules. |
| **Custom community licence** | The Llama licences; the Gemma Terms of Use (Gemma 1 to 3; Gemma 4 moved to Apache 2.0) | Free for most people, but with extra conditions: a user-count test, a credit line, naming rules, and an acceptable use policy (AUP) that binds you. |
| **Use-restricted ("responsible AI") licence** | OpenRAIL-style licences | Permissive on the surface, but a list of banned uses that you must pass to anyone you give the model to. |

Which models sit in which family changes every few months. A clear trend is towards Apache 2.0 for new releases, and the dated table is in [open vs closed weights](../../explainers/concepts/open-vs-closed-weights.md). Do not trust a table, including that one, over the licence file on the model's own page for the version you download.

One word to be careful with: a custom licence is **not open source**. The Open Source Initiative (OSI) says Meta's Llama licences fail the Open Source Definition because they restrict fields of use and discriminate against some users, including the EU exclusion in Llama 4's policy ([OSI, 18 February 2025](https://opensource.org/blog/metas-llama-license-is-still-not-open-source), checked 2026-12-19). "Open weights" is the accurate term.

The rule that saves most time: **if it is Apache 2.0 or MIT, you can stop reading after the notice rules. If it is anything else, you must go through the eleven clauses below.**

## What this page adds

Existing pages list which model has which licence ([open vs closed weights](../../explainers/concepts/open-vs-closed-weights.md)) and name the traps in general ([copyright, training data and licences](../../safety/governance/ai-copyright-training-data-and-licenses.md)). This page does the next step: a clause checklist you can run on any licence, then worked answers for the five things builders actually do.

## The clause checklist

Open the licence file and look for each of these. Write down the answer. Anything you cannot answer is a question for a lawyer, not a guess.

1. **Grant.** Is it worldwide, royalty-free, and does it include commercial use? Non-commercial or research-only grants end your plan right here.
2. **Size or revenue test.** Some custom licences require a separate licence above a user count. Read exactly when the count is taken. In the Llama 4 licence it is a one-time test: if, on the Llama 4 release date, your products or services (including your affiliates') had more than 700 million monthly active users in the preceding calendar month, you must ask Meta for a licence ([Llama 4 licence, section 2](https://github.com/meta-llama/llama-models/blob/main/models/llama4/LICENSE), effective 5 April 2025, checked 2026-12-19). Growing past 700 million later does not trigger it.
3. **Attribution.** Must you show a credit line ("Built with ...") in the product or docs? Apache 2.0 and MIT only ask you to keep notices with copies you distribute.
4. **Naming rule.** Some licences force derived models to carry the base model's name in their own name. That matters if you publish a fine-tune.
5. **Acceptable use policy.** Is an AUP part of the licence? If yes, it is a contract term. Breaching it can end your licence.
6. **Pass-through.** Must you impose the same use limits on your own users or on people you give the weights to? OpenRAIL-style licences do this by design.
7. **Output terms.** Does the licence say anything about what you may do with outputs, for example train another model on them? Many permissive licences say nothing. Some custom ones do: Llama 4 lets you use its outputs to train another model, but if you distribute that model its name must start with "Llama"; the Gemma Terms of Use count a model trained on Gemma's synthetic outputs as a Model Derivative under the same terms. DeepSeek-R1's MIT release states outright that distillation into other models is allowed (sources below, checked 2026-12-19).
8. **Derivatives.** Does a fine-tune, merge or distilled model carry the base licence? Usually yes. A model distilled from, or fine-tuned on, a restricted base keeps those terms.
9. **Redistribution.** Can you republish the weights, a quantised copy, or an adapter? What must travel with them (licence text, NOTICE, AUP)?
10. **Patents.** Apache 2.0 includes an express patent grant from contributors and ends it if you sue claiming the work infringes a patent. MIT is silent on patents. Custom licences vary.
11. **Termination and change.** Can the licensor end the licence, and does a new model version come with new terms? Licence terms apply per version.

## Family by family

### Permissive: Apache 2.0 and MIT

Apache 2.0 asks you to: include a copy of the licence, keep copyright and attribution notices, keep any NOTICE file contents, and state if you changed files. It gives a patent licence. It does not give you the licensor's trademarks.

MIT is shorter: keep the copyright notice and the licence text with copies. That is all.

Neither limits who you serve, how many users you have, or what you build. Neither makes you publish your own code or fine-tuned weights, because neither is a copyleft licence. One caveat: the licence covers what the licensor owns. It does not remove other people's rights in the training data. That is the separate question in [AI copyright and training data](../../safety/governance/ai-copyright-training-data-and-licenses.md).

### Custom community licences

These are written for one model family, so read the real text. Typical clauses, using the Llama 4 Community License as the example (source: [Meta's licence file](https://github.com/meta-llama/llama-models/blob/main/models/llama4/LICENSE) and [Llama 4 Acceptable Use Policy](https://dev.meta.ai/llama/llama4/use-policy/), both checked 2026-12-19):

- A user-count test (700 million monthly active users, counted once, as of the release date) above which you need Meta's separate licence.
- A "Built with Llama" credit on a related website, user interface, blog post, about page or product documentation, plus a copy of the licence, whenever you distribute or make available the model, a derivative, or a product or service that contains it.
- A naming rule: a model you build with Llama materials or outputs and then distribute must have "Llama" at the start of its name.
- An AUP, incorporated into the licence by reference, so it binds you as a contract term. Meta can end the licence if you breach any term, and you must then delete the materials.
- A regional carve-out in the AUP: the rights to the multimodal Llama 4 models are not granted to individuals domiciled in, or companies with a principal place of business in, the European Union. End users of a product built on them are not covered by that exclusion.

Google's Gemma Terms of Use (Gemma 1 to 3; last modified 1 April 2026, checked 2026-12-19) work the same way in outline: a Prohibited Use Policy incorporated by reference, use restrictions you must pass to anyone you redistribute to, and a broad definition of Model Derivatives. Google claims no rights in the outputs you generate.

For a startup, the user-count test is almost never the problem. The naming rule, the credit line and the AUP are the ones that surprise people, because they are about how you publish and how you run the product, not about size.

### Use-restricted licences

OpenRAIL-style licences let you use, modify and redistribute, but list banned uses. The key feature is that the restrictions follow the model: downstream use, including redistribution and derivatives, must carry at least the same use restrictions ([RAIL naming convention, 18 August 2022](https://www.licenses.ai/blog/2022/8/18/naming-convention-of-responsible-ai-licenses), checked 2026-12-19). BLOOM's RAIL License v1.0 is a well-known example. If you embed such a model in a downloadable product, check that your end-user terms include the restrictions.

## Five things builders do, and what to check

| What you are doing | Clauses that matter | Permissive | Custom community licence |
|---|---|---|---|
| **Call it from your own SaaS** (you host, users only see outputs) | 1, 2, 5, 7 | Fine. Keep notices if you ship copies. | Check the user-count test and the AUP. Users see no weights, so weight-redistribution rules are not triggered, but the AUP still binds you, and Llama's credit line and licence copy apply to a service that contains the model too. |
| **Fine-tune for internal use** | 8, 5 | Fine. | The fine-tune keeps the base terms. Internal use usually avoids naming rules, but the AUP and the user-count test still apply. |
| **Publish your fine-tune on a model hub** | 3, 4, 8, 9 | Ship the licence text and notices. Say what you changed. | Naming rule, credit line, licence copy and AUP all apply to your release. Your own licence cannot be looser than the base. |
| **Distil it into a smaller model** | 7, 8 | Fine if the licence is silent on outputs. Check for any "do not use outputs to train other models" line. | Read clause 7 first. Llama 4 allows it but brings the naming rule; Gemma's terms make the student model a derivative under the same terms. See [quantization and distillation](../../learn/concepts/quantization-and-distillation.md) for what distillation involves. |
| **Ship it inside an app users download** | 6, 9, 5 | Include licence text and notices in the package. | You are redistributing: ship the licence text, pass through the AUP and use restrictions, show the credit line, and check any regional exclusion against where you and your users are. |

A quantised copy of a model is a derivative for licence purposes. Publishing a 4-bit version carries the same duties as publishing the original. See [small language models](../../learn/concepts/small-language-models.md) for why people do this.

## Read the licence from code, then read the file

Hub metadata gives a quick first filter. It is a tag set by the uploader, so treat it as a hint and always open the licence file afterwards.

```python
# Written for huggingface_hub 0.34 (pip install "huggingface_hub==0.34.*").
# Needs network access. Replace the repo ids with the models you are screening.
from huggingface_hub import model_info

def licence_tags(repo_id: str) -> list[str]:
    info = model_info(repo_id)
    return [t for t in (info.tags or []) if t.startswith("license:")]

for repo in ["Qwen/Qwen3-8B", "meta-llama/Llama-3.1-8B-Instruct"]:
    print(repo, licence_tags(repo))
```

Expected output is one line per repo, with a list such as `['license:apache-2.0']` (Qwen3-8B, checked 2026-12-19). A repo with a custom licence usually shows `license:other` or a named licence tag (Llama 3.1 8B Instruct shows `['license:llama3.1']`), which is your cue to open the licence file. Gated repos may need you to accept terms and log in before you can download weights, but the metadata call above does not need weights.

## A five-minute decision rule

1. Tag says `apache-2.0` or `mit`? Open the licence file once to confirm it matches. Ship with notices.
2. Anything else? Run the eleven clauses. Write one line per clause in your repo, next to the model name and version.
3. Any clause you cannot answer, or any use you are unsure the AUP allows? Ask a lawyer before launch, not after.
4. Re-run the check whenever you change model version. Terms are per version.

Keep the written answers. They double as evidence for your governance record, which regulators ask for. For general-purpose models there are also transparency duties that depend on whether a model is released under a free and open-source licence; see the [EU AI Act](../../safety/governance/eu-ai-act-compliance.md) guide.

## Common mistakes

- **Assuming "open" means "do anything".** A custom licence is a contract, and it is not open source in the OSI sense.
- **Copying a licence table from a blog post.** Tables go stale. Use the file on the model's page.
- **Forgetting the dataset.** A permissive model licence says nothing about licences on data you fine-tune with.
- **Mixing a restricted base into a published "Apache" fine-tune.** You cannot relicense what you do not own.
- **Skipping redistribution rules for quantised files.** GGUF and other repacked copies are derivatives.
- **Not recording the version.** When a model name stays the same and the licence changes, you need to know which one you shipped.

## Next steps

- [Open vs closed weights](../../explainers/concepts/open-vs-closed-weights.md) - the dated licence table and the safety debate
- [AI copyright, training data and licences](../../safety/governance/ai-copyright-training-data-and-licenses.md) - the other three buckets of IP risk
- [Model supply chain security](../../safety/security/model-supply-chain.md) - checking that the file you download is the file you meant to
- [Run a model locally](../../learn/day-one/run-a-model-locally.md) and [Local LLM runners compared](./local-llm-runners.md) - where these weights actually run

## Sources

All checked 2026-12-19.

- Apache License 2.0 text (sections 3, 4 and 6: patent grant and termination, redistribution conditions, trademarks): https://www.apache.org/licenses/LICENSE-2.0
- MIT License text: https://opensource.org/license/mit
- Meta, Llama 4 Community License Agreement (effective 5 April 2025): https://github.com/meta-llama/llama-models/blob/main/models/llama4/LICENSE
- Meta, Llama 4 Acceptable Use Policy (EU multimodal exclusion): https://dev.meta.ai/llama/llama4/use-policy/
- Google, Gemma Terms of Use (last modified 1 April 2026; points Gemma 4 to its own licence): https://gemma.ai/resources/terms/
- Google, Gemma releases (Gemma 4, 31 March 2026): https://gemma.ai/models/releases/
- DeepSeek-R1 model card, licence section (MIT, distillation allowed, distilled variants keep base licences): https://huggingface.co/deepseek-ai/DeepSeek-R1
- OpenAI, gpt-oss-120b model card (Apache 2.0): https://huggingface.co/openai/gpt-oss-120b
- Responsible AI Licenses, "Naming convention of responsible AI licenses" (18 August 2022): https://www.licenses.ai/blog/2022/8/18/naming-convention-of-responsible-ai-licenses
- Open Source Initiative, "Meta's LLaMa license is still not Open Source" (18 February 2025): https://opensource.org/blog/metas-llama-license-is-still-not-open-source
- Open Source Initiative, Open Source AI Definition: https://opensource.org/ai/open-source-ai-definition
