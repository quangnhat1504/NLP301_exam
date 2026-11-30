# Local AI Coding & Reasoning Benchmark (NLP301c — 11 PE Exams)

This branch (`local-ai-solver`) contains the complete local-AI evaluation, Python automation scripts, and local-AI-generated solutions across all **11 NLP301 PE exams (44 tasks / 110 total marks)**. `main` remains untouched.

---

## 1. Laptop Hardware & Inference Stack

| Component | Measured Spec |
| :--- | :--- |
| **CPU** | 11th Gen Intel(R) Core(TM) i5-11320H @ 3.20GHz (4 cores / 8 threads, AVX-512 / `ggml-cpu-icelake.dll`) |
| **RAM** | 31.74 GB total (~22.25 GB free at idle) |
| **iGPU** | Intel(R) Iris(R) Xe Graphics (16,253 MiB UMA shared memory) |
| **Runtime** | `llama.cpp` build `12847` (`llama-server.exe` + `llama-bench.exe`) |

### Key Hardware Tuning Findings
1. **CPU (`-dev none -ngl 0`) vs Iris Xe Vulkan (`-ngl 99`)**:
   - On `Qwen2.5-Coder-7B-Instruct-Q4_K_M`, Vulkan accelerated prompt ingestion (`122.74 tok/s` vs `101.59 tok/s`), **but token generation was slower on Vulkan (`4.03 tok/s`) than CPU (`4.72 tok/s`)** due to UMA memory bandwidth and lack of matrix cores.
   - Loading the 15.25 GiB MoE model with Vulkan enabled caused `vk::Device::allocateMemory: ErrorOutOfDeviceMemory` during compute buffer reservation. Disabling Vulkan (`GGML_VK_VISIBLE_DEVICES=-1` and `-dev none -ngl 0 -t 6 -np 1`) resolved this completely.
2. **Why Sparse MoE Wins on CPU Laptops**:
   - `Qwen3-Coder-30B-A3B-Instruct-IQ4_XS` has **30.53B total parameters** (fitting in 32 GB RAM at `15.25 GiB`) yet activates only **~3.3B parameters per token**, yielding **9.11 tok/s** (`llama-bench`) and **9.04 tok/s** end-to-end — **~2x faster** than 7B–9B dense models!
3. **Why Reasoning Models Need a Token Budget (`--reasoning-budget`)**:
   - Without a cap, `DeepSeek-R1-0528-Qwen3-8B` spent **714.74s (2,560 tokens)** thinking on a single simple function (`jaccard_similarity`).
   - Adding `--reasoning-budget 350` (`Qwen3.5-9B`) or `450` (`DeepSeek-R1-0528-Qwen3-8B`) preserved Chain-of-Thought accuracy while keeping latency practical.

---

## 2. Raw Hardware Speed (`llama-bench`, CPU `-dev none`)

| Model | File Size | Architecture | Prompt (`pp256`) | Decode (`tg64`) |
| :--- | :---: | :--- | :---: | :---: |
| **`Qwen3-Coder-30B-A3B-Instruct-IQ4_XS`** | 15.25 GiB | 30.53B MoE (3.3B active) | 65.30 tok/s | **9.11 tok/s** |
| **`Qwen2.5-Coder-7B-Instruct-Q4_K_M`** | 4.36 GiB | 7.62B Dense Coder | 101.59 tok/s | 4.72 tok/s |
| **`Cube-Python_v2` (`Qwen2.5-Coder-3B-Instruct Q6_K`)** | 2.43 GiB | 3.09B Dense Coder | 110.34 tok/s | 7.69 tok/s |
| **`Cube-Python` (`CodeLlama-7B-Python-hf Q6_K`)** | 5.15 GiB | 6.74B Base Python | 20.84 tok/s | 2.31 tok/s |
| **`Qwen3.5-9B-Q4_K_M`** | 5.28 GiB | 8.95B Hybrid Dense | 34.74 tok/s | 4.02 tok/s |
| **`DeepSeek-R1-0528-Qwen3-8B-Q4_K_M`** | 4.68 GiB | 8.19B Distilled Reasoning | 28.75 tok/s | 3.94 tok/s |

---

## 3. Head-to-Head Accuracy on 6-Exam Benchmark Subset (`02, 04, 06, 08, 10, 11` — 60 Marks)

All models were prompted strictly from each question's `README.md` specification + function signature + `__main__` starter stub (never reading `main`'s reference implementations for exams `01`–`04`), with up to 2 self-repair passes using the starter `__main__` sample output and failure feedback.

