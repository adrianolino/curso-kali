# Laboratório 02 — RustScan (Kali Linux 2026.3)

Continuação do Laboratorio-01 de Redes. O RustScan é uma das seis ferramentas novas do Kali Linux 2026.3: um scanner de portas moderno e muito rápido, feito para encontrar portas abertas e passar o resultado para o Nmap detalhar os serviços.

> Regra do laboratório: só escaneie máquinas suas ou da sua rede de laboratório (VMs). Nunca escaneie rede de terceiros sem autorização.

## Objetivo
Comparar o RustScan com o scan tradicional e registrar tempo e portas encontradas.

## Pré-requisitos
- Kali Linux 2026.3 atualizado (`grep VERSION /etc/os-release` deve mostrar `2026.3`)
- Uma máquina alvo de laboratório ligada na mesma rede (outra VM, por exemplo)
- O IP do alvo (na VM alvo: `ip a`)

## Passo a passo

1. Confira a versão do sistema e do kernel:
   ```bash
   grep VERSION /etc/os-release
   uname -r
   ```

2. Instale o RustScan, se ainda não estiver instalado:
   ```bash
   sudo apt update && sudo apt install -y rustscan
   rustscan --version
   ```

3. Scan rápido das portas mais comuns do alvo:
   ```bash
   rustscan -a <IP-DO-ALVO>
   ```

4. Scan completo, passando o resultado para o Nmap detalhar serviços e versões:
   ```bash
   rustscan -a <IP-DO-ALVO> -- -sV -sC
   ```
   Tudo depois de `--` é argumento do Nmap.

5. Compare com o Nmap sozinho e anote os tempos:
   ```bash
   time nmap -p- <IP-DO-ALVO>
   time rustscan -a <IP-DO-ALVO>
   ```

6. Salve o resultado para o relatório:
   ```bash
   rustscan -a <IP-DO-ALVO> -- -sV | tee resultado-rustscan.txt
   ```

## O que observar
- Quanto tempo cada scan levou?
- As portas encontradas foram as mesmas nos dois?
- Quais serviços o Nmap identificou nas portas abertas?
- Alguma porta aberta que você não esperava na VM alvo?

## Desafio
Use o script `scan_lab.py` deste laboratório para rodar o RustScan em um IP informado e salvar o resultado com data e hora no nome do arquivo.

## Referência
Anúncio oficial do Kali Linux 2026.3: https://www.kali.org/blog/kali-linux-2026-3-release/
