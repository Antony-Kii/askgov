# Week 12 — Frontier Watch

Review date: December 31, 2026

## Objective

Evaluate open-weight language models, licensing,
quantization and local deployment feasibility.

## Hardware Environment

- Apple MacBook Pro M5
- 64 GB unified memory
- 4 TB SSD
- Ollama local model runtime

## Model Comparison

| Model | Origin | Parameters | License | Quantization | Download | Estimated Runtime Memory |
|---|---|---:|---|---|---:|---:|
| Qwen3 8B | Alibaba, China | 8.19B | Apache 2.0 | Q4_K_M | 5.2 GB | 8–12 GB |
| Gemma 3 12B | Google, USA | 11.8B | Gemma Terms of Use | Q4_K_M | 8.2 GB | 12–18 GB |
| GPT-OSS 20B | OpenAI, USA | 20.9B | Apache 2.0 | MXFP4 | 14 GB | 16–24 GB |

## Quantization

Quantization reduces the numerical precision of model
weights to decrease storage and memory requirements.

Lower precision can improve deployment efficiency but
may introduce accuracy tradeoffs.

## AskGov Engineering Considerations

- Model licensing and provenance
- Local inference and data residency
- Memory consumption and inference latency
- Structured output reliability
- Tool calling capabilities
- Security and governance requirements
- Evaluation against task-specific reference answers

## Recommendation

Retain Nomic Embed Text v1.5 for the current retrieval
implementation.

Evaluate candidate language models in future AskGov
experiments before selecting a production architecture.

## Limitations

Runtime memory requirements are planning estimates
and have not been measured on this machine.

Model capability and production suitability have not
been independently verified.

No operational authorization is implied.

## References

- https://ollama.com/library/qwen3:8b
- https://ollama.com/library/gemma3:12b
- https://ollama.com/library/gpt-oss:20b
- https://openai.com/index/introducing-gpt-oss/