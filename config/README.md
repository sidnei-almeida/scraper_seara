# Scraper Seara - Coleta de Dados Nutricionais

Este projeto contém scripts para coletar dados nutricionais de produtos da Seara.

## Scripts Disponíveis

### 1. `url_collector.py` - Coletor de URLs
Coleta todas as URLs dos produtos da página de produtos da Seara.

**Funcionalidades:**
- Navega por todas as páginas de produtos
- Extrai URLs e nomes dos produtos
- Salva em arquivo JSON
- Detecta automaticamente o fim das páginas

**Como usar:**
```bash
python config/url_collector.py
```

**Saída:**
- Arquivo: `dados/urls_produtos_seara.json`
- Log: `config/url_collector.log`

### 2. `scraper.py` - Extrator de Dados Nutricionais
Extrai dados nutricionais dos produtos usando as URLs coletadas.

**Funcionalidades:**
- Carrega URLs do arquivo JSON
- Extrai dados nutricionais de cada produto
- Salva em arquivo CSV
- Trata números decimais e variações de nomes
- Extrai porção automaticamente da tabela

**Como usar:**
```bash
python config/scraper.py
```

**Saída:**
- Arquivo: `dados/dados_nutricionais_seara.csv`
- Log: `config/scraper_seara.log`

## Fluxo de Trabalho

1. **Primeiro:** Execute o coletor de URLs
   ```bash
   python config/url_collector.py
   ```

2. **Depois:** Execute o extrator de dados
   ```bash
   python config/scraper.py
   ```

## Estrutura dos Dados

### Arquivo JSON de URLs
```json
{
  "total_produtos": 150,
  "data_coleta": "2024-01-15 14:30:00",
  "urls": [
    {
      "nome": "Texas Burger Misto Cheddar 112g",
      "url": "https://www.seara.com.br/produto/texas-burger-misto-cheddar-112g/"
    }
  ]
}
```

### Arquivo CSV de Dados Nutricionais
| NOME_PRODUTO | URL | CATEGORIA | PORCAO (g) | CALORIAS (kcal) | CARBOIDRATOS (g) | PROTEINAS (g) | GORDURAS_TOTAIS (g) | GORDURAS_SATURADAS (g) | GORDURAS_TRANS (g) | FIBRAS (g) | ACUCARES (g) | SODIO (mg) |
|---------------|-----|-----------|-------------|-----------------|------------------|---------------|---------------------|------------------------|-------------------|------------|--------------|------------|

## Características Técnicas

- **Tratamento de números decimais:** Usa ponto como separador (0.2, 0.8)
- **Extração de porção:** Automática da tabela nutricional
- **Variações de nomes:** Suporta minúsculas/maiúsculas
- **Delay entre requisições:** 2 segundos para ser respeitoso
- **Logs detalhados:** Para debug e monitoramento
- **Tratamento de erros:** Robusto com fallbacks

## Dependências

Certifique-se de ter as dependências instaladas:
```bash
pip install -r requirements.txt
```

## Logs

Os scripts geram logs detalhados:
- `config/url_collector.log` - Log do coletor de URLs
- `config/scraper_seara.log` - Log do extrator de dados

## Arquivos de Saída

- `dados/urls_produtos_seara.json` - URLs coletadas
- `dados/dados_nutricionais_seara.csv` - Dados nutricionais extraídos 