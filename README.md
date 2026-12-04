<div align="center">

# 🧠 Lixify Assistent x64

**Умный ассистент для Windows / Linux x64 с плагинами, голосом и API.**

[![Build](https://github.com/USER/Lixify-Assistent-x64/actions/workflows/build.yml/badge.svg)](../../actions)
[![Tests](https://github.com/USER/Lixify-Assistent-x64/actions/workflows/tests.yml/badge.svg)](../../actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)

</div>

---

## ✨ Возможности
- 🎙️ Голосовое управление (STT / TTS)
- 🖥️ Автоматизация системы (x64 backend)
- 🔌 Плагинная архитектура
- 🌐 REST API и WebSocket
- 🧩 Работа в трее
- ⚡ Сборка standalone `.exe` (PyInstaller / Nuitka)

## 🚀 Быстрый старт
```bash
git clone https://github.com/USER/Lixify-Assistent-x64.git
cd Lixify-Assistent-x64
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
python -m lixify
