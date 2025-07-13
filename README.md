# Scraper Seara

Scraper em Python para coleta de dados nutricionais dos produtos do site da Seara. Extrai informações como nome, categoria, dados nutricionais e composição, estruturando os dados para aplicações em análise, catálogos digitais ou integrações com outras plataformas.

## 📦 Instalação

**Requisitos:**
- Python 3.13 ou superior

```bash
# Clone o repositório
git clone <url-do-repositorio>
cd scraper_seara

# Instale as dependências
pip install -r requirements.txt
```

## 🚀 Como Usar

### Interface Principal (Recomendado)
```bash
python main.py
```

O `main.py` oferece uma interface interativa com menu colorido e barras de progresso verde! 🟢

### Scripts Individuais

#### Coletor de URLs
```bash
python config/url_collector.py
```

#### Extrator de Dados Nutricionais
```bash
python config/scraper.py
```

#### Extrator HTML (Debug)
```bash
cd html
python extractor_seara.py
```

## 📋 Dependências Principais

- **requests** - Requisições HTTP
- **beautifulsoup4** - Parsing HTML
- **pandas** - Manipulação de dados
- **selenium** - Automação web (opcional)
- **aiohttp** - Requisições assíncronas
- **lxml** - Parser XML/HTML

## 📁 Estrutura do Projeto

```
scraper_seara/
├── main.py                    # Interface principal interativa
├── config/                    # Scripts de configuração
│   ├── url_collector.py      # Coletor de URLs
│   ├── scraper.py            # Extrator de dados nutricionais
│   └── README.md             # Documentação dos scripts
├── dados/                     # Dados extraídos
│   ├── urls_produtos_seara.json
│   └── dados_nutricionais_seara.csv
├── html/                      # Scripts de extração HTML (debug)
│   └── extractor_seara.py
├── venv/                      # Ambiente virtual
├── requirements.txt           # Dependências do projeto
└── teste_barra.py            # Teste da barra de progresso verde
```

## 🔧 Funcionalidades

### Interface Principal (`main.py`)
- 🟢 Interface interativa com menu colorido
- 🟢 Barras de progresso verde animadas
- 🟢 Processamento completo automatizado
- 🟢 Estatísticas e relatórios
- 🟢 Teste de conectividade
- 🟢 Gerenciamento de arquivos

### Coleta de Dados
- ✅ Coleta URLs de produtos da Seara
- ✅ Extração de dados nutricionais
- ✅ Processamento em lote com delay
- ✅ Salvamento em JSON e CSV
- ✅ Logging completo das operações
- ✅ Tratamento de erros robusto
- ✅ Detecção automática de charset UTF-8
- ✅ Debug detalhado do conteúdo
