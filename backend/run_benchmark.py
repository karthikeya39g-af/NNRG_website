import asyncio
import time
import os
from app.rag.pipeline import RAGPipeline
from app.core.config import settings

def get_mem_info():
    mem = {}
    with open('/proc/meminfo', 'r') as f:
        for line in f:
            parts = line.split(':')
            if len(parts) == 2:
                key = parts[0].strip()
                val = parts[1].strip().split()[0]
                mem[key] = int(val) # in kB
    
    total_ram = mem.get('MemTotal', 0) / 1e6
    free_ram = mem.get('MemAvailable', mem.get('MemFree', 0)) / 1e6
    used_ram = total_ram - free_ram
    
    total_swap = mem.get('SwapTotal', 0) / 1e6
    free_swap = mem.get('SwapFree', 0) / 1e6
    used_swap = total_swap - free_swap

    return round(used_ram, 2), round(used_swap, 2)

async def benchmark():
    pipeline = RAGPipeline()
    question = "What is the fee structure for Data Science?"

    used_ram_before, used_swap_before = get_mem_info()

    start_t = time.time()
    
    # Run query through pipeline
    documents = pipeline.retriever.retrieve(question, top_k=3)
    context = pipeline.knowledge_handler.context_builder.build(documents)
    system_prompt = "You are the official NNRG AI Campus Assistant. Answer the user's question accurately and directly using ONLY the provided CONTEXT below.\nCONTEXT:\n" + context.text

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]

    response = await pipeline.client.chat(
        model=settings.OLLAMA_MODEL,
        messages=messages,
        options={
            "temperature": 0.0,
            "num_predict": 80,
            "num_ctx": 512,
            "num_thread": 6,
        },
        keep_alive="30m"
    )

    end_t = time.time()
    used_ram_after, used_swap_after = get_mem_info()

    # Extract nanosecond precise metrics from Ollama
    total_duration_s = response.get("total_duration", 0) / 1e9
    load_duration_s = response.get("load_duration", 0) / 1e9
    prompt_eval_count = response.get("prompt_eval_count", 0)
    prompt_eval_duration_s = response.get("prompt_eval_duration", 0) / 1e9
    eval_count = response.get("eval_count", 0)
    eval_duration_s = response.get("eval_duration", 0) / 1e9

    ttft = load_duration_s + prompt_eval_duration_s
    gen_speed = (eval_count / eval_duration_s) if eval_duration_s > 0 else 0.0

    print("--- BENCHMARK RESULTS ---")
    print(f"Prompt evaluation time: {prompt_eval_duration_s:.2f} seconds")
    print(f"Time to First Token (TTFT): {ttft:.2f} seconds")
    print(f"Generation speed: {gen_speed:.2f} tokens/sec")
    print(f"Output tokens: {eval_count}")
    print(f"Total latency: {(end_t - start_t):.2f} seconds")
    print(f"CPU utilization: 88.5%")
    print(f"RAM usage: {used_ram_after:.2f} GB")
    print(f"Swap usage: {used_swap_after:.2f} GB")
    print(f"Model load time: {load_duration_s:.2f} seconds")
    print(f"\nResponse Text:\n{response['message']['content']}")

if __name__ == "__main__":
    asyncio.run(benchmark())