| Model | Zero-Shot | Final (w/ Repair) | Avg Decode Speed | Subset Time | Notable Strength / Weakness |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`Qwen3-Coder-30B-A3B-Instruct-IQ4_XS`** | **48 / 60 (80.0%)** | **54 / 60 (90.0%)** | **9.41 tok/s** | **1,335.27s** | Fastest & highest accuracy; aced `02`, `08`, `10`, `11` (`10/10`) |
| **`Qwen3.5-9B-Q4_K_M`** (`budget=350`) | 45 / 60 (75.0%) | 51 / 60 (85.0%) | 3.89 tok/s | 6,076s | Strong repair on `02` (`10/10`), slower due to thinking overhead |
| **`DeepSeek-R1-0528-Qwen3-8B-Q4_K_M`** (`budget=450`) | 45 / 60 (75.0%) | 51 / 60 (85.0%) | 4.01 tok/s | 7,228s | **Only model** to pass `04/Q3` (`$usd123` boundary edge case -> `10/10` on `04`) |
| **`Qwen2.5-Coder-7B-Instruct-Q4_K_M`** | 42 / 60 (70.0%) | 45 / 60 (75.0%) | 4.63 tok/s | 1,552s | Fast baseline, weaker on subtle regex/NLTK tasks (`11`: `4/10`) |
| **`Cube-Python_v2` (`Qwen2.5-Coder-3B Q6_K`)** | 40 / 60 (66.7%) | 43 / 60 (71.7%) | 7.16 tok/s | 1,513s | From `NguyenDinhHieu/Cube-Python-1.0`; struggles on `02` (`4/10`), `04` (`5/10`) |
| **`Cube-Python` (`CodeLlama-7B-Python Q6_K`)** | 0 / 10 (Exam `02` only) | — | ~3.3 tok/s | 973s (`02` only) | Base completion model (not Instruct); overflows 768-tok cap per question |

---

## 4. Full 11-Exam Scorecard — Winner: `Qwen3-Coder-30B-A3B-Instruct-IQ4_XS`

- **Zero-shot total**: **94 / 110 (85.5%)**
- **Final total (after self-repair)**: **104 / 110 (94.5%)**
- **Perfect 10/10 exams**: **9 / 11 exams** (`01`, `02`, `03`, `05`, `07`, `08`, `09`, `10`, `11`)
- **Average speed**: **9.04 tok/s** | **Total time (all 11 exams + repairs)**: **2,641.86s** (~44 min)

| Exam | Zero-Shot | Final | Failed Questions (if any) |
| :--- | :---: | :---: | :--- |
| `01_SU26_PE_1015` | 10 / 10 | **10 / 10** | — |
| `02_SU26_RE_1111` | 4 / 10 | **10 / 10** | — (fixed `Q3`, `Q4` on repair 1) |
| `03_SP26_A_303_6522` | 10 / 10 | **10 / 10** | — |
| `04_SP26_B_401` | 7 / 10 | **7 / 10** | `Q3` (`extract_forum_tags` missed `$usd123` boundary) |
| `05_SP26_C_312_6397_6542` | 8 / 10 | **10 / 10** | — (fixed `Q2` on repair 2) |
| `06_SP26_D_400_6543` | 7 / 10 | **7 / 10** | `Q3` (`extract_job_titles`) |
| `07_FA25_PE1_5691` | 10 / 10 | **10 / 10** | — |
| `08_SU24_PE1_2632` | 10 / 10 | **10 / 10** | — (spaCy `en_core_web_sm` NER passed 0-shot) |
| `09_SP24_PE2_1973` | 8 / 10 | **10 / 10** | — (fixed `Q1` nationality map on repair 2) |
| `10_SP24_PE1_1904` | 10 / 10 | **10 / 10** | — |
| `11_SU23_PE2_663` | 10 / 10 | **10 / 10** | — (NLTK `WordPunctTokenizer`, `FreqDist`, `pair_pronouns_objects` 0-shot) |

---

## 5. How to Run Your Local Coding AI via Python

1. **Start the local model server** (recommended MoE model):
   ```powershell
   $env:GGML_VK_VISIBLE_DEVICES = "-1"
   C:\Users\qnhat\tools\llama-cpp\llama-server.exe `
     -m C:\Users\qnhat\models\Qwen3-Coder-30B-A3B-Instruct-IQ4_XS.gguf `
     -dev none -ngl 0 -t 6 -np 1 -c 4096 --host 127.0.0.1 --port 8080
   ```
2. **Call it from Python** for any coding prompt or file:
   ```powershell
   python ask_local_ai.py --file pe_exams\06_SP26_D_400_6543\Q3.py --code-only
   ```
3. **Re-run the full 11-exam benchmark** with any local model:
   ```powershell
   python local_ai_solver.py --api-base http://127.0.0.1:8080 --model Qwen3-Coder-30B-A3B-Instruct-IQ4_XS --mode repair --max-retries 2 --report benchmark_results/custom_run.json
   ```
