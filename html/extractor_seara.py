
# -*- coding: utf-8 -*-
"""
Script para extrair e debugar HTML de páginas de produto da Seara
Autor: Scraper Seara
Data: 2024
"""

import requests
from bs4 import BeautifulSoup
import json
import time
from urllib.parse import urlparse
import logging
from datetime import datetime
import os
import re

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('html/debug_seara.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

class SearaHTMLExtractor:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'pt-BR,pt;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
        
    def extrair_html(self, url):
        """
        Extrai o HTML da página especificada
        """
        try:
            logging.info(f"Iniciando extração da URL: {url}")
            
            # Faz a requisição HTTP
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            # Verifica se a resposta foi bem-sucedida
            if response.status_code == 200:
                logging.info(f"Requisição bem-sucedida. Status: {response.status_code}")
                
                # Verifica o encoding
                if response.encoding == 'ISO-8859-1':
                    response.encoding = 'utf-8'
                elif response.encoding == 'windows-1252':
                    response.encoding = 'utf-8'
                
                html_content = response.text
                
                # Salva o HTML bruto
                self.salvar_html_bruto(html_content, url)
                
                # Parse com BeautifulSoup
                soup = BeautifulSoup(html_content, 'html.parser')
                
                # Debug do HTML
                self.debug_html(soup, url)
                
                return html_content
            else:
                logging.error(f"Erro na requisição. Status: {response.status_code}")
                return None
                
        except requests.exceptions.RequestException as e:
            logging.error(f"Erro na requisição HTTP: {e}")
            return None
        except Exception as e:
            logging.error(f"Erro inesperado: {e}")
            return None
    
    def salvar_html_bruto(self, html_content, url):
        """
        Salva o HTML bruto em um arquivo
        """
        try:
            # Cria nome do arquivo baseado na URL
            parsed_url = urlparse(url)
            filename = parsed_url.path.replace('/', '_').replace('-', '_')
            if filename.startswith('_'):
                filename = filename[1:]
            if filename.endswith('_'):
                filename = filename[:-1]
            
            if not filename:
                filename = 'pagina_produto'
            
            filename = f"html/html_bruto_{filename}.html"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            logging.info(f"HTML bruto salvo em: {filename}")
            
        except Exception as e:
            logging.error(f"Erro ao salvar HTML bruto: {e}")
    
    def debug_html(self, soup, url):
        """
        Debug do HTML extraído
        """
        logging.info("=== INICIANDO DEBUG DO HTML ===")
        
        # Informações básicas
        logging.info(f"Título da página: {soup.title.string if soup.title else 'N/A'}")
        logging.info(f"URL: {url}")
        
        # Verifica charset
        meta_charset = soup.find('meta', charset=True)
        if meta_charset:
            logging.info(f"Charset encontrado: {meta_charset['charset']}")
        
        # Verifica meta charset alternativo
        meta_charset_alt = soup.find('meta', {'http-equiv': 'Content-Type'})
        if meta_charset_alt:
            logging.info(f"Meta charset alternativo: {meta_charset_alt.get('content', 'N/A')}")
        
        # Conta elementos importantes
        logging.info(f"Total de tags <div>: {len(soup.find_all('div'))}")
        logging.info(f"Total de tags <span>: {len(soup.find_all('span'))}")
        logging.info(f"Total de tags <p>: {len(soup.find_all('p'))}")
        logging.info(f"Total de tags <img>: {len(soup.find_all('img'))}")
        logging.info(f"Total de tags <a>: {len(soup.find_all('a'))}")
        
        # Procura por informações de produto
        self.extrair_info_produto(soup)
        
        # Procura por scripts e dados JSON
        self.extrair_scripts_json(soup)
        
        # Análise específica da tabela nutricional
        self.analisar_tabela_nutricional(soup)
        
        logging.info("=== FIM DO DEBUG DO HTML ===")
    
    def extrair_info_produto(self, soup):
        """
        Extrai informações específicas do produto
        """
        logging.info("--- EXTRATANDO INFORMAÇÕES DO PRODUTO ---")
        
        # Procura por nome do produto
        nome_produto = soup.find('h1')
        if nome_produto:
            logging.info(f"Nome do produto: {nome_produto.get_text(strip=True)}")
        
        # Procura por preço
        precos = soup.find_all(text=lambda text: text and 'R$' in text)
        if precos:
            logging.info(f"Preços encontrados: {len(precos)}")
            for i, preco in enumerate(precos[:5]):  # Mostra apenas os primeiros 5
                logging.info(f"  Preço {i+1}: {preco.strip()}")
        
        # Procura por descrição
        descricoes = soup.find_all('p')
        if descricoes:
            logging.info(f"Parágrafos encontrados: {len(descricoes)}")
            for i, desc in enumerate(descricoes[:3]):  # Mostra apenas os primeiros 3
                texto = desc.get_text(strip=True)
                if texto and len(texto) > 10:
                    logging.info(f"  Descrição {i+1}: {texto[:100]}...")
        
        # Procura por imagens
        imagens = soup.find_all('img')
        if imagens:
            logging.info(f"Imagens encontradas: {len(imagens)}")
            for i, img in enumerate(imagens[:5]):  # Mostra apenas as primeiras 5
                src = img.get('src', 'N/A')
                alt = img.get('alt', 'N/A')
                logging.info(f"  Imagem {i+1}: src={src}, alt={alt}")
    
    def extrair_scripts_json(self, soup):
        """
        Extrai scripts e dados JSON da página
        """
        logging.info("--- EXTRATANDO SCRIPTS E JSON ---")
        
        # Procura por scripts
        scripts = soup.find_all('script')
        logging.info(f"Scripts encontrados: {len(scripts)}")
        
        for i, script in enumerate(scripts):
            script_type = script.get('type', 'N/A')
            script_src = script.get('src', 'N/A')
            
            if script.string:
                # Procura por JSON no conteúdo do script
                if 'application/ld+json' in script_type or 'json' in script.string.lower():
                    try:
                        # Tenta encontrar JSON válido
                        import re
                        json_pattern = r'\{.*\}'
                        json_matches = re.findall(json_pattern, script.string, re.DOTALL)
                        
                        for j, json_str in enumerate(json_matches[:3]):  # Limita a 3 matches
                            try:
                                json_data = json.loads(json_str)
                                logging.info(f"  JSON válido encontrado no script {i+1}: {type(json_data)}")
                                if isinstance(json_data, dict):
                                    logging.info(f"    Chaves: {list(json_data.keys())}")
                            except json.JSONDecodeError:
                                pass
                    except Exception as e:
                        logging.debug(f"Erro ao processar JSON no script {i+1}: {e}")
            
            logging.info(f"  Script {i+1}: type={script_type}, src={script_src}")
    
    def salvar_debug_info(self, soup, url):
        """
        Salva informações de debug em arquivo JSON
        """
        try:
            debug_info = {
                'url': url,
                'timestamp': datetime.now().isoformat(),
                'titulo': soup.title.string if soup.title else None,
                'charset': None,
                'estatisticas': {
                    'divs': len(soup.find_all('div')),
                    'spans': len(soup.find_all('span')),
                    'paragrafos': len(soup.find_all('p')),
                    'imagens': len(soup.find_all('img')),
                    'links': len(soup.find_all('a')),
                    'scripts': len(soup.find_all('script'))
                }
            }
            
            # Verifica charset
            meta_charset = soup.find('meta', charset=True)
            if meta_charset:
                debug_info['charset'] = meta_charset['charset']
            
            # Salva em arquivo JSON
            with open('html/debug_info.json', 'w', encoding='utf-8') as f:
                json.dump(debug_info, f, indent=2, ensure_ascii=False)
            
            logging.info("Informações de debug salvas em: html/debug_info.json")
            
        except Exception as e:
            logging.error(f"Erro ao salvar informações de debug: {e}")
    
    def analisar_tabela_nutricional(self, soup):
        """
        Análise específica da tabela nutricional
        """
        logging.info("=== ANÁLISE ESPECÍFICA DA TABELA NUTRICIONAL ===")
        
        # Procura por diferentes estruturas de tabela nutricional
        estruturas_possiveis = [
            ('div#informacoes-nutricionais-1', 'ID específico'),
            ('div.facts.nutrition-table', 'Classe facts nutrition-table'),
            ('div.nutrition-table', 'Classe nutrition-table'),
            ('div[class*="nutrition"]', 'Classe contendo nutrition'),
            ('div[class*="table"]', 'Classe contendo table')
        ]
        
        for seletor, descricao in estruturas_possiveis:
            elementos = soup.select(seletor)
            if elementos:
                logging.info(f"✅ Encontrada estrutura: {descricao}")
                logging.info(f"   Seletor: {seletor}")
                logging.info(f"   Quantidade: {len(elementos)}")
                
                # Analisa o primeiro elemento encontrado
                elemento = elementos[0]
                
                # Procura por linhas da tabela
                linhas = elemento.find_all('div', class_='table-container')
                if linhas:
                    logging.info(f"   Linhas da tabela encontradas: {len(linhas)}")
                    
                    # Analisa algumas linhas
                    for i, linha in enumerate(linhas[:5]):
                        label = linha.find('div', class_='label')
                        valor = linha.find('div', class_='daily-value')
                        
                        if label and valor:
                            nome = label.get_text(strip=True)
                            valor_texto = valor.get_text(strip=True)
                            logging.info(f"     {i+1}. {nome}: {valor_texto}")
                        else:
                            logging.info(f"     {i+1}. Estrutura incompleta")
                else:
                    logging.info(f"   Nenhuma linha de tabela encontrada")
                
                # Procura por outras estruturas possíveis
                outras_linhas = elemento.find_all(['div', 'tr'], class_=lambda x: x and 'table' in x.lower())
                if outras_linhas:
                    logging.info(f"   Outras estruturas de tabela: {len(outras_linhas)}")
                
                break
            else:
                logging.info(f"❌ Estrutura não encontrada: {descricao}")
        
        # Procura por texto relacionado à tabela nutricional
        textos_nutricionais = soup.find_all(text=re.compile(r'tabela nutricional|valor energético|calorias|proteínas|carboidratos', re.IGNORECASE))
        if textos_nutricionais:
            logging.info(f"✅ Textos nutricionais encontrados: {len(textos_nutricionais)}")
            for i, texto in enumerate(textos_nutricionais[:3]):
                logging.info(f"   {i+1}. {texto.strip()[:100]}...")
        
        # Procura por valores numéricos que podem ser nutricionais
        valores_nutricionais = soup.find_all(text=re.compile(r'\d+\.?\d*\s*(kcal|g|mg)', re.IGNORECASE))
        if valores_nutricionais:
            logging.info(f"✅ Valores nutricionais encontrados: {len(valores_nutricionais)}")
            for i, valor in enumerate(valores_nutricionais[:5]):
                logging.info(f"   {i+1}. {valor.strip()}")
        
        logging.info("=== FIM DA ANÁLISE DA TABELA NUTRICIONAL ===")

def main():
    """
    Função principal
    """
    # Lista de URLs para debug
    urls = [
        'https://www.seara.com.br/produto/frango-de-padaria-alho-na-manteiga/',
        'https://www.seara.com.br/produto/texas-burger-misto-cheddar-112g/',
        'https://www.seara.com.br/produto/bacon-suino-seara/',
        'https://www.seara.com.br/produto/file-de-tilapia-empanada-iqf-seara-400g/'
    ]
    
    logging.info("Iniciando extração de HTML da Seara")
    logging.info(f"Total de URLs para processar: {len(urls)}")
    
    extractor = SearaHTMLExtractor()
    
    for i, url in enumerate(urls, 1):
        logging.info(f"\n{'='*60}")
        logging.info(f"PROCESSANDO URL {i}/{len(urls)}: {url}")
        logging.info(f"{'='*60}")
        
        # Extrai o HTML
        html_content = extractor.extrair_html(url)
        
        if html_content:
            logging.info("Extração concluída com sucesso!")
            
            # Parse para debug adicional
            soup = BeautifulSoup(html_content, 'html.parser')
            extractor.salvar_debug_info(soup, url)
            
            print(f"\n✅ URL {i}/{len(urls)} processada: {url}")
            print(f"📊 Tamanho do HTML: {len(html_content)} caracteres")
            
        else:
            logging.error(f"Falha na extração do HTML: {url}")
            print(f"❌ ERRO: Não foi possível extrair o HTML da página: {url}")
        
        # Delay entre requisições
        if i < len(urls):
            time.sleep(2)
    
    print("\n" + "="*50)
    print("DEBUG COMPLETO!")
    print("="*50)
    print("Arquivos gerados:")
    print("- html/debug_seara.log (log detalhado)")
    print("- html/debug_info.json (informações de debug)")
    print("- html/html_bruto_*.html (HTML bruto)")
    print("="*50)

if __name__ == "__main__":
    main() 