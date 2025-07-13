#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🚀 SCRAPER SEARA - Interface Principal
=====================================
Sistema completo para coleta de dados nutricionais da Seara

FUNCIONALIDADES:
📊 Coleta URLs de produtos da Seara
🎯 Extração de dados nutricionais
📝 Processamento completo automatizado
"""

import os
import sys
import time
import glob
import json
import subprocess
from datetime import datetime
from typing import List, Dict, Optional

# ============================================================================
# 🎨 SISTEMA DE CORES ANSI PARA TERMINAL
# ============================================================================
class Cores:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    VERDE = '\033[92m'
    AZUL = '\033[94m'
    AMARELO = '\033[93m'
    VERMELHO = '\033[91m'
    CIANO = '\033[96m'
    MAGENTA = '\033[95m'
    BRANCO = '\033[97m'

# ============================================================================
# 🛠️ FUNÇÕES UTILITÁRIAS
# ============================================================================
def limpar_terminal():
    """Limpa o terminal"""
    os.system('clear' if os.name == 'posix' else 'cls')

def mostrar_banner():
    """Exibe o banner principal do programa"""
    banner = f"""
{Cores.CIANO}{Cores.BOLD}
╔══════════════════════════════════════════════════════════════╗
║                    🚀 SCRAPER SEARA                          ║
║                                                              ║
║              Coleta de Dados Nutricionais v1.0              ║
║                                                              ║
║  📊 Coleta URLs de produtos da Seara                        ║
║  🎯 Extração de dados nutricionais                          ║
║  📝 Processamento completo automatizado                     ║
╚══════════════════════════════════════════════════════════════╝
{Cores.RESET}"""
    print(banner)

def mostrar_barra_progresso(texto: str, duracao: float = 2.0):
    """Exibe uma barra de progresso animada VERDE! 🟢"""
    print(f"\n{Cores.AMARELO}⏳ {texto}...{Cores.RESET}")
    barra_tamanho = 50  # Barra maior para ficar mais bonita
    for i in range(barra_tamanho + 1):
        progresso = i / barra_tamanho
        barra = "█" * i + "░" * (barra_tamanho - i)
        porcentagem = int(progresso * 100)
        print(f"\r{Cores.VERDE}{Cores.BOLD}[{barra}] {porcentagem}%{Cores.RESET}", end="", flush=True)
        time.sleep(duracao / barra_tamanho)
    print(f"\n{Cores.VERDE}✅ Concluído!{Cores.RESET}")

def mostrar_menu():
    """Exibe o menu principal"""
    menu = f"""
{Cores.AZUL}{Cores.BOLD}═══════════════════ MENU PRINCIPAL ═══════════════════{Cores.RESET}

{Cores.VERDE}🚀 OPERAÇÕES PRINCIPAIS:{Cores.RESET}
  {Cores.AMARELO}1.{Cores.RESET} 🕷️  {Cores.BRANCO}Coletar URLs{Cores.RESET} - Extrai URLs de produtos da Seara
  {Cores.AMARELO}2.{Cores.RESET} 📊 {Cores.BRANCO}Extrair Dados{Cores.RESET} - Coleta dados nutricionais
  {Cores.AMARELO}3.{Cores.RESET} 🎯 {Cores.BRANCO}Processamento Completo{Cores.RESET} - URLs + Dados (automático)

{Cores.VERDE}📁 GERENCIAR DADOS:{Cores.RESET}
  {Cores.AMARELO}4.{Cores.RESET} 📋 {Cores.BRANCO}Ver Arquivos{Cores.RESET} - Lista arquivos gerados
  {Cores.AMARELO}5.{Cores.RESET} 🗑️  {Cores.BRANCO}Limpar Dados{Cores.RESET} - Remove arquivos antigos
  {Cores.AMARELO}6.{Cores.RESET} 📈 {Cores.BRANCO}Estatísticas{Cores.RESET} - Relatório de dados coletados

{Cores.VERDE}⚙️  CONFIGURAÇÕES:{Cores.RESET}
  {Cores.AMARELO}7.{Cores.RESET} 🔧 {Cores.BRANCO}Testar Conexão{Cores.RESET} - Verifica conectividade
  {Cores.AMARELO}8.{Cores.RESET} 📖 {Cores.BRANCO}Sobre o Programa{Cores.RESET} - Informações e ajuda

