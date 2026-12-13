# diskdiag/cli/cmd_auto.py
# -*- coding: utf-8 -*-
"""
Comando CLI para análise automática de disco.
Integra venv_scanner, concentration e global_libs para diagnóstico completo.
"""
import sys
import os
import time
import click
from pathlib import Path

# --- INJEÇÃO DE PATH ---
prj_rt = str(Path(__file__).resolve().parents[2])
if prj_rt not in sys.path:
    sys.path.insert(0, prj_rt)

from utils.doxcolors import Fore, Style, init
init(autoreset=True)


@click.command("auto")
@click.option("--venvs", is_flag=True, help="Apenas scanner de venvs")
@click.option("--concentrations", is_flag=True, help="Apenas scanner de concentrações")
@click.option("--libs", is_flag=True, help="Apenas scanner de libs globais")
@click.option("--max-depth", default=6, help="Profundidade máxima de varredura")
@click.option("--recommend", is_flag=True, help="Mostra recomendações de economia")
def cmd_auto(venvs, concentrations, libs, max_depth, recommend):
    """
    🔍 Análise automática de disco: venvs, concentrações e libs globais.
    
    Executa diagnóstico completo do ambiente Python e projetos,
    identificando oportunidades de otimização de espaço.
    
    Exemplos:
        sysutils disk auto                    # Análise completa
        sysutils disk auto --venvs            # Apenas venvs
        sysutils disk auto --concentrations   # Apenas concentrações
        sysutils disk auto --libs             # Apenas libs globais
        sysutils disk auto --recommend        # Com recomendações de economia
    """
    t0 = time.perf_counter()
    
    # Se nenhuma flag específica, executa tudo
    run_all = not (venvs or concentrations or libs)
    
    print("\n" + "=" * 90)
    print(f"{Fore.CYAN}{Style.BRIGHT}{'SYSUTILS DISK AUTO - DIAGNÓSTICO AUTOMÁTICO':^90}{Style.RESET_ALL}")
    print("=" * 90)
    
    venv_results = None
    total_venv_size = 0
    total_concentration_size = 0
    total_global_size = 0
    potential_savings = 0
    
    # 1. Venv Scanner
    if run_all or venvs:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}[1/3] SCANNER DE VENVs{Style.RESET_ALL}")
        print("-" * 90)
        try:
            from diskdiag.analysis.venv_scanner import scan_all_venvs, cross_analyze_libs
            from diskdiag.analysis.disk_analysis import _format_size
            
            venv_results = scan_all_venvs(max_depth=max_depth, show_progress=True)
            
            if venv_results:
                total_venv_size = sum(v["size"] for v in venv_results)
                
                print(f"\n{Fore.CYAN}{Style.BRIGHT}  RESUMO DE VENVs ({len(venv_results)} encontrados){Style.RESET_ALL}")
                print(f"  {Fore.WHITE}Tamanho total     : {Style.RESET_ALL}{Fore.YELLOW}{_format_size(total_venv_size)}{Style.RESET_ALL}")
                
                # Classificação por tags
                old_venvs = [v for v in venv_results if "antigo" in v["tags"]]
                orphan_venvs = [v for v in venv_results if "orfao" in v["tags"]]
                heavy_venvs = [v for v in venv_results if "inchado" in v["tags"]]
                
                print(f"  {Fore.WHITE}Venvs antigos     : {Style.RESET_ALL}{len(old_venvs)} (>180 dias)")
                print(f"  {Fore.WHITE}Venvs órfãos      : {Style.RESET_ALL}{len(orphan_venvs)} (sem código)")
                print(f"  {Fore.WHITE}Venvs inchados    : {Style.RESET_ALL}{len(heavy_venvs)} (>500MB)")
                
                # Tabela detalhada
                print(f"\n{Fore.CYAN}{Style.BRIGHT}  TOP 15 VENVs (por tamanho){Style.RESET_ALL}")
                print(f"  {'#':<3} | {'PROJETO':<30} | {'TAMANHO':>10} | {'IDADE':>6} | {'LIBS':>5} | {'TAGS'}")
                print("  " + "-" * 85)
                
                for i, v in enumerate(venv_results[:15], 1):
                    tags_str = ", ".join(v["tags"]) if v["tags"] else "-"
                    color = Fore.RED if "inchado" in v["tags"] else (Fore.YELLOW if "antigo" in v["tags"] else Fore.WHITE)
                    print(f"  {i:<3} | {color}{v['project_name']:<30}{Style.RESET_ALL} | {_format_size(v['size']):>10} | {v['age_days']:>4}d | {v['lib_count']:>5} | {tags_str}")
                
                if len(venv_results) > 15:
                    print(f"  {Fore.DIM}  ... e mais {len(venv_results) - 15} venv(s){Style.RESET_ALL}")
                
                # Recomendações
                if recommend:
                    print(f"\n{Fore.GREEN}{Style.BRIGHT}  💡 RECOMENDAÇÕES DE ECONOMIA{Style.RESET_ALL}")
                    
                    # Venvs antigos
                    if old_venvs:
                        old_size = sum(v["size"] for v in old_venvs)
                        print(f"  {Fore.YELLOW}▶ {len(old_venvs)} venv(s) antigo(s) (>180 dias): {_format_size(old_size)}{Style.RESET_ALL}")
                        print(f"    {Fore.DIM}Avalie se ainda são necessários. Considere arquivar ou excluir.{Style.RESET_ALL}")
                        potential_savings += old_size * 0.5  # 50% de economia potencial
                    
                    # Venvs órfãos
                    if orphan_venvs:
                        orphan_size = sum(v["size"] for v in orphan_venvs)
                        print(f"  {Fore.RED}▶ {len(orphan_venvs)} venv(s) órfão(s) (sem código): {_format_size(orphan_size)}{Style.RESET_ALL}")
                        print(f"    {Fore.DIM}Candidatos a exclusão imediata.{Style.RESET_ALL}")
                        potential_savings += orphan_size  # 100% de economia
                
                # Cross-analysis
                analysis = cross_analyze_libs(venv_results)
                print(f"\n{Fore.CYAN}{Style.BRIGHT}  CROSS-ANALYSIS DE LIBS{Style.RESET_ALL}")
                print(f"  Libs compartilhadas: {analysis['total_shared']}")
                print(f"  Libs únicas: {analysis['total_unique']}")
                print(f"  Libs pesadas (>10MB): {analysis['total_heavy']}")
                
                if analysis['heavy_libs']:
                    print(f"\n{Fore.YELLOW}{Style.BRIGHT}  TOP 5 LIBS PESADAS{Style.RESET_ALL}")
                    for lib_name, info in sorted(analysis['heavy_libs'].items(), 
                                                key=lambda x: x[1]['max_size'], 
                                                reverse=True)[:5]:
                        proj_str = ", ".join(info['projects'][:3])
                        if len(info['projects']) > 3:
                            proj_str += f" (+{len(info['projects'])-3})"
                        print(f"    {_format_size(info['max_size']):>10} | {lib_name:<20} | {proj_str}")
            else:
                print(f"{Fore.YELLOW}  Nenhum venv encontrado.{Style.RESET_ALL}")
        
        except Exception as e:
            print(f"{Fore.RED}  ✘ Erro no scanner de venvs: {e}{Style.RESET_ALL}")
            import traceback
            traceback.print_exc()
    
    # 2. Concentration Scanner
    if run_all or concentrations:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}[2/3] SCANNER DE CONCENTRAÇÕES{Style.RESET_ALL}")
        print("-" * 90)
        try:
            from diskdiag.analysis.concentration import run_concentration_analysis, render_report
            
            hotspots = run_concentration_analysis(max_depth=max_depth, show_progress=True)
            
            if hotspots:
                total_concentration_size = sum(h["size"] for h in hotspots)
                render_report(hotspots, limit=15)
                
                if recommend:
                    print(f"\n{Fore.GREEN}{Style.BRIGHT}  💡 RECOMENDAÇÕES DE CONCENTRAÇÕES{Style.RESET_ALL}")
                    heavy_files = [h for h in hotspots if h["type"] == "heavy"]
                    if heavy_files:
                        heavy_size = sum(h["size"] for h in heavy_files)
                        print(f"  {Fore.YELLOW}▶ {len(heavy_files)} arquivo(s) pesado(s) (>100MB): {_format_size(heavy_size)}{Style.RESET_ALL}")
                        print(f"    {Fore.DIM}Candidatos a compressão ou arquivamento externo.{Style.RESET_ALL}")
                        potential_savings += heavy_size * 0.7  # 70% com compressão
            else:
                print(f"{Fore.GREEN}  ✔ Nenhuma concentração crítica encontrada.{Style.RESET_ALL}")
        
        except Exception as e:
            print(f"{Fore.RED}  ✘ Erro no scanner de concentrações: {e}{Style.RESET_ALL}")
    
    # 3. Global Libs Scanner
    if run_all or libs:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}[3/3] SCANNER DE LIBS GLOBAIS{Style.RESET_ALL}")
        print("-" * 90)
        try:
            from diskdiag.analysis.global_libs import run_global_analysis, scan_global_libs, find_duplicate_libs
            
            global_libs = scan_global_libs()
            total_global_size = sum(lib[2] for lib in global_libs)
            
            duplicates = find_duplicate_libs(venv_results) if venv_results else {}
            
            # Calcula economia potencial de duplicatas
            if duplicates and recommend:
                print(f"\n{Fore.GREEN}{Style.BRIGHT}  💡 ANÁLISE DE DUPLICATAS{Style.RESET_ALL}")
                
                # Para cada lib duplicada, calcula quanto espaço seria economizado
                # ao manter apenas no global
                dup_savings = 0
                for lib_name, usages in duplicates.items():
                    if len(usages) > 2:  # Apenas libs em 3+ projetos
                        # Pega o tamanho médio da lib nos venvs
                        sizes = [u[2] for u in usages if u[2] > 0]
                        if sizes:
                            avg_size = sum(sizes) / len(sizes)
                            # Economia = (n_projetos - 1) * tamanho_médio
                            dup_savings += (len(usages) - 1) * avg_size
                
                if dup_savings > 0:
                    print(f"  {Fore.YELLOW}▶ Economia potencial ao globalizar libs duplicadas: {_format_size(dup_savings)}{Style.RESET_ALL}")
                    print(f"    {Fore.DIM}Mantenha apenas 1 cópia no Python global.{Style.RESET_ALL}")
                    potential_savings += dup_savings
            
            run_global_analysis(venv_results=venv_results, show_progress=True)
        
        except Exception as e:
            print(f"{Fore.RED}  ✘ Erro no scanner de libs globais: {e}{Style.RESET_ALL}")
    
    # Resumo Final
    total_time = time.perf_counter() - t0
    print("\n" + "=" * 90)
    print(f"{Fore.GREEN}{Style.BRIGHT}{'✔ ANÁLISE CONCLUÍDA':^90}{Style.RESET_ALL}")
    print("=" * 90)
    print(f"  Tempo total: {total_time:.1f}s")
    
    if run_all:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  RESUMO DE USO DE DISCO{Style.RESET_ALL}")
        print(f"  {Fore.WHITE}Venvs              : {Style.RESET_ALL}{_format_size(total_venv_size)}")
        print(f"  {Fore.WHITE}Concentrações      : {Style.RESET_ALL}{_format_size(total_concentration_size)}")
        print(f"  {Fore.WHITE}Libs globais       : {Style.RESET_ALL}{_format_size(total_global_size)}")
        
        if recommend and potential_savings > 0:
            print(f"\n{Fore.GREEN}{Style.BRIGHT}  💰 ECONOMIA POTENCIAL ESTIMADA{Style.RESET_ALL}")
            print(f"  {Fore.YELLOW}{_format_size(potential_savings)}{Style.RESET_ALL} (com otimizações sugeridas)")
            print(f"  {Fore.DIM}Baseado em: exclusão de venvs antigos/órfãos, compressão de arquivos pesados,")
            print(f"  e globalização de libs duplicadas.{Style.RESET_ALL}")
    
    print(f"\n{Fore.DIM}  DICA: Use as flags --venvs, --concentrations ou --libs para análises específicas.")
    print(f"  DICA: Use --recommend para ver recomendações de economia.{Style.RESET_ALL}")
    print("=" * 90 + "\n")


# Alias para compatibilidade
cli = cmd_auto


if __name__ == "__main__":
    cmd_auto()
