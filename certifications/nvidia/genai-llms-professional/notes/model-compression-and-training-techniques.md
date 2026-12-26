# Compression, Encoder Training and Training Techniques

**Last reviewed:** 2026-12-26

NVIDIA's study guide lists several hands-on skills that the other notes touch only briefly: pruning, distillation, masked language modeling, contrastive loss, constrained decoding, gradient accumulation and ablation studies. This page covers each with a small example.

The results are real, from PyTorch 2.16.0, Transformers 5.27.1 and scikit-learn 1.10.0 on a 4-core CPU. The models are tiny, and some have random weights. Use the results to understand the method, not to predict what a large model will do.

## Getting embeddings from encoders and decoders

An **embedding** is a list of numbers that stands for a text's meaning. How you read it out depends on the model.

| Model | Each token sees | Usual way to get one vector |
|---|---|---|
| Encoder (BERT) | The whole text | Average of all real tokens, or the first token if the model was trained for it |
| Decoder (GPT, Llama) | Only earlier tokens | The last real token, because it has seen everything |

"Real" matters. Texts in a batch are padded to the same length, and padding must not count:

```python
def mean_pool(hidden, mask):
    mask = mask.unsqueeze(-1).float()
    return (hidden * mask).sum(1) / mask.sum(1)

last = mask.sum(1) - 1                               # index of the last real token
vector = hidden[torch.arange(len(hidden)), last]     # decoder, right padding
```

I embedded one 4-token text alone, and again with 4 padding tokens. The two vectors should be identical, which is a cosine similarity of 1:

```
encoder, average with mask         1.000
encoder, plain average             0.904
decoder, last real token           1.000
decoder, last position (padding)   0.179
```

The plain versions raise no error. They just return worse search results.

- **Mean pooling** - averaging the token vectors of a text into one embedding, leaving out padding tokens.
- **Last-token pooling** - using a decoder's vector for the final real token, the only one that has seen the whole text.

## Constrained decoding

**Constrained decoding** changes which tokens the model may choose. Before each step, every token that would break the rule gets a probability of zero:

```python
mask = torch.full_like(logits, float("-inf"))
mask[allowed_ids] = 0
probs = (logits + mask).softmax(-1)
```

With made-up scores where "I" is the top token, the free model starts "I think...". Limited to three labels, it answers `positive`, with 0.60, 0.27 and 0.13 for the three. The allowed set can also come from a JSON schema or a grammar, and then it changes at every step.

This guarantees the **form**, not the truth. A valid JSON object can hold a wrong number. A complete wrapper therefore does four things: builds the prompt, constrains the output, checks the values against business rules, and retries or hands over to a person when the check fails.

- **Constrained decoding** - blocking tokens that would break a required format, so the output always matches a schema, list or grammar.

## Pruning and sparsity

**Pruning** removes weights that matter little, often those closest to zero. I trained a digit classifier with 301,066 weights and set the smallest ones to zero, with no retraining:

| Weights removed | Accuracy | File size |
|---|---|---|
| None | 0.978 | 1.21 MB |
| 50% | 0.976 | 1.21 MB |
| 80% | 0.946 | 1.21 MB |
| 90% | 0.859 | 1.21 MB |
| 95% | 0.265 | 1.21 MB |

Two lessons. Accuracy holds for a while and then collapses, so test several levels. And **the file did not shrink**, because a zero takes as much space as any other number. Scattered zeros save nothing unless the storage format and the hardware can skip them.

| Kind | Removes | Effect |
|---|---|---|
| Unstructured | Single weights anywhere | Keeps accuracy best, needs special support to run faster |
| 2:4 sparsity | Two of every four weights | A pattern that NVIDIA GPUs since Ampere can speed up |
| Structured | Whole neurons, attention heads or layers | Smaller and faster everywhere, but costs more accuracy |

After pruning, train a little more to win back some accuracy.