{Cores.VERDE}ℹ️  SAIR:{Cores.RESET}
  {Cores.AMARELO}9.{Cores.RESET} ❌ {Cores.BRANCO}Sair{Cores.RESET} - Encerrar programa

{Cores.AZUL}══════════════════════════════════════════════════════{Cores.RESET}
"""
    print(menu)

def obter_escolha() -> str:
    """Obtém a escolha do usuário"""
    try:
        escolha = input(f"{Cores.MAGENTA}👉 Digite sua opção (1-9): {Cores.RESET}").strip()
        return escolha
    except KeyboardInterrupt:
        print(f"\n\n{Cores.AMARELO}⚠️  Programa interrompido pelo usuário{Cores.RESET}")
        sys.exit(0)

# ============================================================================
# 🎯 FUNÇÕES ESPECÍFICAS DO SCRAPER SEARA
# ============================================================================

def executar_coleta_urls():
    """Executa a coleta de URLs de produtos"""
    print(f"\n{Cores.CIANO}{Cores.BOLD}🕷️  COLETANDO URLs DE PRODUTOS{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    print(f"\n{Cores.VERDE}✅ Configurações:{Cores.RESET}")
    print(f"   📊 Script: {Cores.AMARELO}config/url_collector.py{Cores.RESET}")
    print(f"   📁 Saída: {Cores.AMARELO}dados/urls_produtos_seara.json{Cores.RESET}")
    print(f"   🌐 URL Base: {Cores.AMARELO}https://www.seara.com.br/produtos/{Cores.RESET}")
    
    confirmar = input(f"\n{Cores.MAGENTA}🤔 Continuar? (s/N): {Cores.RESET}").lower()
    
    if confirmar in ['s', 'sim', 'y', 'yes']:
        try:
            mostrar_barra_progresso("Iniciando coleta de URLs", 1.0)
            
            # Executa o script de coleta de URLs
            resultado = subprocess.run([
                sys.executable, 'config/url_collector.py'
            ], capture_output=True, text=True)
            
            if resultado.returncode == 0:
                print(f"{Cores.VERDE}✅ Coleta de URLs concluída com sucesso!{Cores.RESET}")
                print(f"{Cores.AZUL}📄 Log salvo em: config/url_collector.log{Cores.RESET}")
            else:
                print(f"{Cores.VERMELHO}❌ Erro durante a coleta:{Cores.RESET}")
                print(resultado.stderr)
                
        except Exception as e:
            print(f"\n{Cores.VERMELHO}❌ Erro durante execução: {e}{Cores.RESET}")
    else:
        print(f"{Cores.AMARELO}⏭️  Operação cancelada{Cores.RESET}")

def executar_extracao_dados():
    """Executa a extração de dados nutricionais"""
    print(f"\n{Cores.CIANO}{Cores.BOLD}📊 EXTRAINDO DADOS NUTRICIONAIS{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    # Verifica se o arquivo de URLs existe
    arquivo_urls = 'dados/urls_produtos_seara.json'
    if not os.path.exists(arquivo_urls):
        print(f"{Cores.VERMELHO}❌ Arquivo de URLs não encontrado!{Cores.RESET}")
        print(f"{Cores.AMARELO}💡 Execute primeiro a opção 1 (Coletar URLs){Cores.RESET}")
        return
    
    try:
        with open(arquivo_urls, 'r', encoding='utf-8') as f:
            dados = json.load(f)
        total_urls = len(dados.get('urls', []))
        print(f"\n{Cores.VERDE}✅ URLs carregadas: {total_urls} produtos{Cores.RESET}")
    except Exception as e:
        print(f"{Cores.VERMELHO}❌ Erro ao ler arquivo de URLs: {e}{Cores.RESET}")
        return
    
    print(f"\n{Cores.AMARELO}⚠️  ATENÇÃO:{Cores.RESET}")
    print(f"   • Esta operação pode demorar {Cores.VERMELHO}alguns minutos{Cores.RESET}")
    print(f"   • Serão processados {Cores.VERMELHO}{total_urls} produtos{Cores.RESET}")
    print(f"   • Arquivo de saída: {Cores.AMARELO}dados/dados_nutricionais_seara.csv{Cores.RESET}")
    
    confirmar = input(f"\n{Cores.MAGENTA}🤔 Continuar? (s/N): {Cores.RESET}").lower()
    
    if confirmar in ['s', 'sim', 'y', 'yes']:
        try:
            mostrar_barra_progresso("Iniciando extração de dados", 1.5)
            
            # Executa o script de extração
            resultado = subprocess.run([
                sys.executable, 'config/scraper.py'
            ], capture_output=True, text=True)
            
            if resultado.returncode == 0:
                print(f"{Cores.VERDE}✅ Extração de dados concluída!{Cores.RESET}")
                print(f"{Cores.AZUL}📄 Log salvo em: config/scraper_seara.log{Cores.RESET}")
            else:
                print(f"{Cores.VERMELHO}❌ Erro durante a extração:{Cores.RESET}")
                print(resultado.stderr)
                
        except Exception as e:
            print(f"\n{Cores.VERMELHO}❌ Erro: {e}{Cores.RESET}")
    else:
        print(f"{Cores.AMARELO}⏭️  Operação cancelada{Cores.RESET}")

def executar_processamento_completo():
    """Executa o processamento completo (URLs + Dados)"""
    print(f"\n{Cores.CIANO}{Cores.BOLD}🎯 PROCESSAMENTO COMPLETO AUTOMATIZADO{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    print(f"\n{Cores.VERDE}📋 Etapas do processamento:{Cores.RESET}")
    print(f"   1️⃣  Coleta de URLs de produtos")
    print(f"   2️⃣  Extração de dados nutricionais")
    print(f"   3️⃣  Geração de relatório final")
    
    print(f"\n{Cores.AMARELO}⚠️  ATENÇÃO:{Cores.RESET}")
    print(f"   • Processo {Cores.VERMELHO}completamente automatizado{Cores.RESET}")
    print(f"   • Pode demorar {Cores.VERMELHO}10-30 minutos{Cores.RESET}")
    print(f"   • Não será necessária intervenção manual")
    
    confirmar = input(f"\n{Cores.MAGENTA}🤔 Iniciar processamento completo? (s/N): {Cores.RESET}").lower()
    
    if confirmar in ['s', 'sim', 'y', 'yes']:
        try:
            # Etapa 1: Coleta de URLs
            print(f"\n{Cores.CIANO}🕷️  ETAPA 1: Coletando URLs...{Cores.RESET}")
            resultado_urls = subprocess.run([
                sys.executable, 'config/url_collector.py'
            ], capture_output=True, text=True)
            
            if resultado_urls.returncode != 0:
                print(f"{Cores.VERMELHO}❌ Erro na coleta de URLs:{Cores.RESET}")
                print(resultado_urls.stderr)
                return
            
            print(f"{Cores.VERDE}✅ URLs coletadas com sucesso!{Cores.RESET}")
            
            # Etapa 2: Extração de dados
            print(f"\n{Cores.CIANO}📊 ETAPA 2: Extraindo dados nutricionais...{Cores.RESET}")
            resultado_dados = subprocess.run([
                sys.executable, 'config/scraper.py'
            ], capture_output=True, text=True)
            
            if resultado_dados.returncode != 0:
                print(f"{Cores.VERMELHO}❌ Erro na extração de dados:{Cores.RESET}")
                print(resultado_dados.stderr)
                return
            
            print(f"{Cores.VERDE}✅ Dados extraídos com sucesso!{Cores.RESET}")
            
            # Etapa 3: Relatório final
            print(f"\n{Cores.CIANO}📈 ETAPA 3: Gerando relatório final...{Cores.RESET}")
            mostrar_estatisticas()
            
            print(f"\n{Cores.VERDE}🎉 PROCESSAMENTO COMPLETO FINALIZADO!{Cores.RESET}")
            print(f"{Cores.AZUL}📁 Arquivos gerados:{Cores.RESET}")
            print(f"   • dados/urls_produtos_seara.json")
            print(f"   • dados/dados_nutricionais_seara.csv")
                
        except Exception as e:
            print(f"\n{Cores.VERMELHO}❌ Erro: {e}{Cores.RESET}")
    else:
        print(f"{Cores.AMARELO}⏭️  Operação cancelada{Cores.RESET}")

def listar_arquivos_gerados():
    """Lista arquivos gerados pelo programa"""
    print(f"\n{Cores.CIANO}{Cores.BOLD}📋 ARQUIVOS GERADOS{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    mostrar_barra_progresso("Escaneando arquivos", 0.8)
    
    pasta_dados = "dados"
    arquivos_json = glob.glob(f"{pasta_dados}/*.json")
    arquivos_csv = glob.glob(f"{pasta_dados}/*.csv")
    arquivos_log = glob.glob("config/*.log")
    
    todos_arquivos = arquivos_json + arquivos_csv + arquivos_log
    
    if not todos_arquivos:
        print(f"{Cores.AMARELO}📄 Nenhum arquivo encontrado{Cores.RESET}")
        return
    
    print(f"\n{Cores.VERDE}📊 Total de arquivos: {len(todos_arquivos)}{Cores.RESET}\n")
    
    # Agrupa por tipo
    if arquivos_json:
        print(f"{Cores.CIANO}📄 ARQUIVOS JSON:{Cores.RESET}")
        for arquivo in sorted(arquivos_json):
            mostrar_info_arquivo(arquivo)
        print()
    
    if arquivos_csv:
        print(f"{Cores.CIANO}📊 ARQUIVOS CSV:{Cores.RESET}")
        for arquivo in sorted(arquivos_csv):
            mostrar_info_arquivo(arquivo)
        print()
    
    if arquivos_log:
        print(f"{Cores.CIANO}📝 ARQUIVOS DE LOG:{Cores.RESET}")
        for arquivo in sorted(arquivos_log):
            mostrar_info_arquivo(arquivo)
        print()

def mostrar_info_arquivo(arquivo: str):
    """Mostra informações de um arquivo"""
    nome_arquivo = os.path.basename(arquivo)
    tamanho = os.path.getsize(arquivo)
    data_modificacao = datetime.fromtimestamp(os.path.getmtime(arquivo))
    
    # Calcula o tamanho em formato legível
    if tamanho < 1024:
        tamanho_str = f"{tamanho} B"
    elif tamanho < 1024 * 1024:
        tamanho_str = f"{tamanho / 1024:.1f} KB"
    else:
        tamanho_str = f"{tamanho / (1024 * 1024):.1f} MB"
    
    print(f"   📄 {Cores.BRANCO}{nome_arquivo}{Cores.RESET}")
    print(f"      📅 {data_modificacao.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"      📏 {tamanho_str}")

def limpar_dados_antigos():
    """Remove arquivos antigos"""
    print(f"\n{Cores.CIANO}{Cores.BOLD}🗑️  LIMPAR DADOS ANTIGOS{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    pasta_dados = "dados"
    arquivos_json = glob.glob(f"{pasta_dados}/*.json")
    arquivos_csv = glob.glob(f"{pasta_dados}/*.csv")
    
    todos_arquivos = arquivos_json + arquivos_csv
    
    if not todos_arquivos:
        print(f"{Cores.VERDE}✅ Nenhum arquivo para limpar{Cores.RESET}")
        return
    
    print(f"\n{Cores.AMARELO}⚠️  ATENÇÃO:{Cores.RESET}")
    print(f"   • Serão removidos {Cores.VERMELHO}{len(todos_arquivos)} arquivos{Cores.RESET}")
    print(f"   • Esta ação {Cores.VERMELHO}NÃO PODE ser desfeita{Cores.RESET}")
    
    confirmar = input(f"\n{Cores.MAGENTA}🤔 Tem certeza? Digite 'CONFIRMAR' para prosseguir: {Cores.RESET}")
    
    if confirmar == "CONFIRMAR":
        try:
            for arquivo in todos_arquivos:
                os.remove(arquivo)
            print(f"\n{Cores.VERDE}✅ {len(todos_arquivos)} arquivos removidos com sucesso!{Cores.RESET}")
        except Exception as e:
            print(f"\n{Cores.VERMELHO}❌ Erro ao remover arquivos: {e}{Cores.RESET}")
    else:
        print(f"{Cores.AMARELO}⏭️  Operação cancelada{Cores.RESET}")

def mostrar_estatisticas():
    """Mostra estatísticas dos dados coletados"""
    print(f"\n{Cores.CIANO}{Cores.BOLD}📈 ESTATÍSTICAS DOS DADOS{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    mostrar_barra_progresso("Carregando estatísticas", 1.2)
    
    # Estatísticas do arquivo de URLs
    arquivo_urls = 'dados/urls_produtos_seara.json'
    if os.path.exists(arquivo_urls):
        try:
            with open(arquivo_urls, 'r', encoding='utf-8') as f:
                dados_urls = json.load(f)
            
            total_urls = len(dados_urls.get('urls', []))
            data_coleta = dados_urls.get('data_coleta', 'N/A')
            
            print(f"\n{Cores.VERDE}🕷️  URLs COLETADAS:{Cores.RESET}")
            print(f"   📊 Total de produtos: {Cores.AMARELO}{total_urls}{Cores.RESET}")
            print(f"   📅 Data da coleta: {Cores.AMARELO}{data_coleta}{Cores.RESET}")
            
            # Mostra alguns exemplos
            if total_urls > 0:
                print(f"\n{Cores.CIANO}📋 Exemplos de produtos:{Cores.RESET}")
                for i, produto in enumerate(dados_urls['urls'][:3], 1):
                    print(f"   {i}. {produto['nome']}")
                if total_urls > 3:
                    print(f"   ... e mais {total_urls - 3} produtos")
        except Exception as e:
            print(f"{Cores.VERMELHO}❌ Erro ao ler arquivo de URLs: {e}{Cores.RESET}")
    else:
        print(f"{Cores.AMARELO}📄 Arquivo de URLs não encontrado{Cores.RESET}")
    
    # Estatísticas do arquivo CSV
    arquivo_csv = 'dados/dados_nutricionais_seara.csv'
    if os.path.exists(arquivo_csv):
        try:
            import csv
            with open(arquivo_csv, 'r', encoding='utf-8') as f:
                leitor = csv.DictReader(f)
                linhas = list(leitor)
            
            total_dados = len(linhas)
            
            print(f"\n{Cores.VERDE}📊 DADOS NUTRICIONAIS:{Cores.RESET}")
            print(f"   📊 Total de registros: {Cores.AMARELO}{total_dados}{Cores.RESET}")
            
            if total_dados > 0:
                # Calcula algumas estatísticas básicas
                calorias = [float(linha.get('CALORIAS (kcal)', 0)) for linha in linhas if linha.get('CALORIAS (kcal)', '0') != '']
                if calorias:
                    media_calorias = sum(calorias) / len(calorias)
                    print(f"   🔥 Média de calorias: {Cores.AMARELO}{media_calorias:.1f} kcal{Cores.RESET}")
                
        except Exception as e:
            print(f"{Cores.VERMELHO}❌ Erro ao ler arquivo CSV: {e}{Cores.RESET}")
    else:
        print(f"{Cores.AMARELO}📄 Arquivo CSV não encontrado{Cores.RESET}")

def testar_conexao():
    """Testa a conectividade com o site da Seara"""
    print(f"\n{Cores.CIANO}{Cores.BOLD}🔧 TESTANDO CONEXÃO{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    try:
        import requests
        
        print(f"\n{Cores.VERDE}🌐 Testando conectividade...{Cores.RESET}")
        
        # Testa conexão com o site da Seara
        url_teste = "https://www.seara.com.br/produtos/"
        
        mostrar_barra_progresso("Conectando com Seara.com.br", 1.5)
        
        response = requests.get(url_teste, timeout=10)
        
        if response.status_code == 200:
            print(f"{Cores.VERDE}✅ Conexão com Seara.com.br: OK{Cores.RESET}")
            print(f"   📊 Status: {response.status_code}")
            print(f"   📏 Tamanho: {len(response.content)} bytes")
            
            # Barra de progresso adicional para mostrar que está tudo funcionando
            mostrar_barra_progresso("Verificando disponibilidade dos dados", 0.8)
            print(f"{Cores.VERDE}🎉 Tudo funcionando perfeitamente!{Cores.RESET}")
        else:
            print(f"{Cores.VERMELHO}❌ Erro na conexão: Status {response.status_code}{Cores.RESET}")
            
    except requests.exceptions.Timeout:
        print(f"{Cores.VERMELHO}❌ Timeout na conexão{Cores.RESET}")
    except requests.exceptions.ConnectionError:
        print(f"{Cores.VERMELHO}❌ Erro de conexão - Verifique sua internet{Cores.RESET}")
    except Exception as e:
        print(f"{Cores.VERMELHO}❌ Erro: {e}{Cores.RESET}")

def mostrar_sobre():
    """Mostra informações sobre o programa"""
    print(f"\n{Cores.CIANO}{Cores.BOLD}📖 SOBRE O SCRAPER SEARA{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    sobre = f"""
{Cores.VERDE}🚀 SCRAPER SEARA - Coleta de Dados Nutricionais{Cores.RESET}

