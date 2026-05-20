# AI Engineer Bootcamp - Édition 2026 🚀

## 📝 Description du Projet
Ce dépôt rassemble l'ensemble des modules, codes sources, architectures et déploiements réalisés dans le cadre du **Bootcamp AI Engineer (Édition 2026)**. L'objectif de ce cursus intensif est de maîtriser le cycle de vie complet d'une application d'Intelligence Artificielle, du prototypage local jusqu'au déploiement Cloud hautement scalable et sécurisé.

À l'inverse des parcours académiques traditionnels, ce framework adopte dès le premier jour les standards industriels les plus exigeants de 2026 : la vélocité extrême avec **UV**, la conteneurisation optimisée avec **Docker**, l'interopérabilité universelle via le standard **MCP (Model Context Protocol)**, et la fiabilité des architectures **Agentiques** gouvernées par des barrières strictes **FinOps** et **LLMOps**.

---

## 🗺️ Feuille de Route & Structure de la Formation

### 🧱 PHASE 1 : Ingénierie Fondamentale & Vitesse d'Exécution
* **⚡ Module 1 : Environnement Pro & API (L'ère UV)**
    * Gestion de projet et résolution ultra-rapide des dépendances en Rust via `uv`.
    * Mise en place d'une architecture API asynchrone performante avec `FastAPI` et `Uvicorn`.
* **👁️ Module 2 : Computer Vision & Extraction de Données**
    * Traitement de données non structurées et flux visuels avec `OpenCV`.
    * Inférence déterministe locale (Edge Computing) à coût zéro avec `YOLO`.
* **🐳 Module 3 : Conteneurisation & MLOps**
    * Création d'images `Docker` de production ultra-légères en exploitant le cache d'UV.
    * Gestion des dépendances graphiques système Linux (`libgl1`).
* **☁️ Module 4 : Déploiement Serverless Cloud-Native**
    * Publication sur un Container Registry et déploiement managé (`Google Cloud Run` / `AWS ECS`).
    * Configuration du passage à l'échelle automatique (Scale-to-Zero).

### 🧠 PHASE 2 : Systèmes Autonomes & Cognitifs
* **📚 Module 5 : RAG & Unstructured Data**
    * Ingestion de documents complexes (PDFs, Confluence) et stockage dans une base vectorielle (`Qdrant` / `ChromaDB`).
    * Implémentation de barrières FinOps : *Semantic Caching* et coalescence de requêtes (*Request Coalescing*) sur Redis pour diviser par 100 les coûts d'inférence.
* **🔌 Module 6 : Connectivité Universelle avec le MCP**
    * Utilisation du standard open-source `Model Context Protocol` (MCP) créé par Anthropic pour interconnecter les modèles aux outils de l'entreprise (Slack, GitHub, SQL) sans API sur-mesure.
* **🤖 Module 7 : L'Ingénierie Agentique**
    * Conception de boucles de raisonnement complexes et asynchrones à l'aide de graphes d'état (`LangGraph` / `AutoGen`).
    * Gestion de l'auto-correction et contrôle des boucles infinies de tokens.
* **🏆 Module 8 : Le Chef-d'Œuvre Final (Système Multi-Agents)**
    * Déploiement d'un agent autonome multimodal industriel.
    * Mise en place d'un pipeline d'évaluation automatisé (*LLM-as-a-judge*), d'un échantillonnage fantôme (*Shadow Sampling*) pour traquer les faux négatifs, et d'un suivi analytique des coûts en temps réel.

---

## 🛠️ Stack Technique Restreinte
* **Gestionnaire d'environnement :** UV (Rust ecosystem) ⚡
* **Framework Serveur :** FastAPI & Uvicorn 🚀
* **IA Visuelle & Inférence :** Ultralytics YOLO, ONNX Runtime, OpenCV 👁️
* **Bases de Données :** Redis (Caching), Qdrant / ChromaDB (Vector Search) 💾
* **Frameworks Agentiques :** Model Context Protocol (MCP), LangGraph 🤖
* **Observabilité & CI/CD :** Docker, GitHub Codespaces, Cloud Serverless, LangSmith 🐳

---

## 🚀 Démarrage Rapide (Environnement Codespaces)

Ce dépôt est nativement configuré pour s'exécuter au sein de **GitHub Codespaces** sur une machine virtuelle Linux Ubuntu isolée.

1.  **Installer le gestionnaire UV :**
    ```bash
    curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh
    source $HOME/.local/bin/env
    ```

2.  **Synchroniser et installer le projet (instantané) :**
    ```bash
    uv sync
    ```

3.  **Lancer le serveur de développement avec rechargement à chaud :**
    ```bash
    uv run uvicorn main:app --host 0.0.0.0 --port 8000 --reload
    ```
    *L'interface Swagger UI sera accessible à l'adresse suivante : `http://127.0.0.1:8000/docs`*

---
*Dépôt de formation personnelle - Cursus AI Engineer 2026.*