- **Structured pruning** - removing whole neurons, heads or layers, which makes the model smaller and faster on any hardware.
- **2:4 sparsity** - a pattern with two zeros in every four weights, which NVIDIA GPUs from Ampere onward can accelerate.

## Quantization choices

The same classifier, changed from 32-bit floats to 8-bit integers after training, kept its accuracy (0.978) and went from 1.21 MB to 0.31 MB. Large language models are less forgiving, so always measure.

| Method | When it happens | Choose it when |
|---|---|---|
| Post-training, weights only | After training, no data needed | You want less memory with little work |
| Post-training with calibration | After training, with a few hundred sample inputs | You also want activations in 8 bits, for speed |
| Quantization-aware training | During training, with rounding simulated | Post-training costs too much accuracy, or you need 4 bits |

**Calibration** runs typical inputs through the model to find the range of its activations. Use inputs like those in production. A bad sample gives bad ranges.

Match the format to the hardware. A100 supports BF16, FP16 and INT8 well, but has no FP8. H100 adds FP8, which often keeps accuracy better than INT8 for language models. See [quantization in the TensorRT-LLM note](tensorrt-llm.md) for formats and commands.

- **Post-training quantization** - reducing a trained model's number format without retraining, sometimes with a small calibration set.
- **Quantization-aware training** - training while simulating low precision, so the model learns to tolerate rounding.
- **Calibration** - running sample inputs to find the range of activations before converting them to a smaller number format.

## Knowledge distillation

In **distillation**, a small student model learns to copy a large teacher. The student learns from the teacher's full set of probabilities. "80% a 7, 15% a 1" teaches more than the label "7".

```python
T = 3.0                                              # temperature
loss = F.kl_div(F.log_softmax(student / T, 1),
                F.softmax(teacher / T, 1),
                reduction="batchmean") * T * T
```

My teacher had 301,066 weights and the student 1,482, about 200 times fewer. Suppose only 60 of the 1,257 training images have labels. Average accuracy over 5 runs:

```
student, 60 labelled images                     0.758
student, copying the teacher on all images      0.935
student, if all 1,257 real labels were known    0.950
```

So distillation is most useful when you have plenty of inputs but few labels. When all real labels were available, they worked slightly better here. The student also inherits the teacher's mistakes. For commercial models, check that the licence allows you to train on their output.

- **Knowledge distillation** - training a small student model to match a larger teacher's output probabilities.
- **Distillation temperature** - a value that softens the teacher's probabilities so the student also learns from the less likely classes.

## Training objectives for encoders and decoders

| Objective | The model predicts | Used for |
|---|---|---|
| Causal language modeling (CLM) | The next token, from the ones before | GPT-style decoders |
| Masked language modeling (MLM) | Hidden tokens, from both sides | BERT-style encoders |
| Next sentence prediction (NSP) | Whether sentence B followed sentence A | The original BERT. Later models such as RoBERTa dropped it with no loss |

BERT's masking rule picks 15% of tokens. Of those, 80% become `[MASK]`, 10% become a random token, and 10% stay as they are. The loss counts only the picked tokens:

```python
picked = torch.rand(tokens.shape) < 0.15
labels = tokens.masked_fill(~picked, -100)           # -100 is ignored by the loss
action = torch.rand(tokens.shape)
inputs = tokens.clone()
inputs[picked & (action < 0.8)] = mask_id
swap = picked & (action >= 0.8) & (action < 0.9)
inputs[swap] = torch.randint(vocab_size, tokens.shape)[swap]
```

If you compute the loss on all tokens, the model gets a good score by copying its input.

For CLM the labels are the input moved by one position. Many libraries do that shift inside the model, so doing it yourself as well shifts twice.

- **Masked language modeling** - training an encoder to predict hidden tokens from the words on both sides.
- **Causal language modeling** - training a decoder to predict each next token from the tokens before it.

## Contrastive loss for embeddings

