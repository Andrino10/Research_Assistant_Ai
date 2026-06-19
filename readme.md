# 🎓 Research Assistant AI

## Deskripsi Proyek

Research Assistant AI adalah sistem asisten penelitian berbasis Natural Language Processing (NLP) dan Large Language Model (LLM) yang dirancang untuk membantu mahasiswa dalam memahami metodologi penelitian, statistik penelitian, serta penyusunan skripsi dan proposal penelitian.

Sistem ini menerapkan pendekatan Retrieval Augmented Generation (RAG) dengan memanfaatkan FAISS sebagai vector database, LangChain sebagai framework pengelolaan LLM, LangGraph sebagai pengatur alur kerja AI, LangSmith sebagai alat monitoring dan evaluasi, serta model Gemma 3 yang dijalankan secara lokal menggunakan Ollama.

Proyek ini dikembangkan sebagai tugas Ujian Akhir Semester (UAS) Mata Kuliah Natural Language Processing (NLP).

---

## Fitur Utama

### 📚 Tanya Jawab Metodologi Penelitian

Pengguna dapat mengajukan pertanyaan terkait:

* Penelitian kuantitatif
* Penelitian kualitatif
* Validitas
* Reliabilitas
* Populasi dan sampel
* Teknik pengumpulan data
* Analisis statistik
* Penyusunan skripsi

### 📝 Analisis Judul Penelitian

Sistem dapat membantu menganalisis judul penelitian dan memberikan rekomendasi:

* Jenis penelitian
* Variabel penelitian
* Instrumen penelitian
* Metode analisis data
* Hipotesis penelitian

### 🔎 Retrieval Augmented Generation (RAG)

Jawaban yang diberikan tidak hanya berasal dari model AI, tetapi juga memanfaatkan knowledge base penelitian yang tersimpan dalam vector database FAISS.

### 📊 Monitoring dengan LangSmith

Setiap proses retrieval dan generation dapat dipantau melalui dashboard LangSmith untuk keperluan evaluasi dan debugging.

---

## Teknologi yang Digunakan

| Teknologi             | Fungsi                     |
| --------------------- | -------------------------- |
| LangChain             | Framework pengelolaan LLM  |
| LangGraph             | Workflow orchestration     |
| LangSmith             | Monitoring dan tracing     |
| Ollama                | Menjalankan model AI lokal |
| Gemma 3               | Large Language Model       |
| FAISS                 | Vector database            |
| Sentence Transformers | Embedding dokumen          |
| Streamlit             | User Interface             |
| Python                | Bahasa pemrograman         |

---

## Arsitektur Sistem

```text
Pengguna
    │
    ▼
Streamlit UI
    │
    ▼
LangGraph Workflow
    │
    ▼
Retriever
    │
    ▼
FAISS Vector Database
    │
    ▼
Dokumen Relevan
    │
    ▼
Gemma 3 (Ollama)
    │
    ▼
Jawaban AI
```

---

## Implementasi LangChain

LangChain digunakan untuk:

* Pengelolaan model LLM
* Prompt engineering
* Retrieval dokumen
* Integrasi RAG
* Embedding management

Contoh penggunaan:

* HuggingFaceEmbeddings
* FAISS Vector Store
* ChatOllama

---

## Implementasi LangGraph

LangGraph digunakan untuk membangun workflow AI berbasis state.

Workflow:

```text
START
  │
  ▼
Retrieve Document
  │
  ▼
Generate Answer
  │
  ▼
END
```

Node yang digunakan:

1. Retrieve Node
2. Generate Node

---

## Implementasi LangSmith

LangSmith digunakan untuk:

* Monitoring workflow
* Tracing proses AI
* Evaluasi prompt
* Analisis retrieval
* Analisis response model

Dashboard LangSmith menampilkan:

* Input
* Output
* Execution Trace
* Retriever Result
* Latency

---

## Struktur Folder

```text
research_assistant_ai/
│
├── .env
├── app.py
├── test_graph.py
├── requirements.txt
│
├── data/
│   ├── metodologi.txt
│   ├── statistik.txt
│   └── panduan.txt
│
├── faiss_index/
│
├── graph/
│   ├── __init__.py
│   └── workflow.py
│
└── rag/
    ├── __init__.py
    ├── ingest.py
    └── retriever.py
```

---

## Instalasi

### Clone Repository

```bash
git clone https://github.com/USERNAME/Research-Assistant-AI.git

cd Research-Assistant-AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Jalankan Ollama

```bash
ollama serve
```

### Download Model Gemma 3

```bash
ollama pull gemma3:4b
```

---

## Membuat Vector Database

Jalankan:

```bash
python rag/ingest.py
```

Output:

```text
FAISS Index berhasil dibuat
```

---

## Menjalankan Sistem

```bash
python -m streamlit run app.py
```

Buka browser:

```text
http://localhost:8501
```

---

## Contoh Pertanyaan

### Tanya Jawab

```text
Apa itu penelitian kuantitatif?
```

```text
Apa itu penelitian kualitatif?
```

```text
Apa itu validitas?
```

```text
Apa itu reliabilitas?
```

```text
Bagaimana cara menentukan sampel penelitian?
```

### Analisis Judul

```text
Pengaruh Media Sosial terhadap Minat Belajar Mahasiswa Universitas Islam Riau
```

---

## Screenshot
## Screenshot Program

### Halaman Utama
<img src="SCREENSHOOT_PROGRAM/Halaman%20Utama.png" width="800">

### Hasil Analisis
<img src="SCREENSHOOT_PROGRAM/Hasil%20Analisis(1).png" width="800">

<img src="SCREENSHOOT_PROGRAM/Hasil%20Analisis(2).png" width="800">

<img src="SCREENSHOOT_PROGRAM/Hasil%20Analisis(3).png" width="800">

### Dashboard LangSmith
<img src="SCREENSHOOT_PROGRAM/langsmith.png" width="800">

---

## Hasil Implementasi

Berdasarkan hasil pengujian, sistem berhasil:

* Mengambil dokumen relevan menggunakan FAISS
* Melakukan retrieval menggunakan LangChain
* Menjalankan workflow menggunakan LangGraph
* Menghasilkan jawaban menggunakan Gemma 3
* Melakukan monitoring menggunakan LangSmith
* Menyediakan antarmuka pengguna berbasis Streamlit

---

## Pengembang

Nama: Andrino Syaddani

NPM : 233510307

Kelas : 6C

Program Studi: Teknik Informatika

Mata Kuliah: Natural Language Processing (NLP)

Universitas Islam Riau

Tahun: 2026

---

## Lisensi

Proyek ini dibuat untuk keperluan akademik dan pembelajaran pada mata kuliah Natural Language Processing (NLP).
