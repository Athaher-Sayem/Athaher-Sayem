# GitHub Scan Report — Athaher Sayem

**Scan date:** 2026-12-08  
**Scope:** 61 non-fork repositories — **24 public**, **37 private**, 0 forks.  
**Method:** GitHub CLI metadata + language-byte API + shallow clones + dependency manifests + source imports + file-type analysis. 55 technical repositories were cloned and scanned; 6 personal/design-only repositories were skipped. One repository with Windows-invalid paths was inspected through its Git tree instead of a checkout.

> **Privacy note:** this report is written to be safe to commit to a public repository. Private repository names, links and code are **not** included. Private repositories were inspected only to validate skills and are shown as counts. No private code or secrets are reproduced here.

---

## 1. Evidence table

**Strength rule:** 1 repo = Familiar · 2–4 repos = Proficient · 5+ repos = Core.

| Technology | Category | Public repositories found | Private | Total | Strength |
|---|---|---|---|---:|---:|---|
| Python | Language | 11 — AI_Health_Checkup, Auto_Backup_System, E-COM_Store, Elden_RING, Event-Management, Phimart, Portfolio, Portfolio-Sayem, Rag-Document, Student_Management, demo-production | 23 | 34 | **Core** |
| JavaScript | Language | 16 — AI_Health_Checkup, Athaher-Sayem, Auto_Backup_System, Bank-Managemnt-Project, CNN_CIFAR_10, Drinks, E-COM_Store, Elden_RING, Event-Management, Phimart, Port, Portfolio, Portfolio-Sayem, Rag-Document, architecture-overview, demo-production | 22 | 38 | **Core** |
| TypeScript | Language | 2 — E-COM_Store, Portfolio-Sayem | 3 | 5 | **Core** |
| Java | Language | 2 — Library-Management, Phitron | 0 | 2 | **Proficient** |
| C | Language | 1 — Phitron | 2 | 3 | **Proficient** |
| C++ | Language | 4 — Bank-Managemnt-Project, Dynamic-Programming, Phitron, Some-Random | 0 | 4 | **Proficient** |
| HTML | Language / UI | 21 — 21 public web/UI repos | 30 | 51 | **Core** |
| CSS | Language / UI | 22 — 22 public web/UI repos | 30 | 52 | **Core** |
| SQL | Language / data | 4 — E-COM_Store, Event-Management, Phimart, demo-production | 12 | 16 | **Core** |
| Bash / shell scripting | Language / tooling | 2 — Auto_Backup_System, demo-production | 2 | 4 | **Proficient** |
| Django | Backend | 3 — Event-Management, Phimart, demo-production | 13 | 16 | **Core** |
| Django REST Framework | Backend / API | 1 — Phimart | 3 | 4 | **Proficient** |
| FastAPI | Backend / API | 3 — AI_Health_Checkup, E-COM_Store, Rag-Document | 4 | 7 | **Core** |
| Flask | Backend | 2 — Elden_RING, Portfolio | 2 | 4 | **Proficient** |
| Celery | Backend / async | 0 — — | 2 | 2 | **Proficient** |
| Django Channels / WebSockets | Backend / realtime | 0 — — | 2 | 2 | **Proficient** |
| JWT authentication | Backend / auth | 1 — Phimart | 2 | 3 | **Proficient** |
| Djoser / OAuth | Backend / auth | 1 — Phimart | 0 | 1 | **Familiar** |
| Argon2 password hashing | Backend / security | 1 — E-COM_Store | 1 | 2 | **Proficient** |
| SSE streaming | Backend / realtime | 1 — Rag-Document | 2 | 3 | **Proficient** |
| HTMX | Frontend / backend | 0 — — | 1 | 1 | **Familiar** |
| PyMuPDF (PDF parsing) | Backend / documents | 2 — AI_Health_Checkup, Rag-Document | 0 | 2 | **Proficient** |
| Tesseract OCR | AI / documents | 1 — AI_Health_Checkup | 0 | 1 | **Familiar** |
| React | Frontend | 3 — AI_Health_Checkup, E-COM_Store, Portfolio-Sayem | 8 | 11 | **Core** |
| Next.js | Frontend | 1 — Portfolio-Sayem | 2 | 3 | **Proficient** |
| Vite | Frontend / tooling | 2 — AI_Health_Checkup, E-COM_Store | 6 | 8 | **Core** |
| Tailwind CSS | Frontend | 2 — Event-Management, Portfolio-Sayem | 7 | 9 | **Core** |
| React Router | Frontend | 0 — — | 4 | 4 | **Proficient** |
| Framer Motion | Frontend / motion | 1 — Portfolio-Sayem | 0 | 1 | **Familiar** |
| TanStack Query | Frontend / data | 1 — E-COM_Store | 1 | 2 | **Proficient** |
| PostgreSQL | Database | 4 — E-COM_Store, Event-Management, Phimart, demo-production | 11 | 15 | **Core** |
| SQLite | Database | 2 — Phimart, demo-production | 12 | 14 | **Core** |
| Redis | Database / cache | 0 — — | 3 | 3 | **Proficient** |
| ChromaDB | Vector database | 1 — Rag-Document | 1 | 2 | **Proficient** |
| PyTorch | AI / ML | 2 — CNN_CIFAR_10, ML-Train | 3 | 5 | **Core** |
| TensorFlow | AI / ML | 0 — — | 1 | 1 | **Familiar** |
| scikit-learn | AI / ML | 1 — ML-Train | 6 | 7 | **Core** |
| pandas | Data / ML | 1 — ML-Train | 5 | 6 | **Core** |
| NumPy | Data / ML | 1 — ML-Train | 8 | 9 | **Core** |
| Matplotlib | Data / ML | 2 — ML-Train, Sell_Pattern-AI | 3 | 5 | **Core** |
| Seaborn | Data / ML | 2 — ML-Train, Sell_Pattern-AI | 1 | 3 | **Proficient** |
| Jupyter Notebook | AI / ML | 3 — CNN_CIFAR_10, ML-Train, Sell_Pattern-AI | 5 | 8 | **Core** |
| Kaggle | AI / ML platform | 1 — ML-Train | 1 | 2 | **Proficient** |
| Google Colab | AI / ML platform | 2 — CNN_CIFAR_10, ML-Train | 2 | 4 | **Proficient** |
| MLflow | MLOps | 0 — — | 1 | 1 | **Familiar** |
| Hugging Face Transformers | AI / NLP | 0 — — | 2 | 2 | **Proficient** |
| Sentence Transformers | AI / NLP | 0 — — | 2 | 2 | **Proficient** |
| Federated Learning | AI research | 0 — — | 4 | 4 | **Proficient** |
| Medical imaging / HAM10000 / skin lesion | AI research | 0 — — | 2 | 2 | **Proficient** |
| Healthcare AI | AI research | 1 — AI_Health_Checkup | 2 | 3 | **Proficient** |
| Differential Privacy / Grad-CAM | AI research | 0 — — | 1 | 1 | **Familiar** |
| LangChain | LLM / RAG | 1 — Rag-Document | 4 | 5 | **Core** |
| LangGraph | LLM / agents | 0 — — | 4 | 4 | **Proficient** |
| RAG pipelines | LLM / RAG | 1 — Rag-Document | 4 | 5 | **Core** |
| OpenAI API | LLM / API | 1 — Rag-Document | 2 | 3 | **Proficient** |
| Gemini API | LLM / API | 1 — AI_Health_Checkup | 0 | 1 | **Familiar** |
| Groq API | LLM / API | 0 — — | 1 | 1 | **Familiar** |
| Agno | LLM / agents | 0 — — | 1 | 1 | **Familiar** |
| Streamlit | LLM / UI | 0 — — | 1 | 1 | **Familiar** |
| Git | DevOps / tooling | 23 — all scanned public repos with a Git history | 32 | 55 | **Core** |
| Docker | DevOps | 2 — E-COM_Store, demo-production | 4 | 6 | **Core** |
| Docker Compose | DevOps | 0 — — | 3 | 3 | **Proficient** |
| Nginx | DevOps | 0 — — | 1 | 1 | **Familiar** |
| Gunicorn | DevOps | 1 — demo-production | 2 | 3 | **Proficient** |
| WhiteNoise | DevOps | 2 — Phimart, demo-production | 2 | 4 | **Proficient** |
| Playwright | Testing / automation | 2 — AI_Health_Checkup, Portfolio-Sayem | 5 | 7 | **Core** |
| Cloudinary | Media / cloud | 1 — Phimart | 0 | 1 | **Familiar** |
| AWS S3 (boto3) | Cloud / storage | 0 — — | 1 | 1 | **Familiar** |
| Data Structures & Algorithms | Core CS | 3 — Dynamic-Programming, Phitron, Some-Random | 2 | 5 | **Core** |
| Competitive Programming | Core CS | 3 — Dynamic-Programming, Phitron, Some-Random | 2 | 5 | **Core** |
| OOP | Core CS | 3 — Bank-Managemnt-Project, Library-Management, Phitron | 1 | 4 | **Proficient** |
| Flex / Bison | Core CS | 0 — — | 2 | 2 | **Proficient** |
| Cisco Packet Tracer | Core CS / networking | 1 — Portfolio (project copy only) | 0 | 1 | **Familiar** |

