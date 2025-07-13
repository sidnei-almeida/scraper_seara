#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Scraper para extrair dados nutricionais de produtos da Seara
Autor: Scraper Seara
Data: 2024
"""

import requests
from bs4 import BeautifulSoup
import csv
import re
from datetime import datetime
import logging
import time

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('config/scraper_seara.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

class ScraperSeara:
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
        
        # Mapeamento de nutrientes com variações
        self.nutrientes_map = {
            'Valor Energético (kcal)': 'CALORIAS',
            'Valor energético (kcal)': 'CALORIAS',
            'Carboidratos (g)': 'CARBOIDRATOS',
            'Proteínas (g)': 'PROTEINAS',
            'Gorduras Totais (g)': 'GORDURAS_TOTAIS',
            'Gorduras totais (g)': 'GORDURAS_TOTAIS',
            'Gorduras Saturadas (g)': 'GORDURAS_SATURADAS',
            'Gorduras saturadas (g)': 'GORDURAS_SATURADAS',
            'Gorduras Trans (g)': 'GORDURAS_TRANS',
            'Gorduras trans (g)': 'GORDURAS_TRANS',
            'Fibra Alimentar Total (g)': 'FIBRAS',
            'Fibras Alimentares (g)': 'FIBRAS',
            'Fibras alimentares (g)': 'FIBRAS',
            'Açúcares totais (g)': 'ACUCARES',
            'Açúcares Totais (g)': 'ACUCARES',
            'Sódio (mg)': 'SODIO'
        }
    
    def extrair_dados_produto(self, url):
        """
        Extrai dados nutricionais de um produto da Seara
        """
        try:
            logging.info(f"Iniciando extração da URL: {url}")
            
            # Faz a requisição HTTP
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            if response.encoding == 'ISO-8859-1':
                response.encoding = 'utf-8'
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extrai dados do produto
            dados_produto = self.extrair_informacoes_basicas(soup, url)
            dados_nutricionais = self.extrair_dados_nutricionais(soup)
            
            # Combina os dados e mapeia para as novas chaves das colunas
            dados_completos = {**dados_produto}
            
            # Atualiza a porção se foi extraída da tabela
            if 'PORCAO' in dados_nutricionais:
                dados_completos['PORCAO (g)'] = dados_nutricionais['PORCAO']
                logging.info(f"Porção atualizada para: {dados_nutricionais['PORCAO']}g")
            
            # Mapeia os dados nutricionais para as novas chaves
            mapeamento_colunas = {
                'CALORIAS': 'CALORIAS (kcal)',
                'CARBOIDRATOS': 'CARBOIDRATOS (g)',
                'PROTEINAS': 'PROTEINAS (g)',
                'GORDURAS_TOTAIS': 'GORDURAS_TOTAIS (g)',
                'GORDURAS_SATURADAS': 'GORDURAS_SATURADAS (g)',
                'GORDURAS_TRANS': 'GORDURAS_TRANS (g)',
                'FIBRAS': 'FIBRAS (g)',
                'ACUCARES': 'ACUCARES (g)',
                'SODIO': 'SODIO (mg)'
            }
            
            for chave_antiga, valor in dados_nutricionais.items():
                if chave_antiga in mapeamento_colunas:
                    dados_completos[mapeamento_colunas[chave_antiga]] = valor
            
            logging.info(f"Dados extraídos com sucesso: {dados_completos['NOME_PRODUTO']}")
            return dados_completos
            
        except Exception as e:
            logging.error(f"Erro na extração: {e}")
            return None
    
    def extrair_informacoes_basicas(self, soup, url):
        """
        Extrai informações básicas do produto
        """
        dados = {
            'URL': url,
            'CATEGORIA': 'Aves',  # Categoria padrão para produtos da Seara
            'PORCAO (g)': 100  # Porção padrão em gramas
        }
        
        # Nome do produto
        nome_produto = soup.find('h2', class_='highlight-item-contents--title')
        if nome_produto:
            nome = nome_produto.get_text(strip=True)
            dados['NOME_PRODUTO'] = f"{nome} - Seara"
        else:
            # Fallback para h1
            nome_produto = soup.find('h1')
            if nome_produto:
                nome = nome_produto.get_text(strip=True)
                dados['NOME_PRODUTO'] = f"{nome} - Seara"
            else:
                dados['NOME_PRODUTO'] = "Produto não identificado - Seara"
        
        logging.info(f"Nome do produto: {dados['NOME_PRODUTO']}")
        return dados
    
    def extrair_dados_nutricionais(self, soup):
        """
        Extrai dados nutricionais da tabela
        """
        dados_nutricionais = {
            'CALORIAS': 0.0,
            'CARBOIDRATOS': 0.0,
            'PROTEINAS': 0.0,
            'GORDURAS_TOTAIS': 0.0,
            'GORDURAS_SATURADAS': 0.0,
            'GORDURAS_TRANS': 0.0,
            'FIBRAS': 0.0,
            'ACUCARES': 0.0,
            'SODIO': 0.0
        }
        
        # Procura pela seção de informações nutricionais (múltiplas possibilidades)
        secao_nutricional = soup.find('div', id='informacoes-nutricionais-1')
        if not secao_nutricional:
            # Fallback: procura por outras estruturas de tabela nutricional
            secao_nutricional = soup.find('div', class_='facts nutrition-table')
        
        if not secao_nutricional:
            logging.warning("Seção nutricional não encontrada")
            return dados_nutricionais
        
        # Extrai a porção da tabela nutricional
        porcao = self.extrair_porcao_tabela(secao_nutricional)
        if porcao:
            dados_nutricionais['PORCAO'] = porcao
            logging.info(f"Porção extraída da tabela: {porcao}g")
        
        # Procura por todas as linhas da tabela nutricional
        linhas_tabela = secao_nutricional.find_all('div', class_='table-container')
        
        if not linhas_tabela:
            logging.warning("Linhas da tabela nutricional não encontradas")
            return dados_nutricionais
        
        logging.info(f"Encontradas {len(linhas_tabela)} linhas na tabela nutricional")
        
        # Lista para debug de nutrientes encontrados
        nutrientes_encontrados = []
        
        for linha in linhas_tabela:
            # Extrai o nome do nutriente
            label_div = linha.find('div', class_='label')
            if not label_div:
                logging.debug("Label div não encontrado")
                continue
                
            nome_nutriente = label_div.get_text(strip=True)
            nutrientes_encontrados.append(nome_nutriente)
            logging.debug(f"Processando nutriente: {nome_nutriente}")
            
            # Extrai o valor
            valor_div = linha.find('div', class_='daily-value')
            if not valor_div:
                logging.debug(f"Valor div não encontrado para: {nome_nutriente}")
                continue
                
            valor_element = valor_div.find('p', class_='daily-value-subtitle')
            if not valor_element:
                # Fallback: procura por qualquer elemento com valor
                valor_element = valor_div.find('p')
                if not valor_element:
                    logging.debug(f"Valor element não encontrado para: {nome_nutriente}")
                    continue
                
            valor_texto = valor_element.get_text(strip=True)
            logging.debug(f"Valor encontrado: '{valor_texto}' para {nome_nutriente}")
            
            # Converte para número
            try:
                if valor_texto == '*':
                    valor = 0
                else:
                    # Remove espaços e converte para float
                    valor_texto_limpo = valor_texto.strip()
                    valor = float(valor_texto_limpo)
                    logging.debug(f"Valor convertido: '{valor_texto_limpo}' -> {valor}")
            except ValueError as e:
                logging.warning(f"Erro ao converter valor '{valor_texto}' para número: {e}")
                valor = 0
            
            # Mapeia o nutriente para a coluna do CSV
            if nome_nutriente in self.nutrientes_map:
                coluna = self.nutrientes_map[nome_nutriente]
                dados_nutricionais[coluna] = valor
                logging.info(f"✅ {nome_nutriente}: {valor} -> {coluna}")
            else:
                logging.debug(f"❌ Nutriente não mapeado: {nome_nutriente}")
        
        # Log de debug com todos os nutrientes encontrados
        logging.info(f"📋 Nutrientes encontrados na tabela: {nutrientes_encontrados}")
        
        # Log específico para nutrientes que não foram encontrados
        nutrientes_esperados = ['Valor energético (kcal)', 'Gorduras totais (g)', 'Fibras alimentares (g)']
        for nutriente in nutrientes_esperados:
            if nutriente not in nutrientes_encontrados:
                logging.warning(f"⚠️ Nutriente esperado não encontrado: {nutriente}")
        
        return dados_nutricionais
    
    def extrair_porcao_tabela(self, secao_nutricional):
        """
        Extrai a porção da tabela nutricional
        """
        import re
        
        # Procura pelo elemento daily-value-title que contém a porção
        porcao_element = secao_nutricional.find('p', class_='daily-value-title')
        if porcao_element:
            porcao_texto = porcao_element.get_text(strip=True)
            logging.debug(f"Texto da porção encontrado: '{porcao_texto}'")
            
            # Extrai o número da porção usando regex
            match = re.search(r'(\d+)g', porcao_texto, re.IGNORECASE)
            if match:
                porcao = int(match.group(1))
                logging.info(f"Porção extraída: {porcao}g")
                return porcao
        
        logging.warning("Porção não encontrada na tabela nutricional")
        return None
    
    def salvar_csv(self, dados, filename='dados/dados_nutricionais_seara.csv'):
        """
        Salva os dados em arquivo CSV
        """
        try:
            # Define as colunas na ordem especificada com unidades
            colunas = [
                'NOME_PRODUTO',
                'URL', 
                'CATEGORIA',
                'PORCAO (g)',
                'CALORIAS (kcal)',
                'CARBOIDRATOS (g)',
                'PROTEINAS (g)',
                'GORDURAS_TOTAIS (g)',
                'GORDURAS_SATURADAS (g)',
                'GORDURAS_TRANS (g)',
                'FIBRAS (g)',
                'ACUCARES (g)',
                'SODIO (mg)'
            ]
            
            # Verifica se o arquivo já existe
            arquivo_existe = False
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    arquivo_existe = True
            except FileNotFoundError:
                pass
            
            # Salva os dados
            with open(filename, 'a', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=colunas)
                
                # Escreve o cabeçalho se o arquivo não existir
                if not arquivo_existe:
                    writer.writeheader()
                
                # Escreve os dados
                writer.writerow(dados)
            
            logging.info(f"Dados salvos em: {filename}")
            return True
            
        except Exception as e:
            logging.error(f"Erro ao salvar CSV: {e}")
            return False
    
    def processar_produto(self, url):
        """
        Processa um produto completo: extrai dados e salva em CSV
        """
        logging.info("=" * 60)
        logging.info(f"INICIANDO PROCESSAMENTO: {url}")
        logging.info("=" * 60)
        
        # Extrai os dados
        dados = self.extrair_dados_produto(url)
        
        if dados:
            # Salva em CSV
            sucesso = self.salvar_csv(dados)
            
            if sucesso:
                logging.info("✅ PROCESSAMENTO CONCLUÍDO COM SUCESSO!")
                print(f"✅ {dados['NOME_PRODUTO']} - Extraído com sucesso!")
                return True
            else:
                logging.error("❌ Erro ao salvar dados")
                return False
        else:
            logging.error("❌ Erro na extração de dados")
            return False
    
    def processar_lista_produtos(self, urls):
        """
        Processa uma lista de produtos
        """
        print("🚀 INICIANDO PROCESSAMENTO EM LOTE")
        print("=" * 60)
        
        total_urls = len(urls)
        sucessos = 0
        falhas = 0
        
        for i, url in enumerate(urls, 1):
            print(f"\n📋 Processando {i}/{total_urls}: {url}")
            
            try:
                sucesso = self.processar_produto(url)
                if sucesso:
                    sucessos += 1
                else:
                    falhas += 1
                
                # Delay entre requisições para ser respeitoso
                if i < total_urls:
                    time.sleep(2)
                    
            except Exception as e:
                logging.error(f"Erro ao processar {url}: {e}")
                print(f"❌ Erro ao processar: {url}")
                falhas += 1
        
        # Relatório final
        print("\n" + "=" * 60)
        print("📊 RELATÓRIO FINAL")
        print("=" * 60)
        print(f"✅ Produtos processados com sucesso: {sucessos}")
        print(f"❌ Produtos com falha: {falhas}")
        print(f"📁 Arquivo CSV: dados/dados_nutricionais_seara.csv")
        print("=" * 60)
        
        return sucessos, falhas

def main():
    """
    Função principal
    """
    import json
    import os
    
    scraper = ScraperSeara()
    
    # Tenta carregar URLs do arquivo JSON
    arquivo_urls = 'dados/urls_produtos_seara.json'
    
    if os.path.exists(arquivo_urls):
        try:
            with open(arquivo_urls, 'r', encoding='utf-8') as f:
                dados_json = json.load(f)
            
            urls = [produto['url'] for produto in dados_json.get('urls', [])]
            total_produtos = len(urls)
            
            print(f"📂 URLs carregadas do arquivo: {total_produtos} produtos")
            print(f"📅 Data da coleta: {dados_json.get('data_coleta', 'N/A')}")
            
            if total_produtos == 0:
                print("❌ Nenhuma URL encontrada no arquivo JSON")
                print("💡 Execute primeiro: python config/url_collector.py")
                return
            
        except Exception as e:
            print(f"❌ Erro ao carregar arquivo JSON: {e}")
            return
    else:
        print("❌ Arquivo de URLs não encontrado")
        print("💡 Execute primeiro: python config/url_collector.py")
        return
    
    # Teste específico para Texas Burger
    print("\n🔍 TESTANDO TEXAS BURGER ESPECIFICAMENTE")
    print("=" * 60)
    dados = scraper.extrair_dados_produto('https://www.seara.com.br/produto/texas-burger-misto-cheddar-112g/')
    if dados:
        print(f"Nome: {dados['NOME_PRODUTO']}")
        print(f"Porção: {dados['PORCAO (g)']}g")
        print(f"Calorias: {dados['CALORIAS (kcal)']}")
        print(f"Proteínas: {dados['PROTEINAS (g)']}")
        print(f"Carboidratos: {dados['CARBOIDRATOS (g)']}")
        print(f"Gorduras Totais: {dados['GORDURAS_TOTAIS (g)']}")
        print(f"Gorduras Trans: {dados['GORDURAS_TRANS (g)']}")
        print(f"Fibras: {dados['FIBRAS (g)']}")
        print(f"Sódio: {dados['SODIO (mg)']}")
    
    print("\n" + "=" * 60)
    print("🚀 PROCESSANDO TODAS AS URLs")
    print("=" * 60)
    
    sucessos, falhas = scraper.processar_lista_produtos(urls)
    
    if falhas == 0:
        print("🎯 Todos os produtos foram processados com sucesso!")
    else:
        print(f"⚠️ {falhas} produtos tiveram falhas no processamento")
    
    print("📁 Verifique o arquivo: dados/dados_nutricionais_seara.csv")

if __name__ == "__main__":
    main() 