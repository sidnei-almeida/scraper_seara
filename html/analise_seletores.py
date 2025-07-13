#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análise detalhada dos seletores da página de produto da Seara
Autor: Scraper Seara
Data: 2024
"""

import requests
from bs4 import BeautifulSoup
import json
import re
from datetime import datetime

class AnaliseSeletoresSeara:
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
    
    def analisar_pagina(self, url):
        """
        Analisa a página e extrai todos os seletores importantes
        """
        try:
            print("🔍 ANALISANDO SELETORES DA PÁGINA SEARA")
            print("=" * 60)
            
            # Faz a requisição
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            if response.encoding == 'ISO-8859-1':
                response.encoding = 'utf-8'
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Análise completa
            self.analisar_informacoes_basicas(soup)
            self.analisar_estrutura_produto(soup)
            self.analisar_tabela_nutricional(soup)
            self.analisar_receitas(soup)
            self.analisar_modo_preparo(soup)
            self.analisar_produtos_similares(soup)
            self.analisar_structured_data(soup)
            self.gerar_relatorio_seletores(soup)
            
        except Exception as e:
            print(f"❌ Erro na análise: {e}")
    
    def analisar_informacoes_basicas(self, soup):
        """
        Analisa informações básicas do produto
        """
        print("\n📋 INFORMAÇÕES BÁSICAS")
        print("-" * 40)
        
        # Título do produto
        titulo = soup.find('h1')
        if titulo:
            print(f"✅ Título: {titulo.get_text(strip=True)}")
            print(f"   Seletor: h1")
        
        # Título alternativo
        titulo_alt = soup.find('h2')
        if titulo_alt:
            print(f"✅ Título alternativo: {titulo_alt.get_text(strip=True)}")
            print(f"   Seletor: h2")
        
        # Meta title
        meta_title = soup.find('meta', property='og:title')
        if meta_title:
            print(f"✅ Meta title: {meta_title.get('content')}")
            print(f"   Seletor: meta[property='og:title']")
        
        # Descrição
        descricao = soup.find('p')
        if descricao:
            texto = descricao.get_text(strip=True)
            if len(texto) > 50:
                print(f"✅ Descrição: {texto[:100]}...")
                print(f"   Seletor: p (primeiro)")
    
    def analisar_estrutura_produto(self, soup):
        """
        Analisa a estrutura principal do produto
        """
        print("\n🏷️ ESTRUTURA DO PRODUTO")
        print("-" * 40)
        
        # Container principal do produto
        produto_container = soup.find('div', id='single-product')
        if produto_container:
            print(f"✅ Container principal: div#single-product")
            data_title = produto_container.get('data-title')
            if data_title:
                print(f"   Data-title: {data_title}")
        
        # Imagem do produto
        img_produto = soup.find('img', id='product-carousel-img')
        if img_produto:
            print(f"✅ Imagem principal: img#product-carousel-img")
            print(f"   Alt: {img_produto.get('alt')}")
            print(f"   Src: {img_produto.get('src')}")
        
        # Imagens do carrossel
        imagens_carrossel = soup.find_all('img', class_='product-carousel-img')
        if imagens_carrossel:
            print(f"✅ Imagens carrossel: {len(imagens_carrossel)} encontradas")
            print(f"   Seletor: img.product-carousel-img")
    
    def analisar_tabela_nutricional(self, soup):
        """
        Analisa a tabela nutricional
        """
        print("\n🥗 TABELA NUTRICIONAL")
        print("-" * 40)
        
        # Título da tabela
        titulo_nutricional = soup.find('h4', class_='nutrition-title')
        if titulo_nutricional:
            print(f"✅ Título: {titulo_nutricional.get_text(strip=True)}")
            print(f"   Seletor: h4.nutrition-title")
        
        # Container da tabela
        tabela_container = soup.find('div', class_='facts nutrition-table')
        if tabela_container:
            print(f"✅ Container: div.facts.nutrition-table")
        
        # Linhas da tabela
        linhas_tabela = soup.find_all('div', class_='table-container')
        if linhas_tabela:
            print(f"✅ Linhas da tabela: {len(linhas_tabela)} encontradas")
            print(f"   Seletor: div.table-container")
            
            # Analisa algumas linhas
            for i, linha in enumerate(linhas_tabela[:3]):
                label = linha.find('div', class_='label')
                valor = linha.find('div', class_='daily-value')
                if label and valor:
                    nome = label.get_text(strip=True)
                    valor_texto = valor.get_text(strip=True)
                    print(f"   {i+1}. {nome}: {valor_texto}")
        
        # Toggle entre 100g e porção
        toggle_container = soup.find('div', class_='nutrition-toggle-container')
        if toggle_container:
            print(f"✅ Toggle container: div.nutrition-toggle-container")
    
    def analisar_receitas(self, soup):
        """
        Analisa a seção de receitas
        """
        print("\n👨‍🍳 RECEITAS")
        print("-" * 40)
        
        # Container de receitas
        receitas_container = soup.find('div', class_='recipeList__container')
        if receitas_container:
            print(f"✅ Container: div.recipeList__container")
        
        # Aba de receitas
        aba_receitas = soup.find('p', id='recipeList__tab-name-1')
        if aba_receitas:
            print(f"✅ Aba receitas: p#recipeList__tab-name-1")
            print(f"   Texto: {aba_receitas.get_text(strip=True)}")
        
        # Cards de receitas
        cards_receitas = soup.find_all('div', class_='recipeList__card')
        if cards_receitas:
            print(f"✅ Cards de receitas: {len(cards_receitas)} encontrados")
            print(f"   Seletor: div.recipeList__card")
            
            # Analisa alguns cards
            for i, card in enumerate(cards_receitas[:2]):
                titulo = card.find('div', class_='recipeCard__title')
                tempo = card.find('span', class_='recipeCard__durationTime--time')
                porcoes = card.find('span', class_='recipeCard__durationTime--portion')
                
                if titulo:
                    print(f"   {i+1}. Título: {titulo.get_text(strip=True)}")
                if tempo:
                    print(f"      Tempo: {tempo.get_text(strip=True)}")
                if porcoes:
                    print(f"      Porções: {porcoes.get_text(strip=True)}")
    
    def analisar_modo_preparo(self, soup):
        """
        Analisa a seção de modo de preparo
        """
        print("\n🍳 MODO DE PREPARO")
        print("-" * 40)
        
        # Aba modo de preparo
        aba_preparo = soup.find('p', id='recipeList__tab-name-2')
        if aba_preparo:
            print(f"✅ Aba preparo: p#recipeList__tab-name-2")
            print(f"   Texto: {aba_preparo.get_text(strip=True)}")
        
        # Container de preparo
        preparo_container = soup.find('div', class_='preparation_container')
        if preparo_container:
            print(f"✅ Container: div.preparation_container")
        
        # Blocos de preparo
        blocos_preparo = soup.find_all('div', class_='preparation_block')
        if blocos_preparo:
            print(f"✅ Blocos de preparo: {len(blocos_preparo)} encontrados")
            print(f"   Seletor: div.preparation_block")
            
            # Analisa o conteúdo
            preparo_texto = soup.find('div', class_='preparation')
            if preparo_texto:
                texto = preparo_texto.get_text(strip=True)
                print(f"   Conteúdo: {texto[:200]}...")
    
    def analisar_produtos_similares(self, soup):
        """
        Analisa produtos similares
        """
        print("\n🔄 PRODUTOS SIMILARES")
        print("-" * 40)
        
        # Seção de produtos similares
        secao_similares = soup.find('section', class_='slider-products-similar')
        if secao_similares:
            print(f"✅ Seção: section.slider-products-similar")
        
        # Título da seção
        titulo_similares = secao_similares.find('p', class_='slider-products-similar-title')
        if titulo_similares:
            print(f"✅ Título: {titulo_similares.get_text(strip=True)}")
            print(f"   Seletor: p.slider-products-similar-title")
        
        # Cards de produtos similares
        cards_similares = secao_similares.find_all('div', class_='products-similar-card')
        if cards_similares:
            print(f"✅ Cards similares: {len(cards_similares)} encontrados")
            print(f"   Seletor: div.products-similar-card")
            
            # Analisa alguns cards
            for i, card in enumerate(cards_similares[:2]):
                titulo = card.find('p', class_='products-similar-title')
                link = card.find('a', class_='products-similar-link')
                
                if titulo:
                    print(f"   {i+1}. {titulo.get_text(strip=True)}")
                if link:
                    href = link.get('href')
                    print(f"      Link: {href}")
    
    def analisar_structured_data(self, soup):
        """
        Analisa dados estruturados (JSON-LD)
        """
        print("\n📊 DADOS ESTRUTURADOS (JSON-LD)")
        print("-" * 40)
        
        # Scripts JSON-LD
        scripts_json = soup.find_all('script', type='application/ld+json')
        if scripts_json:
            print(f"✅ Scripts JSON-LD: {len(scripts_json)} encontrados")
            
            for i, script in enumerate(scripts_json):
                try:
                    data = json.loads(script.string)
                    if '@type' in data:
                        tipo = data['@type']
                        print(f"   {i+1}. Tipo: {tipo}")
                        
                        if tipo == 'Product':
                            nome = data.get('name', 'N/A')
                            descricao = data.get('description', 'N/A')
                            print(f"      Nome: {nome}")
                            print(f"      Descrição: {descricao[:100]}...")
                            
                            # Informações nutricionais
                            if 'nutrition' in data:
                                nutrition = data['nutrition']
                                print(f"      Calorias: {nutrition.get('calories', 'N/A')}")
                                print(f"      Proteínas: {nutrition.get('proteinContent', 'N/A')}g")
                                print(f"      Gorduras: {nutrition.get('fatContent', 'N/A')}g")
                
                except json.JSONDecodeError:
                    print(f"   {i+1}. JSON inválido")
    
    def gerar_relatorio_seletores(self, soup):
        """
        Gera relatório completo dos seletores
        """
        print("\n📋 RELATÓRIO COMPLETO DE SELETORES")
        print("=" * 60)
        
        seletores = {
            "informacoes_basicas": {
                "titulo": "h1",
                "titulo_alternativo": "h2", 
                "meta_title": "meta[property='og:title']",
                "descricao": "p (primeiro)",
                "charset": "meta[charset]"
            },
            "estrutura_produto": {
                "container_principal": "div#single-product",
                "imagem_principal": "img#product-carousel-img",
                "imagens_carrossel": "img.product-carousel-img"
            },
            "tabela_nutricional": {
                "titulo": "h4.nutrition-title",
                "container": "div.facts.nutrition-table",
                "linhas": "div.table-container",
                "toggle": "div.nutrition-toggle-container",
                "label": "div.label p",
                "valor": "div.daily-value p.daily-value-subtitle",
                "percentual": "div.value-percentage p.percentage-value"
            },
            "receitas": {
                "container": "div.recipeList__container",
                "aba_receitas": "p#recipeList__tab-name-1",
                "aba_preparo": "p#recipeList__tab-name-2",
                "cards": "div.recipeList__card",
                "titulo_card": "div.recipeCard__title p",
                "tempo": "span.recipeCard__durationTime--time",
                "porcoes": "span.recipeCard__durationTime--portion",
                "imagem": "div.recipeCard__image img"
            },
            "modo_preparo": {
                "container": "div.preparation_container",
                "blocos": "div.preparation_block",
                "conteudo": "div.preparation p"
            },
            "produtos_similares": {
                "secao": "section.slider-products-similar",
                "titulo": "p.slider-products-similar-title",
                "cards": "div.products-similar-card",
                "titulo_card": "p.products-similar-title",
                "link": "a.products-similar-link",
                "imagem": "div.products-similar-img img"
            },
            "dados_estruturados": {
                "scripts_json": "script[type='application/ld+json']"
            }
        }
        
        # Salva o relatório
        with open('html/relatorio_seletores.json', 'w', encoding='utf-8') as f:
            json.dump(seletores, f, indent=2, ensure_ascii=False)
        
        print("✅ Relatório salvo em: html/relatorio_seletores.json")
        
        # Mostra resumo
        print("\n📊 RESUMO DOS SELETORES:")
        for categoria, items in seletores.items():
            print(f"   {categoria}: {len(items)} seletores")
        
        print(f"\n🎯 Total de categorias: {len(seletores)}")
        total_seletores = sum(len(items) for items in seletores.values())
        print(f"🎯 Total de seletores: {total_seletores}")

def main():
    """
    Função principal
    """
    url = "https://www.seara.com.br/produto/frango-de-padaria-alho-na-manteiga/"
    
    analisador = AnaliseSeletoresSeara()
    analisador.analisar_pagina(url)
    
    print("\n" + "=" * 60)
    print("✅ ANÁLISE CONCLUÍDA!")
    print("=" * 60)
    print("📁 Arquivos gerados:")
    print("   - html/relatorio_seletores.json")
    print("=" * 60)

if __name__ == "__main__":
    main() 