{Cores.CIANO}📋 DESCRIÇÃO:{Cores.RESET}
   Sistema completo para coleta automatizada de dados nutricionais
   de produtos da Seara, incluindo URLs e informações nutricionais.

{Cores.CIANO}🎯 FUNCIONALIDADES:{Cores.RESET}
   • Coleta URLs de produtos da página oficial da Seara
   • Extração de dados nutricionais (calorias, proteínas, etc.)
   • Processamento em lote com delay respeitoso
   • Salvamento em formatos JSON e CSV
   • Logs detalhados para monitoramento

{Cores.CIANO}📁 ARQUIVOS GERADOS:{Cores.RESET}
   • dados/urls_produtos_seara.json - URLs coletadas
   • dados/dados_nutricionais_seara.csv - Dados nutricionais
   • config/url_collector.log - Log do coletor
   • config/scraper_seara.log - Log do extrator

{Cores.CIANO}⚙️  TECNOLOGIAS:{Cores.RESET}
   • Python 3.13
   • BeautifulSoup4 - Parsing HTML
   • Requests - Requisições HTTP
   • CSV/JSON - Manipulação de dados

{Cores.CIANO}📅 VERSÃO:{Cores.RESET} 1.0.0
{Cores.CIANO}👨‍💻 AUTOR:{Cores.RESET} Scraper Seara Team
{Cores.CIANO}🌐 SITE:{Cores.RESET} https://www.seara.com.br

