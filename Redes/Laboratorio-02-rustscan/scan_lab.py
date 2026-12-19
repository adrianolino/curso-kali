#!/usr/bin/env python3
"""Laboratorio 02 - Redes: roda o RustScan num alvo de laboratorio
e salva o resultado num arquivo com data e hora.

Uso: python3 scan_lab.py <IP-DO-ALVO>
So escaneie maquinas suas ou da sua rede de laboratorio.
"""

import subprocess
import sys
from datetime import datetime


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: python3 scan_lab.py <IP-DO-ALVO>")
        return 1

    alvo = sys.argv[1]
    comando = ["rustscan", "-a", alvo, "--", "-sV"]
    print("Executando:", " ".join(comando))

    inicio = datetime.now()
    resultado = subprocess.run(comando, capture_output=True, text=True)
    duracao = (datetime.now() - inicio).total_seconds()

    saida = resultado.stdout + resultado.stderr
    print(saida)
    print(f"Tempo total: {duracao:.1f} segundos")

    nome_arquivo = f"resultado-{alvo}-{inicio:%Y%m%d-%H%M%S}.txt"
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(f"Alvo: {alvo}\n")
        arquivo.write(f"Data: {inicio:%d/%m/%Y %H:%M:%S}\n")
        arquivo.write(f"Tempo total: {duracao:.1f} segundos\n\n")
        arquivo.write(saida)
    print(f"Resultado salvo em {nome_arquivo}")
    return resultado.returncode


if __name__ == "__main__":
    raise SystemExit(main())
