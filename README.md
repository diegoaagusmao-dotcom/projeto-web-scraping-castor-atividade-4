# Web Scraping - Loja Castor

Projeto acadêmico em Python para coletar nome e preços de produtos da categoria
Colchões da Loja Castor e salvar os resultados em CSV.

## Fonte
https://lojacastor.com.br/colchoes

## Requisitos
- Python 3.10 ou superior
- Acesso à internet
- Permissão para acessar as páginas conforme termos do site e `robots.txt`

## Instalação
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

## Execução
Na pasta raiz:
```bash
python scraper.py
```
Por padrão, o script tenta no máximo 3 páginas, com intervalo de 3 segundos.
É possível alterar os parâmetros:
```bash
python scraper.py --paginas 2 --intervalo 4 --saida dados/meus_produtos.csv
```

O CSV contém nome, preço original, preço promocional identificado, URL do produto,
página de origem e data/hora UTC da coleta.

## Observações importantes
- Antes da execução, verifique `https://lojacastor.com.br/robots.txt`, os termos de uso
  e eventuais restrições da loja. Se a coleta não for permitida, não execute.
- O site pode alterar o HTML ou carregar informações por JavaScript. Se nenhum
  produto for identificado, revise os seletores em `extrair_produtos()`.
- O script não contorna CAPTCHA, login, bloqueios ou mecanismos de proteção.
- Preços variam por data, estoque, região e forma de pagamento. O CSV é apenas
  um registro pontual, não uma garantia comercial.
- Substitua o e-mail ilustrativo no User-Agent por um contato válido antes de usar.

## Publicação no GitHub
Crie um repositório público, por exemplo `projeto-web-scraping-castor`, e envie
os arquivos deste projeto. Não publique dados pessoais, cookies, tokens ou credenciais.
