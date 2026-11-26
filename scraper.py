"""
Web scraping acadêmico da categoria Colchões - Loja Castor.
Uso responsável: consulte os termos do site e o robots.txt antes de executar.
O script limita a coleta a poucas páginas e aguarda entre as requisições.
"""
from __future__ import annotations

import argparse
import csv
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse, parse_qs, urlencode, urlunparse

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://lojacastor.com.br/colchoes"
OUTPUT = Path("dados/produtos_castor.csv")
HEADERS = {
    "User-Agent": "ProjetoAcademicoWebScraping/1.0 (coleta educacional; contato: informe-seu-email)"
}
TIMEOUT = 25


def moeda_para_float(texto: str | None) -> float | None:
    """Converte 'R$ 2.677,13' para 2677.13."""
    if not texto:
        return None
    valor = re.sub(r"[^0-9,.-]", "", texto).replace(".", "").replace(",", ".")
    try:
        return float(valor)
    except ValueError:
        return None


def definir_pagina(url: str, pagina: int) -> str:
    """Define o parâmetro de paginação comum em lojas Magento."""
    partes = urlparse(url)
    params = parse_qs(partes.query)
    params["p"] = [str(pagina)]
    return urlunparse(partes._replace(query=urlencode(params, doseq=True)))


def texto_seletor(card, seletores: list[str]) -> str | None:
    for seletor in seletores:
        elemento = card.select_one(seletor)
        if elemento:
            texto = elemento.get_text(" ", strip=True)
            if texto:
                return texto
    return None


def extrair_produtos(html: str, url_pagina: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    produtos = []

    # Estrutura padrão Magento: li.product-item / .product-item-link / .price-box.
    cards = soup.select("li.product-item, .product-item")
    if not cards:
        # Alternativa para variações de tema: localiza links de produto e sobe
        # na árvore até encontrar um contêiner com preço.
        encontrados = []
        for link in soup.select("a.product-item-link, a[href*='/colchao']"):
            pai = link
            for _ in range(6):
                if pai.parent is None:
                    break
                pai = pai.parent
                if pai.select_one(".price, [data-price-amount]"):
                    encontrados.append(pai)
                    break
        cards = list(dict.fromkeys(encontrados))

    for card in cards:
        link = card.select_one("a.product-item-link, a[href]")
        nome = texto_seletor(card, [
            ".product-item-link", ".product-name", "h2", "h3", "[itemprop='name']"
        ])
        if not nome or not link or not link.get("href"):
            continue

        # Preço promocional pode aparecer como special-price; o preço normal
        # geralmente está em .price-box .price ou .old-price.
        preco_pix = texto_seletor(card, [
            ".special-price .price", ".price-final_price .price",
            "[data-price-type='finalPrice']", ".price"
        ])
        preco_original = texto_seletor(card, [
            ".old-price .price", ".price-box .price"
        ])
        if not preco_pix and not preco_original:
            continue

        produtos.append({
            "produto": nome,
            "preco_original": moeda_para_float(preco_original or preco_pix),
            "preco_promocional": moeda_para_float(preco_pix or preco_original),
            "url_produto": urljoin(url_pagina, link["href"]),
            "pagina_origem": url_pagina,
            "coletado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        })

    # Remove duplicidades da mesma página por URL.
    unicos = {}
    for produto in produtos:
        unicos[produto["url_produto"]] = produto
    return list(unicos.values())


def coletar(url_base: str, max_paginas: int, intervalo: float) -> list[dict]:
    sessao = requests.Session()
    sessao.headers.update(HEADERS)
    todos = {}

    for pagina in range(1, max_paginas + 1):
        url = definir_pagina(url_base, pagina)
        print(f"Consultando página {pagina}: {url}")
        resposta = sessao.get(url, timeout=TIMEOUT)
        resposta.raise_for_status()

        # Interrompe caso a loja redirecione páginas inexistentes para a primeira.
        url_final = resposta.url
        produtos = extrair_produtos(resposta.text, url_final)
        if not produtos:
            print("Nenhum produto identificado. Verifique o HTML, os seletores ou bloqueios.")
            if pagina == 1:
                print("A coleta foi encerrada para evitar gerar um CSV vazio sem aviso.")
            break

        antes = len(todos)
        for produto in produtos:
            todos[produto["url_produto"]] = produto
        print(f"Produtos nesta página: {len(produtos)} | Novos acumulados: {len(todos)-antes}")

        if len(produtos) < 1:
            break
        if pagina < max_paginas:
            time.sleep(intervalo)

    return list(todos.values())


def salvar_csv(produtos: list[dict], destino: Path) -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    campos = [
        "produto", "preco_original", "preco_promocional",
        "url_produto", "pagina_origem", "coletado_em_utc"
    ]
    with destino.open("w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(produtos)


def main():
    parser = argparse.ArgumentParser(description="Coleta preços públicos da Loja Castor.")
    parser.add_argument("--url", default=BASE_URL, help="URL da categoria autorizada para coleta")
    parser.add_argument("--paginas", type=int, default=3, help="Número máximo de páginas (padrão: 3)")
    parser.add_argument("--intervalo", type=float, default=3.0, help="Pausa entre páginas em segundos")
    parser.add_argument("--saida", default=str(OUTPUT), help="Caminho do CSV de saída")
    args = parser.parse_args()

    if args.paginas < 1 or args.paginas > 5:
        parser.error("Por segurança, --paginas deve ficar entre 1 e 5.")
    if args.intervalo < 2:
        parser.error("Use intervalo de pelo menos 2 segundos.")

    produtos = coletar(args.url, args.paginas, args.intervalo)
    if produtos:
        salvar_csv(produtos, Path(args.saida))
        print(f"\nColeta concluída: {len(produtos)} produtos.")
        print(f"Arquivo salvo em: {args.saida}")
    else:
        print("\nNenhum produto foi salvo. Revise as permissões e a estrutura HTML.")


if __name__ == "__main__":
    main()
