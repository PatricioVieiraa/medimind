# MediMind 

> **Status do Projeto:** ![CI Workflow](https://img.shields.io/badge/CI-GitHub_Actions-success?style=flat-square&logo=github)
> **Versão:** 1.0.0

## 📖 Sobre o Projeto
O **MediMind** é uma aplicação de interface de linha de comando (CLI) desenvolvida para resolver uma dor real e crítica na saúde pública: a **falta de adesão ao tratamento medicamentoso**.

Muitas vezes, idosos ou pessoas com tratamentos complexos acabam esquecendo horários ou confundindo dosagens, o que pode levar a complicações graves. Esta ferramenta permite o cadastro simplificado de medicamentos e a visualização rápida do cronograma.

###  Resolução da Dor Real
* **Problema:** Esquecimento e confusão na administração de remédios em horários variados.
* **Público-alvo:** Idosos, cuidadores familiares e pacientes crônicos.
* **Impacto:** Reduz o erro humano ao centralizar a informação e organizar os horários com base no intervalo prescrito.

---

##  Tecnologias Utilizadas
* **Linguagem:** Python 3.10+
* **Armazenamento:** JSON (Persistência de dados local)
* **Testes Automatizados:** Pytest
* **Análise Estática/Linting:** Ruff
* **CI/CD:** GitHub Actions (Validação automática a cada push)

---

##  Como Executar o Projeto

### 1. Pré-requisitos
Certifique-se de ter o Python instalado em sua máquina.

### 2. Instalação
Clone o repositório e instale as dependências:
```bash
git clone [https://github.com/SEU-USUARIO/medimind.git](https://github.com/SEU-USUARIO/medimind.git)
cd medimind
pip install -r requirements.txt