To train an embedding model, you need pairs that belong together, such as a question and its answer. **Contrastive loss** pulls each pair together and pushes it away from all other pairs in the batch:

```python
def info_nce(a, b, temperature=0.07):
    a, b = F.normalize(a, dim=-1), F.normalize(b, dim=-1)
    scores = a @ b.T / temperature                   # every a against every b
    return F.cross_entropy(scores, torch.arange(len(a)))
```

A useful check: if the model cannot tell texts apart, the loss equals the logarithm of the batch size. For 32 pairs that is ln(32) = 3.47, and the code gave 3.466. If your loss stays at that number, nothing is being learned.

Larger batches give more wrong answers to compare with, which usually helps. **Hard negatives**, texts that look similar but are wrong, help more than random ones. Watch for false negatives too: two questions in one batch that share an answer will be pushed apart by mistake.

- **Contrastive loss** - a training loss that pulls matching pairs together and pushes non-matching pairs apart.
- **Hard negative** - a wrong example that closely resembles the right one, which teaches an embedding model more than a random one.

## Early stopping and choosing metrics

**Early stopping** ends training when the validation score stops improving, and goes back to the best checkpoint.

1. Hold out validation data that is never trained on.
2. Evaluate every N steps.
3. Stop after a set number of checks with no real improvement. That number is the **patience**.
4. Restore the best checkpoint, not the last one.
5. Report the final result on separate test data.

| Phase | Watch |
|---|---|
| Pretraining | Validation loss, perplexity |
| Supervised fine-tuning | Validation loss and a task score |
| Preference tuning (DPO, RLHF, GRPO) | Reward and human or judge ratings. Reward alone can be gamed |
| After any tuning | The old tasks too, to catch forgetting |

- **Patience** - how many evaluations without improvement to allow before early stopping ends training.
- **Catastrophic forgetting** - losing abilities a model had before fine-tuning, found by testing the old tasks again.

## Tuning settings and proving what helped

Tune in this order, because the first ones matter most:

1. **Learning rate.** Try values on a log scale, such as 1e-5, 3e-5, 1e-4.
2. **Schedule.** Warm up for the first few percent of steps, then decay with a cosine or a straight line.
3. **Batch size.** If you raise it, the learning rate usually needs to rise as well.
4. **Method settings,** such as LoRA rank.

Random or Bayesian search beats a full grid once there are more than two or three settings. Run trials in parallel with one GPU each, and stop weak trials early.

An **ablation study** shows which part of a change helped. Turn off one part at a time and keep everything else fixed:

| Run | Quantized | Speculative decoding | Cache reuse | Measure |
|---|---|---|---|---|
| Full | Yes | Yes | Yes | Latency, quality |
| A | No | Yes | Yes | Latency, quality |
| B | Yes | No | Yes | Latency, quality |
| C | Yes | Yes | No | Latency, quality |

Use the same prompts, the same sampling settings and several seeds. If the difference between runs is no larger than the difference between seeds, you have not shown anything.

**Sampling settings** change results too. Beam search keeps several candidate sentences and suits translation, where one answer is close to right. It tends to give dull text in open conversation. Temperature below 1 makes output more predictable, and above 1 more varied.

- **Ablation study** - turning off one part of a system at a time to measure how much each contributes.
- **Learning rate warm-up** - starting with a small learning rate and raising it over the first steps to keep training stable.
- **Beam search** - keeping the best few partial outputs at each step instead of one, useful when there is a single close-to-right answer.

## Memory, attention and long inputs

**Key-value caching** saves the attention results of earlier tokens, so each new token needs only its own work. I generated 256 tokens with a small random model of 6 layers:

```
with cache       0.55 s
without cache    2.36 s
```

The tokens were identical, and the gap grows with length. The price is memory, which grows with every token. Ways to limit it:

