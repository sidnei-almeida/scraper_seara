#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🧪 TESTE DA BARRA DE PROGRESSO VERDE
====================================
Script para testar a barra de progresso verde do main.py
"""

import time
import os

# Sistema de cores ANSI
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

def main():
    print(f"{Cores.CIANO}{Cores.BOLD}🧪 TESTE DA BARRA DE PROGRESSO VERDE{Cores.RESET}")
    print(f"{Cores.AZUL}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Cores.RESET}")
    
    print(f"\n{Cores.VERDE}🎯 Testando diferentes durações:{Cores.RESET}")
    
    # Teste 1: Barra rápida
    mostrar_barra_progresso("Teste rápido (0.5s)", 0.5)
    
    # Teste 2: Barra média
    mostrar_barra_progresso("Teste médio (1.5s)", 1.5)
    
    # Teste 3: Barra lenta
    mostrar_barra_progresso("Teste lento (3.0s)", 3.0)
    
    print(f"\n{Cores.VERDE}🎉 Todos os testes concluídos!{Cores.RESET}")
    print(f"{Cores.AMARELO}💡 Agora você pode usar o main.py com todas as barras verdes!{Cores.RESET}")

if __name__ == "__main__":
    main() 