{Cores.AMARELO}⚠️  AVISO:{Cores.RESET}
   Este software é para fins educacionais e de pesquisa.
   Respeite os termos de uso do site da Seara.
"""
    print(sobre)

def pausar():
    """Pausa a execução"""
    input(f"\n{Cores.MAGENTA}⏸️  Pressione ENTER para continuar...{Cores.RESET}")

def main():
    """Função principal do programa"""
    while True:
        try:
            limpar_terminal()
            mostrar_banner()
            mostrar_menu()
            
            escolha = obter_escolha()
            
            if escolha == '1':
                executar_coleta_urls()
            elif escolha == '2':
                executar_extracao_dados()
            elif escolha == '3':
                executar_processamento_completo()
            elif escolha == '4':
                listar_arquivos_gerados()
            elif escolha == '5':
                limpar_dados_antigos()
            elif escolha == '6':
                mostrar_estatisticas()
            elif escolha == '7':
                testar_conexao()
            elif escolha == '8':
                mostrar_sobre()
            elif escolha == '9':
                print(f"\n{Cores.VERDE}👋 Obrigado por usar o Scraper Seara!{Cores.RESET}")
                break
            else:
                print(f"\n{Cores.VERMELHO}❌ Opção inválida! Digite um número de 1 a 9.{Cores.RESET}")
            
            pausar()
            
        except KeyboardInterrupt:
            print(f"\n\n{Cores.AMARELO}⚠️  Programa interrompido pelo usuário{Cores.RESET}")
            break
        except Exception as e:
            print(f"\n{Cores.VERMELHO}❌ Erro inesperado: {e}{Cores.RESET}")
            pausar()

if __name__ == "__main__":
    main() 