| Method | Idea | Cost |
|---|---|---|
| Sliding-window attention | Each token sees only the last W tokens | Loses direct access to older text |
| Streaming attention | Keep the first few tokens and a recent window | Long conversations stay stable, but the middle is forgotten |
| Grouped-query attention | Heads share keys and values | Built in at training time |
| Paged cache | Store the cache in small blocks | Needs a server that supports it, such as vLLM or TensorRT-LLM |

**Attention as matrix multiplication.** Attention is mostly large matrix products, called **GEMM** (general matrix multiply). Tensor Cores are built for these. To spread the work over GPUs, tensor parallelism gives each GPU some of the attention heads and then combines the results. That needs a fast link, so keep it inside one NVLink-connected node.

**Gradient accumulation** gives a large batch on a small GPU. Run several small batches, add up their gradients, then update once:

```python
for i, (x, y) in enumerate(loader):
    loss = loss_fn(model(x), y) / steps              # do not forget to divide
    loss.backward()
    if (i + 1) % steps == 0:
        optimizer.step()
        optimizer.zero_grad()
```

Four batches of 8 gave the same gradient as one batch of 32, to within 2e-8. Without the division, the gradient was exactly 4 times too large. The result is a bigger effective batch, not faster training.

- **GEMM** - general matrix multiplication, the operation behind attention and linear layers that Tensor Cores speed up.
- **Gradient accumulation** - adding gradients from several small batches before one update, to imitate a larger batch.
- **Sliding-window attention** - letting each token attend only to the most recent tokens, which caps memory use on long inputs.

## Finding GPU bottlenecks

| What you see | Likely cause | Try |
|---|---|---|
| GPU use drops in a regular pattern | Waiting for data | More loader workers, pinned memory, prepared data |
| High GPU use, low Tensor Core activity | 32-bit math, or many small operations | BF16 or FP8, fused operations, compile the model |
| Out of memory at a random step | One long sequence | Limit or group by length, checkpointing, smaller batch with accumulation |
| Out of memory with free memory shown | Fragmentation | `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` |
| Many GPUs, poor scaling | Communication | Check NCCL and topology, use larger batches per GPU |
| Slow first step only | Compilation and warm-up | Leave it out of the measurement |

Work from the outside in. `nvidia-smi` or DCGM shows whether there is a problem. Nsight Systems shows where in time it is. The PyTorch profiler names the operation, and Nsight Compute explains one kernel. GPU work runs in the background, so call `torch.cuda.synchronize()` before you read a clock.

- **Nsight Systems** - NVIDIA's timeline profiler, which shows how CPU, GPU, memory copies and communication overlap.
- **Nsight Compute** - NVIDIA's profiler for one GPU kernel, used after a timeline shows which kernel is slow.

## Dynamo and Triton

The study guide writes "Dynamo-Triton", which was previously called Triton Inference Server. It serves many kinds of models, with dynamic batching and ensembles. **NVIDIA Dynamo** is a separate open-source framework for serving large language models across many GPUs and nodes. It works on top of vLLM, SGLang and TensorRT-LLM.

| Model type | Main cost | Serving advice |
|---|---|---|
| Encoder | One pass per request | Dynamic batching, small and fast |
| Decoder | One pass per output token, plus the cache | In-flight batching, watch cache memory |
| Encoder-decoder | One encoder pass, then one per output token | Reuse the encoder result for all output tokens |

- **Dynamo** - NVIDIA's open-source framework for serving generative models across many GPUs, working with engines such as vLLM and TensorRT-LLM.

**[📖 NVIDIA Dynamo](https://docs.nvidia.com/dynamo/)** - distributed serving

## Check yourself against the objectives

You should be able to extract an embedding without counting padding; explain what constrained decoding does and does not guarantee; say why pruning alone may not shrink a file; choose between post-training and quantization-aware methods; write a distillation loss; describe BERT's masking rule; read a contrastive loss that is not falling; design an ablation; and explain why gradient accumulation needs a division.
