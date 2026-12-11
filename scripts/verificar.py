#!/usr/bin/env python3
"""Confere a consistência de spec/ e docs/adr/. Só biblioteca padrão.

Uso: python verificar.py [--raiz .] [--spec spec] [--adr docs/adr]
Sai com código 1 quando há erro. Avisos não reprovam.
"""
import argparse
import re
import sys
from pathlib import Path

ARQUIVO_ADR = re.compile(r"^ADR-(\d{3,})-.+\.md$")
DEFINICAO = re.compile(r"^\s*[-*]\s+`([A-Z][A-Z0-9]*)-(\d{3,})`\s+[—–-]", re.M)
CITACAO = re.compile(r"\b([A-Z][A-Z0-9]*)-(\d{3,})\b")
SECOES_ADR = ("Status", "Data", "Contexto", "Decisão", "Consequências")
STATUS = ("proposto", "aceito", "substituído", "obsoleto",
          "proposed", "accepted", "superseded", "deprecated")


def ler(caminho):
    return caminho.read_text(encoding="utf-8-sig", errors="replace")


def secao(texto, nome):
    achado = re.search(rf"^## {nome}[^\n]*\n(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return achado.group(1).strip() if achado else None


def conferir_adrs(pasta, erros, avisos):
    adrs = {}
    for arquivo in sorted(pasta.glob("ADR-*.md")):
        achado = ARQUIVO_ADR.match(arquivo.name)
        if not achado:
            avisos.append(f"{arquivo.name}: nome fora do padrão ADR-NNN-Titulo.md")
            continue
        numero = int(achado.group(1))
        if numero in adrs:
            erros.append(f"ADR-{numero:03d} usado em dois arquivos: {adrs[numero].name} e {arquivo.name}")
        adrs[numero] = arquivo

    indice = pasta / "README.md"
    texto_indice = ler(indice) if indice.exists() else ""
    if adrs and not texto_indice:
        erros.append(f"{pasta.as_posix()}/README.md (índice dos ADRs) não existe")

    for numero, arquivo in adrs.items():
        texto = ler(arquivo)
        faltam = [s for s in SECOES_ADR if secao(texto, s) is None]
        if faltam:
            erros.append(f"{arquivo.name}: faltam as seções {', '.join(faltam)}")
        status = secao(texto, "Status")
        if status is not None:
            if not status.lower().startswith(STATUS):
                erros.append(f"{arquivo.name}: status desconhecido: {status.splitlines()[0] if status else '(vazio)'}")
            for outro in re.findall(r"(?:Substituído por|Superseded by)\s+\[?ADR-(\d{3,})", status, re.I):
                if int(outro) not in adrs:
                    erros.append(f"{arquivo.name}: substituído por ADR-{outro}, que não existe")
        if texto_indice and arquivo.name not in texto_indice:
            erros.append(f"{arquivo.name}: não está no índice dos ADRs")
    return adrs


def conferir_specs(pasta, adrs, erros, avisos):
    indice = pasta / "README.md"
    texto_indice = ler(indice) if indice.exists() else ""
    if not texto_indice:
        erros.append(f"{pasta.as_posix()}/README.md (índice dos SPECs) não existe")

    specs = [a for a in sorted(pasta.glob("*.md")) if a.name != "README.md"]
    definidos = {}
    for arquivo in specs:
        texto = ler(arquivo)
        if texto_indice and arquivo.name not in texto_indice:
            erros.append(f"{arquivo.name}: não está no índice dos SPECs")
        for prefixo, numero in DEFINICAO.findall(texto):
            ident = f"{prefixo}-{numero}"
            if ident in definidos:
                erros.append(f"{ident} definido duas vezes: {definidos[ident]} e {arquivo.name}")
            else:
                definidos[ident] = arquivo.name

    prefixos = {i.rsplit("-", 1)[0] for i in definidos}
    if texto_indice:
        for prefixo in sorted(prefixos):
            if not re.search(rf"`{prefixo}(-\*)?`", texto_indice):
                avisos.append(f"prefixo {prefixo} não está registrado no índice dos SPECs")
    return specs, definidos, prefixos


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Confere spec/ e docs/adr/.")
    parser.add_argument("--raiz", default=".")
    parser.add_argument("--spec", default="spec")
    parser.add_argument("--adr", default="docs/adr")
    args = parser.parse_args()

    raiz = Path(args.raiz)
    pasta_spec, pasta_adr = raiz / args.spec, raiz / args.adr
    if not pasta_spec.is_dir() and not pasta_adr.is_dir():
        print(f"ERRO: não encontrei {args.spec}/ nem {args.adr}/ em {raiz.resolve()}")
        return 1

    erros, avisos = [], []
    adrs = conferir_adrs(pasta_adr, erros, avisos) if pasta_adr.is_dir() else {}
    specs, definidos, prefixos = [], {}, set()
    if pasta_spec.is_dir():
        specs, definidos, prefixos = conferir_specs(pasta_spec, adrs, erros, avisos)

    # Citações em qualquer documento
    for arquivo in specs + list(adrs.values()):
        citados = set(CITACAO.findall(ler(arquivo)))
        for prefixo, numero in sorted(citados):
            if prefixo == "ADR":
                if pasta_adr.is_dir() and int(numero) not in adrs:
                    erros.append(f"{arquivo.name}: cita ADR-{numero}, que não existe")
            elif prefixo in prefixos and f"{prefixo}-{numero}" not in definidos:
                avisos.append(f"{arquivo.name}: cita {prefixo}-{numero}, que nenhum SPEC define")

    for aviso in avisos:
        print(f"AVISO: {aviso}")
    for erro in erros:
        print(f"ERRO: {erro}")
    print(f"{len(specs)} SPECs, {len(definidos)} requisitos, {len(adrs)} ADRs: "
          f"{len(erros)} erro(s), {len(avisos)} aviso(s).")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