### What the counts mean

- Counts include private evidence only as supporting validation. The public repositories listed in the table are the ones a visitor can inspect.
- A technology is counted once per repository, not once per file. A repo using Django + DRF + PostgreSQL counts in all three rows.
- Some repositories contain both the original project and a recent static `showcase-design/` page. GitHub language bytes and primary-language labels are therefore skewed toward HTML/JavaScript in several repos.
- Static showcase pages were **not** treated as proof of a backend framework unless the actual project code or manifest contained it.

---

## 2. Public repository inventory

All 24 public, non-fork repositories. “Last push” is not a reliable recency signal here: many repositories were batch-updated on 2026-11-07 with showcase pages.

| Repository | GitHub primary | Language bytes (top shares) | Stars | Last push | What it actually is | README |
|---|---|---|---:|---|---|---|
| [Student_Management](https://github.com/Athaher-Sayem/Student_Management) | Python | Python 51.7%, HTML 48.3% | 0 | 2026-11-07 | Python console student-list program; current repo also contains a static design showcase. | Design-showcase README |
| [Some-Random](https://github.com/Athaher-Sayem/Some-Random) | HTML | HTML 100% | 0 | 2026-11-07 | C++ OOP/linked-list exercises; current repo is mostly a static showcase page. | Design-showcase README |
| [Sell_Pattern-AI](https://github.com/Athaher-Sayem/Sell_Pattern-AI) | Jupyter Notebook | Jupyter Notebook 99.4%, HTML 0.6% | 1 | 2026-11-07 | Customer segmentation notebook: cleaning, feature engineering, PCA, K-Means vs Ward clustering; live project homepage. | Complete |
| [Portfolio](https://github.com/Athaher-Sayem/Portfolio) | CSS | CSS 39.6%, HTML 31.1%, JavaScript 16.9%, Python 12.4% | 1 | 2026-11-07 | Flask + Bootstrap personal portfolio site. | Complete |
| [Port](https://github.com/Athaher-Sayem/Port) | HTML | HTML 87.2%, JavaScript 12.8% | 0 | 2026-11-07 | Static editorial portfolio design concept. | Design-showcase README |
| [Phitron](https://github.com/Athaher-Sayem/Phitron) | C++ | C++ 95%, HTML 4.3%, Java 0.6%, C 0.1% | 0 | 2026-11-07 | C++ DSA/competitive-programming practice archive (166 .cpp files; some Java). | Design-showcase README |
| [Phimart](https://github.com/Athaher-Sayem/Phimart) | JavaScript | JavaScript 58.6%, CSS 28.2%, Python 10.9%, HTML 2.2% | 1 | 2026-11-07 | Django REST Framework e-commerce API (JWT/Djoser, Cloudinary, PostgreSQL/SQLite). | Misleading (claims Node/Express) |
| [ML-Train](https://github.com/Athaher-Sayem/ML-Train) | Jupyter Notebook | Jupyter Notebook 99.9%, HTML 0.1% | 0 | 2026-11-07 | Jupyter notebooks for ML/DL coursework (KNN, midterm, CNN). | Design-showcase README |
| [Library-Management](https://github.com/Athaher-Sayem/Library-Management) | Java | Java 92%, HTML 8% | 1 | 2026-11-07 | Java console library management app. | Complete |
| [Event-Management](https://github.com/Athaher-Sayem/Event-Management) | HTML | HTML 68.6%, Python 31.1%, JavaScript 0.2%, CSS 0% | 1 | 2026-11-07 | Django event platform: role-based dashboards, RSVP, PostgreSQL, Tailwind. | No project README |
| [Elden_RING](https://github.com/Athaher-Sayem/Elden_RING) | HTML | HTML 49.7%, Python 33.1%, CSS 16%, JavaScript 1.2% | 0 | 2026-11-07 | Flask + SQLAlchemy DBMS/game-theory character app with a detailed README. | Complete |
| [Dynamic-Programming](https://github.com/Athaher-Sayem/Dynamic-Programming) | HTML | HTML 58%, JavaScript 42% | 1 | 2026-11-07 | C++ DP solutions stored as extensionless files; repo now mostly a design showcase. | No project README |
| [Drinks](https://github.com/Athaher-Sayem/Drinks) | JavaScript | JavaScript 52.9%, HTML 33%, CSS 14.1% | 1 | 2026-11-07 | Frontend-only cocktail-search design concept. | Design-showcase README |
| [CNN_CIFAR_10](https://github.com/Athaher-Sayem/CNN_CIFAR_10) | Jupyter Notebook | Jupyter Notebook 66.5%, HTML 24.5%, JavaScript 9% | 1 | 2026-11-07 | PyTorch CNN from scratch on CIFAR-10 (74.7% accuracy). | Complete |
| [Bank-Managemnt-Project](https://github.com/Athaher-Sayem/Bank-Managemnt-Project) | C++ | C++ 78.3%, HTML 13.2%, JavaScript 8.4% | 1 | 2026-11-07 | C++ console bank management system (2nd-semester project). | Complete |
| [Auto_Backup_System](https://github.com/Athaher-Sayem/Auto_Backup_System) | Python | Python 94.1%, Shell 3.5%, HTML 2.4% | 1 | 2026-11-07 | Python + Bash backup/restore tool. | Design-showcase README |
| [Athaher-Sayem](https://github.com/Athaher-Sayem/Athaher-Sayem) | HTML | HTML 72%, JavaScript 28% | 0 | 2026-11-07 | Profile README repository; old README preserved as README.old.md on readme-redesign. | Old profile README |
| [architecture-overview](https://github.com/Athaher-Sayem/architecture-overview) | HTML | HTML 65.2%, JavaScript 34.8% | 0 | 2026-11-07 | Design-only architecture showcase; no running service. | Design-showcase README |
| [AI_Health_Checkup](https://github.com/Athaher-Sayem/AI_Health_Checkup) | Python | Python 75.2%, JavaScript 12.3%, CSS 8.7%, HTML 3.9% | 0 | 2026-11-07 | FastAPI + React medical-report explainer: PyMuPDF/Tesseract OCR, deterministic validation, optional Gemini explanation, privacy tests. | Complete |
| [demo-production](https://github.com/Athaher-Sayem/demo-production) | Python | Python 51.8%, CSS 26.1%, HTML 12.5%, JavaScript 8%, Dockerfile 1% | 0 | 2026-11-04 | Minimal Django production-deployment demo (Gunicorn, WhiteNoise, Docker). | No README |
| [Portfolio-Sayem](https://github.com/Athaher-Sayem/Portfolio-Sayem) | TypeScript | TypeScript 83.2%, Python 8.1%, CSS 6.6%, JavaScript 2.1% | 0 | 2026-10-30 | Next.js + TypeScript + Tailwind + Framer Motion portfolio; live on GitHub Pages. | Complete |
| [Showcase-Design-Gallery](https://github.com/Athaher-Sayem/Showcase-Design-Gallery) | HTML | HTML 71.3%, JavaScript 28.7% | 0 | 2026-10-29 | Gallery of static design showcases; not a product. | Gallery README |
| [Rag-Document](https://github.com/Athaher-Sayem/Rag-Document) | Python | Python 45.6%, CSS 20%, HTML 17.5%, JavaScript 16.9% | 0 | 2026-10-29 | FastAPI + LangChain + ChromaDB citation-grade RAG for PDFs. | Complete |
| [E-COM_Store](https://github.com/Athaher-Sayem/E-COM_Store) | TypeScript | TypeScript 40.2%, Python 30%, HTML 16.3%, CSS 11.3%, JavaScript 1.9% | 1 | 2026-10-26 | FastAPI + React + TypeScript commerce platform with secure admin, PostgreSQL, SQLAlchemy, Alembic, Docker. | Complete |

---

<details>
<summary><strong>Language byte stats for public repositories</strong> (click to expand)</summary>

These are GitHub’s language-byte shares. Vendored admin assets, generated static files and showcase pages can dominate the percentages (for example, Phimart is a Django project but reports JavaScript first because of checked-in static assets).

| Repository | Language bytes |
|---|---|
| Student_Management | Python 51.7%, HTML 48.3% |
| Some-Random | HTML 100% |
| Sell_Pattern-AI | Jupyter Notebook 99.4%, HTML 0.6% |
| Portfolio | CSS 39.6%, HTML 31.1%, JavaScript 16.9%, Python 12.4% |
| Port | HTML 87.2%, JavaScript 12.8% |
| Phitron | C++ 95%, HTML 4.3%, Java 0.6%, C 0.1% |
| Phimart | JavaScript 58.6%, CSS 28.2%, Python 10.9%, HTML 2.2% |
| ML-Train | Jupyter Notebook 99.9%, HTML 0.1% |
| Library-Management | Java 92%, HTML 8% |
| Event-Management | HTML 68.6%, Python 31.1%, JavaScript 0.2%, CSS 0% |
| Elden_RING | HTML 49.7%, Python 33.1%, CSS 16%, JavaScript 1.2% |
| Dynamic-Programming | HTML 58%, JavaScript 42% |
| Drinks | JavaScript 52.9%, HTML 33%, CSS 14.1% |
| CNN_CIFAR_10 | Jupyter Notebook 66.5%, HTML 24.5%, JavaScript 9% |
| Bank-Managemnt-Project | C++ 78.3%, HTML 13.2%, JavaScript 8.4% |
| Auto_Backup_System | Python 94.1%, Shell 3.5%, HTML 2.4% |
| Athaher-Sayem | HTML 72%, JavaScript 28% |
| architecture-overview | HTML 65.2%, JavaScript 34.8% |
| AI_Health_Checkup | Python 75.2%, JavaScript 12.3%, CSS 8.7%, HTML 3.9% |
| demo-production | Python 51.8%, CSS 26.1%, HTML 12.5%, JavaScript 8%, Dockerfile 1% |
| Portfolio-Sayem | TypeScript 83.2%, Python 8.1%, CSS 6.6%, JavaScript 2.1% |
| Showcase-Design-Gallery | HTML 71.3%, JavaScript 28.7% |
| Rag-Document | Python 45.6%, CSS 20%, HTML 17.5%, JavaScript 16.9% |
| E-COM_Store | TypeScript 40.2%, Python 30%, HTML 16.3%, CSS 11.3%, JavaScript 1.9% |

</details>

---

## 3. Top 6 public projects shortlist

| # | Project | Why it makes the cut | Stack | Link | Live |
|---|---|---|---|---|---|
| 1 | **E-COM Store** | Most complete full-stack build: storefront, admin workspace, guest/account orders, stock adjustments, idempotency, CSRF, tests, Docker. | FastAPI · React · TypeScript · PostgreSQL · SQLAlchemy · Alembic · Docker | [Repo](https://github.com/Athaher-Sayem/E-COM_Store) | No |
| 2 | **Rag-Document (Folio)** | Clear, modern RAG product: PDF ingestion, ChromaDB retrieval, citation-grade answers with page numbers and verbatim quotes. | FastAPI · LangChain · ChromaDB · OpenAI/Anthropic · SSE | [Repo](https://github.com/Athaher-Sayem/Rag-Document) | No |
| 3 | **AI Health Checkup** | Healthcare AI with a strong safety story: deterministic extraction/validation, OCR, optional Gemini explanation, privacy tests, no diagnosis claims. | FastAPI · React · Tesseract · PyMuPDF · Gemini · Pytest | [Repo](https://github.com/Athaher-Sayem/AI_Health_Checkup) | No |
| 4 | **Sell Pattern AI** | End-to-end data project with a real live homepage: cleaning, feature engineering, PCA, K-Means vs Ward clustering, silhouette/elbow analysis. | Python · pandas · scikit-learn · Matplotlib · Seaborn · Jupyter | [Repo](https://github.com/Athaher-Sayem/Sell_Pattern-AI) | [Live](https://athaher-sayem.github.io/Sell_Pattern-AI/) |
| 5 | **Event Management** | The strongest public Django full-stack app: roles, event CRUD, RSVP, participant dashboards, PostgreSQL, Tailwind. (Project README is missing; description comes from code.) | Django · PostgreSQL · Tailwind · Pillow · Faker | [Repo](https://github.com/Athaher-Sayem/Event-Management) | No |
| 6 | **Portfolio Sayem** | Best frontend craft: Next.js App Router, strict TypeScript, Tailwind v4, Framer Motion, accessible motion, live GitHub Pages deployment. | Next.js · TypeScript · Tailwind · Framer Motion · GitHub Pages | [Repo](https://github.com/Athaher-Sayem/Portfolio-Sayem) | [Live](https://athaher-sayem.github.io/Portfolio-Sayem/) |

**Also strong, but not in the 2×3 grid:** `CNN_CIFAR_10` (clean PyTorch CNN), `Elden_RING` (Flask + SQLAlchemy DBMS app), `Phimart` (Django DRF API), `Phitron` (C++/DSA archive), `Library-Management` (Java), `Bank-Managemnt-Project` (C++).

---

## 4. Your hints: what exists and what does not

| Hint | Finding | Decision |
|---|---|---|
| **BHOLA** (DIU Bhola Zila Students Forum, Django) | Exists as a **private** Django project with PostgreSQL, S3, Argon2, Pillow. | Not named or linked in the public profile; can be mentioned only as private work if you want. |
| **SkinFL** (federated skin-lesion learning, Kaggle) | Exists as **private** research code: FL experiments on HAM10000/ISIC-style data, ResNet/EfficientNet/VGG backbones, DP analysis, Grad-CAM. There is no public `SkinFL` repo. | Mention the research direction in the README; do **not** link a repo. |
| **AI News Portal** (bilingual Bangla/English) | Exists as **private** Django news projects. | Not linked. |
| **DB Performance Studio** (Django/PostgreSQL/Redis) | **No matching repository found** under this account. | Do not mention it. |
| **Elden Ring Flask app** | Public: `Elden_RING`, complete README, Flask + SQLAlchemy + SQLite. | Keep as a “more projects” item. |
| **Cisco Packet Tracer network project** | Only referenced in the `Portfolio` project copy; no `.pkt`/`.pka` files or dedicated public repo found. | Treat as Familiar coursework, not a featured project. |

---

## 5. Decisions applied in the profile

- The public showcase uses the six projects above.
- The hero uses the full name **Md. Athaher Sayem Fahim**.
- **MySQL** is left out: it appears only in the old README and the portfolio copy, with no code evidence.
- **Cisco Packet Tracer** is listed as familiar networking coursework, without a project link.
- **SkinFL** is mentioned as private research, without naming or linking a private repository.
- **Phimart** is not in the featured grid. Its root README describes Node/Express while the code is Django/DRF, and its settings contain a development secret. It remains in the evidence table for completeness.
- The old README is preserved as `README.old.md`; the new `README.md` is built from this evidence, not from the old claims.

---

## 6. Scan limitations

- Private repositories were inspected with owner access only. Their names, links, code and secrets are not reproduced here.
- GitHub language-byte percentages include generated and vendored assets. The profile’s custom language card therefore uses source-byte counts with markup, styling, notebooks and vendored paths excluded.
- Last-push dates are not a reliable recency signal because many repositories were batch-updated on 2026-11-07 with showcase pages.
- No public repository has topics set, and most public descriptions are empty. This does not affect the README, but adding topics and descriptions would improve repository discoverability.
- The LeetCode stats card was tested against the public API and returned “User Not Found” for `athaher-sayem`. The profile therefore keeps clean LeetCode and HackerRank links without a stats card.
