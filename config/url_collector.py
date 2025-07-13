#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Coletor de URLs de produtos da Seara
Autor: Scraper Seara
Data: 2024
"""

import requests
from bs4 import BeautifulSoup
import json
import time
import logging
from urllib.parse import urljoin, urlparse

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('config/url_collector.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

class URLCollectorSeara:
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
        
        self.base_url = "https://www.seara.com.br/produtos/"
        self.urls_coletadas = []
        self.pagina_atual = 1
        
    def coletar_urls_pagina(self, url):
        """
        Coleta URLs de produtos de uma página específica
        """
        try:
            logging.info(f"Coletando URLs da página: {url}")
            
            # Faz a requisição HTTP
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            if response.encoding == 'ISO-8859-1':
                response.encoding = 'utf-8'
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Verifica se chegou ao fim (mensagem de "não encontramos produtos")
            fim_encontrado = soup.find('h4', string='OPS! Não conseguimos encontrar os produtos que você está buscando.')
            if fim_encontrado:
                logging.info("🏁 Fim das páginas encontrado!")
                return False
            
            # Procura pela seção de produtos
            produtos_container = soup.find('div', class_='row')
            if not produtos_container:
                logging.warning("Container de produtos não encontrado")
                return True
            
            # Encontra todos os artigos de produtos
            produtos = produtos_container.find_all('article', class_='product-thumb')
            
            if not produtos:
                logging.warning("Nenhum produto encontrado nesta página")
                return True
            
            logging.info(f"Encontrados {len(produtos)} produtos na página {self.pagina_atual}")
            
            # Extrai URLs dos produtos
            for produto in produtos:
                link = produto.find('a')
                if link and link.get('href'):
                    url_produto = link.get('href')
                    
                    # Verifica se é uma URL válida de produto
                    if '/produto/' in url_produto:
                        # Pega o nome do produto do título
                        titulo_element = produto.find('h3')
                        nome_produto = titulo_element.get_text(strip=True) if titulo_element else "Produto sem nome"
                        
                        # Adiciona à lista se não estiver duplicada
                        if url_produto not in [item['url'] for item in self.urls_coletadas]:
                            self.urls_coletadas.append({
                                'nome': nome_produto,
                                'url': url_produto
                            })
                            logging.info(f"✅ {nome_produto}")
                        else:
                            logging.debug(f"URL duplicada ignorada: {url_produto}")
            
            return True
            
        except Exception as e:
            logging.error(f"Erro ao coletar URLs da página {url}: {e}")
            return False
    
    def coletar_todas_urls(self):
        """
        Coleta URLs de todas as páginas de produtos
        """
        logging.info("🚀 INICIANDO COLETA DE URLs")
        logging.info("=" * 60)
        
        while True:
            # Constrói a URL da página atual
            if self.pagina_atual == 1:
                url_pagina = self.base_url
            else:
                url_pagina = f"{self.base_url}page/{self.pagina_atual}/"
            
            logging.info(f"📄 Processando página {self.pagina_atual}: {url_pagina}")
            
            # Coleta URLs da página atual
            continuar = self.coletar_urls_pagina(url_pagina)
            
            if not continuar:
                break
            
            # Delay entre requisições para ser respeitoso
            time.sleep(2)
            self.pagina_atual += 1
        
        logging.info(f"📊 Total de URLs coletadas: {len(self.urls_coletadas)}")
        return self.urls_coletadas
    
    def salvar_urls_json(self, filename='dados/urls_produtos_seara.json'):
        """
        Salva as URLs coletadas em arquivo JSON
        """
        try:
            # Cria o diretório se não existir
            import os
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            
            # Prepara os dados para salvar
            dados_salvar = {
                'total_produtos': len(self.urls_coletadas),
                'data_coleta': time.strftime('%Y-%m-%d %H:%M:%S'),
                'urls': self.urls_coletadas
            }
            
            # Salva em JSON
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(dados_salvar, f, ensure_ascii=False, indent=2)
            
            logging.info(f"💾 URLs salvas em: {filename}")
            return True
            
        except Exception as e:
            logging.error(f"Erro ao salvar JSON: {e}")
            return False
    
    def carregar_urls_json(self, filename='dados/urls_produtos_seara.json'):
        """
        Carrega URLs de um arquivo JSON
        """
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                dados = json.load(f)
            
            self.urls_coletadas = dados.get('urls', [])
            logging.info(f"📂 URLs carregadas do arquivo: {len(self.urls_coletadas)}")
            return self.urls_coletadas
            
        except FileNotFoundError:
            logging.warning(f"Arquivo {filename} não encontrado")
            return []
        except Exception as e:
            logging.error(f"Erro ao carregar JSON: {e}")
            return []

def main():
    """
    Função principal
    """
    print("🚀 INICIANDO COLETOR DE URLs DA SEARA")
    print("=" * 60)
    
    collector = URLCollectorSeara()
    
    # Coleta todas as URLs
    urls_coletadas = collector.coletar_todas_urls()
    
    if urls_coletadas:
        # Salva em JSON
        sucesso = collector.salvar_urls_json()
        
        if sucesso:
            print(f"\n✅ COLETA CONCLUÍDA COM SUCESSO!")
            print(f"📊 Total de produtos encontrados: {len(urls_coletadas)}")
            print(f"📁 Arquivo salvo: dados/urls_produtos_seara.json")
            
            # Mostra alguns exemplos
            print("\n📋 Exemplos de produtos encontrados:")
            for i, produto in enumerate(urls_coletadas[:5], 1):
                print(f"  {i}. {produto['nome']}")
                print(f"     URL: {produto['url']}")
            
            if len(urls_coletadas) > 5:
                print(f"  ... e mais {len(urls_coletadas) - 5} produtos")
        else:
            print("❌ Erro ao salvar arquivo JSON")
    else:
        print("❌ Nenhuma URL foi coletada")

if __name__ == "__main__":
    main() 