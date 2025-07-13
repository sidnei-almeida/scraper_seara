# Extrator HTML - Seara

Este script Python foi criado para extrair e debugar o código HTML de páginas de produto da Seara.

## Funcionalidades

- ✅ Extração completa do HTML da página
- ✅ Debug detalhado do conteúdo
- ✅ Detecção automática de charset UTF-8
- ✅ Extração de informações de produto
- ✅ Identificação de scripts e dados JSON
- ✅ Logging completo das operações
- ✅ Salvamento do HTML bruto
- ✅ Geração de relatórios de debug

## Arquivos Gerados

Após a execução, os seguintes arquivos serão criados na pasta `html/`:

- `html/debug_seara.log` - Log detalhado de todas as operações
- `html/debug_info.json` - Informações estruturadas sobre a página
- `html/html_bruto_*.html` - HTML bruto da página extraída

## Como Usar

```bash
# Instalar dependências (do diretório root)
pip install -r ../requirements.txt

# Executar o script
python3 extractor_seara.py
```

## URL Alvo

O script está configurado para extrair a página:
```
https://www.seara.com.br/produto/frango-de-padaria-alho-na-manteiga/
```

## Dependências

As dependências estão definidas no arquivo `requirements.txt` do diretório root:

- `requests` - Para requisições HTTP
- `beautifulsoup4` - Para parsing HTML
- `lxml` - Parser XML/HTML
- `pandas` - Manipulação de dados
- `selenium` - Automação web (opcional)
- `aiohttp` - Requisições assíncronas
- E outras bibliotecas para Python 3.13

## Estrutura do Código

### Classe `SearaHTMLExtractor`

- `extrair_html(url)` - Extrai o HTML da URL
- `debug_html(soup, url)` - Debug do HTML parseado
- `extrair_info_produto(soup)` - Extrai dados do produto
- `extrair_scripts_json(soup)` - Identifica scripts e JSON
- `salvar_html_bruto(html_content, url)` - Salva HTML bruto
- `salvar_debug_info(soup, url)` - Salva informações de debug

## Debug Incluído

O script realiza debug completo incluindo:

- ✅ Título da página
- ✅ Charset (UTF-8)
- ✅ Contagem de elementos HTML
- ✅ Informações do produto (nome, preço, descrição)
- ✅ Imagens e links
- ✅ Scripts e dados JSON
- ✅ Estatísticas da página

## Logs

Todos os logs são salvos em `debug_seara.log` com:
- Timestamp de cada operação
- Nível de log (INFO, ERROR, DEBUG)
- Mensagens detalhadas sobre o processo

## Tratamento de Erros

- ✅ Timeout de 30 segundos para requisições
- ✅ Headers de navegador realista
- ✅ Tratamento de encoding UTF-8
- ✅ Captura de exceções HTTP
- ✅ Logging de erros detalhado 