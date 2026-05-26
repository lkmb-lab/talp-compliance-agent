# TALP Compliance Agent

> 🔍 Agente de análise de conformidade regulatória para investimentos

Parte do pipeline multiagente TALP (Transparent Asset Lens Platform):
1. **talp-invest-agent** - Coleta e processa dados de investimentos
2. **talp-compliance-agent** - Analisa conformidade regulatória *(você está aqui)*
3. **talp-bdd-agent** - Análise de Business Due Diligence

## 🎯 Objetivo

O Compliance Agent é responsável por:
- Validar conformidade regulatória de investimentos
- Analisar contra regras de conformidade definidas
- Identificar gaps e dependências
- Gerar relatórios de auditoria

## 📋 Pré-requisitos

- Python 3.10+
- pip (gerenciador de pacotes)
- Git

## 🚀 Quick Start

### 1. Clonar e entrar no diretório

```bash
cd talp-compliance-agent
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instalar dependências

```bash
pip install -e ".[dev]"
```

### 4. Configurar variáveis de ambiente

```bash
cp .env.example .env
# Editar .env conforme necessário
```

### 5. Rodar o servidor

```bash
python -m uvicorn app.main:app --reload
```

A API estará disponível em: **http://localhost:8000**

### 6. Testar health check

```bash
curl http://localhost:8000/health
```

Ou acesse a documentação interativa:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🧪 Testes

Executar todos os testes:

```bash
pytest
```

Com cobertura:

```bash
pytest --cov=app
```

## 📁 Estrutura do Projeto

```
talp-compliance-agent/
├── app/                      # Código principal da aplicação
│   ├── api/                  # Rotas FastAPI
│   │   └── routes/
│   │       ├── health.py     # Health check
│   │       ├── compliance.py # Endpoints de compliance
│   │       └── catalog.py    # Endpoints do catálogo
│   ├── nodes/                # Nós do LangGraph (futuro)
│   ├── services/             # Lógica de negócio
│   ├── schemas/              # Modelos Pydantic
│   ├── db/                   # Configuração do banco
│   ├── config/               # Configurações
│   └── main.py               # Entrada da aplicação
├── data/                     # Dados e catálogos
│   ├── catalog_rules_v1.csv
│   └── samples/
├── tests/                    # Testes
├── features/                 # Testes BDD
├── prompts/                  # Prompts para LLMs
├── storage/                  # Dados persistidos
├── streamlit_app.py          # Interface Streamlit
├── docker-compose.yml        # Orquestração
├── pyproject.toml            # Configuração do projeto
├── README.md                 # Este arquivo
└── .gitignore

```

## 🛠 Desenvolvimento

### Instalação em modo desenvolvimento

```bash
pip install -e ".[dev]"
```

### Formatação de código

```bash
black .
isort .
```

### Linting

```bash
flake8 .
mypy app/
```

## 📦 Dependências Principais

- **FastAPI** - Framework web moderno
- **Uvicorn** - Servidor ASGI
- **Pydantic** - Validação de dados
- **SQLAlchemy** - ORM para banco de dados
- **LangGraph** - Framework para agentes com LLM
- **Pytest** - Framework de testes
- **Streamlit** - Interface web simples

## 🔄 Pipeline Multiagente

```
Dados de Investimento
        ↓
[talp-invest-agent]
        ↓
Resultado Estruturado
        ↓
[talp-compliance-agent] ← Você está aqui
        ↓
Análise de Conformidade
        ↓
[talp-bdd-agent]
        ↓
Relatório Final
```

## 📝 Próximos Passos

- [ ] Implementar schemas de requisição/resposta
- [ ] Conectar ao banco de dados
- [ ] Implementar carregamento do catálogo de regras
- [ ] Criar nós do LangGraph
- [ ] Implementar lógica de análise de compliance
- [ ] Integrar com talp-invest-agent
- [ ] Criar interface Streamlit
- [ ] Adicionar Docker support

## 📚 Documentação

Consulte `/docs` na API para documentação interativa completa.

## 📄 Licença

MIT

## 👥 Contribuidores

TALP Team
