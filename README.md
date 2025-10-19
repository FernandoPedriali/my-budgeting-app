# My Budgeting App

Sistema de controle financeiro pessoal com backend em FastAPI e frontend em Next.js.

## Tecnologias

- Backend: FastAPI + SQLAlchemy + PostgreSQL
- Frontend: Next.js (React + Tailwind CSS)
- Infraestrutura: Docker + Docker Compose

## Pré-requisitos

- Python 3.11+
- Node.js 18+ e npm (para desenvolvimento do frontend)
- Docker e Docker Compose
- Git

## Instalação

```bash
# Clone o repositório
git clone https://github.com/FernandoPedriali/my-budgeting-app.git
cd my-budgeting-app

# Crie o ambiente virtual (backend)
python -m venv .venv

# Ative o ambiente virtual
# Linux/Mac:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Instale as dependências do backend
pip install -e .

# Configure as variáveis de ambiente
cp .env.example .env

# Instale as dependências do frontend
cd frontend && npm install && cd ..

# Inicie os containers (backend + db + frontend)
docker-compose up -d --build
```

Aplicações:
- API: http://localhost:8000
- Frontend: http://localhost:3000

## Estrutura do Projeto

```
my-budgeting-app/
├── backend/          # API FastAPI
├── frontend/         # Next.js app (UI)
├── docker/           # Configurações Docker
└── docs/             # Documentação
```

## Documentação

- API Documentation: docs/api/
- Design System: docs/design-system.md
- Development Guide: docs/development.md

## Testes

```bash
# Executar testes do backend
pytest

# Executar com coverage
pytest --cov=backend/app
```

## Convenções de Código

- Backend: PEP 8, type hints e docstrings (Google Style)
- Frontend: ESLint/Prettier padrão Next.js

## Contribuindo

1. Crie uma branch para sua feature (`git checkout -b feature/minha-feature`)
2. Commit suas mudanças (`git commit -m 'feat: adiciona minha feature'`)
3. Push para a branch (`git push origin feature/minha-feature`)
4. Abra um Pull Request

## Licença

Este projeto está sob a licença MIT.

## Autor

Fernando Pedriali

