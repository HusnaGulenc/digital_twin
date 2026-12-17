---
title: twin
app_file: app.py
sdk: gradio
sdk_version: 6.14.0
---
# Digital Twin – AI-Powered Personal Chatbot

An AI-powered Digital Twin chatbot designed to represent my professional profile, software development experience, technical skills, and career background.

The application uses Google's Gemini model through the OpenAI-compatible API interface to create an interactive conversational experience. Users can ask questions about my professional journey, projects, skills, and experience through a personalized AI assistant.

## ✨ Features

- **Personalized AI Assistant:** Answers questions based on my professional background and profile information.
- **LLM Integration:** Integrates Google's Gemini model using the OpenAI Python SDK.
- **Digital Twin Concept:** Represents my professional identity through an interactive conversational interface.
- **Python-Based Implementation:** Developed using Python.
- **Tool Integration (Pushover):** Designed to support additional tool integrations. This functionality is currently disabled in the demo version due to subscription requirements.

## 🛠️ Technologies Used

- Python
- Google Gemini
- OpenAI Python SDK
- Gradio
- Pushover
- uv

## 📌 Project Status

The project is currently available as a GitHub repository.

Some planned features are not included in the current demo:

- **Pushover Tools:** Tool integration is currently disabled in the demo due to subscription requirements.
- **Hugging Face Spaces:** Deployment using Gradio on Hugging Face Spaces was planned but has not been completed due to current plan limitations.

The core application and LLM integration are available in the repository.

## 🚀 Getting Started

### Prerequisites

- Python
- [uv](https://docs.astral.sh/uv/)
- A Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/HusnaGulenc/digital_twin.git
cd digital_twin
```

### 2. Create a Virtual Environment

```bash
uv venv
```

Activate the environment:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory and add your own API credentials.

Use the environment variable names expected by the application.

You can obtain a Gemini API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never share or commit your `.env` file or API keys to GitHub.

### 5. Run the Application

```bash
python app.py
```

## 🎯 Project Goals

This project was developed to explore and practice:

- Building applications powered by Large Language Models.
- Integrating LLM APIs into Python applications.
- Creating personalized AI assistants.
- Exploring AI tool integrations.
- Applying AI technologies to real-world portfolio use cases.

## 👩‍💻 Author

Developed as a personal AI project to explore LLM-powered applications and the practical implementation of Digital Twin concepts.

**GitHub:** [HusnaGulenc](https://github.com/HusnaGulenc)

---

# Türkçe

## Dijital İkiz – Yapay Zekâ Destekli Kişisel Chatbot

Bu proje, profesyonel profilimi, yazılım geliştirme deneyimimi, teknik yetkinliklerimi ve kariyer geçmişimi temsil etmek amacıyla geliştirilmiş yapay zekâ destekli bir Dijital İkiz uygulamasıdır.

Google Gemini modeli, OpenAI Python SDK aracılığıyla OpenAI uyumlu API arayüzü üzerinden entegre edilmiştir. Böylece kullanıcıların doğal dilde sorular sorabileceği kişiselleştirilmiş bir yapay zekâ asistanı oluşturulmuştur.

Kullanıcılar geleneksel bir CV veya portföy incelemek yerine chatbot ile etkileşime girerek profesyonel geçmişim, projelerim ve teknik becerilerim hakkında bilgi edinebilir.

## ✨ Özellikler

- **Kişiselleştirilmiş AI Asistanı:** Profesyonel geçmişim ve profil bilgilerim doğrultusunda soruları yanıtlar.
- **LLM Entegrasyonu:** OpenAI Python SDK kullanılarak Google Gemini modeliyle bağlantı sağlanır.
- **Dijital İkiz Konsepti:** Profesyonel kimliğimin etkileşimli bir yapay zekâ asistanı aracılığıyla temsil edilmesini sağlar.
- **Python Tabanlı Geliştirme:** Uygulama Python ile geliştirilmiştir.
- **Araç Entegrasyonu (Pushover):** Ek araç entegrasyonlarını destekleyecek şekilde tasarlanmıştır. Abonelik gereksinimleri nedeniyle demo sürümünde devre dışıdır.

## 🛠️ Kullanılan Teknolojiler

- Python
- Google Gemini
- OpenAI Python SDK
- Gradio
- Pushover
- uv

## 📌 Proje Durumu

Proje şu anda GitHub repository'si üzerinden paylaşılmaktadır.

Planlanan ancak mevcut demo sürümünde henüz aktif olmayan özellikler:

- **Pushover Tools:** Abonelik gereksinimleri nedeniyle araç entegrasyonu demo sürümünde devre dışı bırakılmıştır.
- **Hugging Face Spaces:** Gradio kullanılarak Hugging Face Spaces üzerinde yayınlanması planlanmıştır ancak mevcut plan kısıtlamaları nedeniyle dağıtım henüz gerçekleştirilmemiştir.

Uygulamanın temel işlevleri ve LLM entegrasyonu repository içerisinde bulunmaktadır.

## 🚀 Kurulum ve Çalıştırma

Projeyi yerel ortamınızda denemek için aşağıdaki adımları takip edebilirsiniz.

### Gereksinimler

- Python
- uv
- Google Gemini API anahtarı

### 1. Repository'yi Klonlayın

```bash
git clone https://github.com/HusnaGulenc/digital_twin.git
cd digital_twin
```

### 2. Sanal Ortam Oluşturun

```bash
uv venv
```

Sanal ortamı etkinleştirin:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Bağımlılıkları Yükleyin

```bash
uv pip install -r requirements.txt
```

### 4. API Anahtarını Yapılandırın

Proje ana dizininde `.env` adında bir dosya oluşturun ve kendi API anahtarınızı ekleyin.

Ortam değişkenlerinin isimleri uygulama kodunda kullanılan isimlerle aynı olmalıdır.

Google Gemini API anahtarınızı [Google AI Studio](https://aistudio.google.com/) üzerinden alabilirsiniz.

**Güvenlik Notu:** API anahtarınızı içeren `.env` dosyasını GitHub'a yüklemeyin veya başkalarıyla paylaşmayın.

### 5. Uygulamayı Çalıştırın

```bash
python app.py
```

---

**Projeyi denemek isterseniz:** Repository'yi bilgisayarınıza indirerek kendi `.env` dosyanızı oluşturmanız ve kullandığınız yapay zekâ sağlayıcısına ait API anahtarınızı ilgili ortam değişkenine eklemeniz yeterlidir.