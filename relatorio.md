# Relatório – Aplicação de Web Scraping na Loja Castor

## 1. Introdução
Este trabalho apresenta o desenvolvimento de uma aplicação em Python para
coletar informações públicas de produtos da categoria Colchões do e-commerce
Loja Castor. O objetivo é demonstrar o uso de requisições HTTP, análise de HTML,
extração de informações e armazenamento em CSV.

## 2. Fonte dos dados
Endereço selecionado: https://lojacastor.com.br/colchoes

A página foi escolhida por apresentar uma listagem de colchões com nome,
preço anunciado e preço promocional no Pix, além de paginação. Na inspeção
realizada em 26/11/2026, a página indicava 12 produtos por página e 619 produtos
na categoria. A quantidade e os preços podem mudar com o tempo.

## 3. Análise da estrutura HTML
A inspeção do conteúdo disponibilizado pelo navegador identificou uma listagem
de produtos. Cada item apresenta um link com o nome do produto, valores em reais
e, em diversos casos, preço no Pix e parcelamento. A navegação apresenta links
para páginas seguintes.

O projeto utiliza seletores comuns em lojas baseadas em Magento:
- `li.product-item` ou `.product-item`: contêiner do produto;
- `.product-item-link`: nome e endereço do produto;
- `.price-box .price`, `.special-price .price` e `.old-price .price`:
  possíveis elementos de preço.

Esses seletores são hipóteses técnicas compatíveis com o padrão observado na
página, mas devem ser conferidos no HTML efetivamente recebido pelo `requests`.
O tema da loja pode alterar classes e atributos. Por isso, o código inclui
alternativas e informa quando nenhum produto é encontrado.

## 4. Tecnologias utilizadas
- Python: linguagem de programação;
- Requests: envio de requisições HTTP;
- BeautifulSoup: leitura e navegação pela estrutura HTML;
- CSV: armazenamento tabular dos dados extraídos.

## 5. Desenvolvimento e funcionamento
O script realiza as seguintes etapas:
1. Define a URL da categoria e configura um cabeçalho HTTP identificando a coleta.
2. Faz uma requisição GET para cada página, respeitando um intervalo mínimo.
3. Analisa o HTML com BeautifulSoup.
4. Localiza os contêineres dos produtos e extrai nome, preços e links.
5. Converte os valores monetários brasileiros para números decimais.
6. Elimina produtos repetidos pelo endereço individual.
7. Registra a data/hora da coleta e salva os dados em `dados/produtos_castor.csv`.

O número máximo padrão é de três páginas para limitar o volume de requisições.
O limite pode ser alterado, respeitando as regras de uso do site.

## 6. Resultados
A inspeção da página em 26/11/2026 mostrou a indicação de 12 produtos na
primeira página e 619 produtos na categoria. Entre os campos visíveis estavam
nome do produto, preço anunciado, preço no Pix e preço parcelado.

**Importante:** esses números descrevem a inspeção da página no navegador, não
uma execução comprovada do script. A quantidade efetivamente coletada deve ser
preenchida após executar `python scraper.py` e conferir o CSV gerado.

Após a execução, registrar aqui:
- Data e horário da coleta: ____________________
- Quantidade de páginas consultadas: ____________________
- Quantidade de produtos gravados no CSV: ____________________
- Nome do arquivo gerado: `dados/produtos_castor.csv`

## 7. Possíveis desafios
- Mudanças no HTML e nos nomes das classes CSS;
- Conteúdo carregado dinamicamente por JavaScript;
- Bloqueios temporários ou limites de requisições;
- Diferença entre preço original, promocional e preço condicionado ao Pix;
- Produtos repetidos em páginas diferentes.

Como solução, o script possui seletores alternativos, tratamento de falhas,
deduplicação e intervalo entre requisições. Ele não tenta contornar mecanismos
de proteção do site.

## 8. Cuidados éticos
A coleta deve respeitar os termos de uso, o arquivo `robots.txt` e as políticas
do site. Devem ser coletados somente dados públicos necessários à atividade,
sem tentar acessar áreas restritas, dados pessoais ou informações protegidas.
A frequência deve ser baixa e a coleta interrompida caso o site sinalize
restrições. Os preços devem ser utilizados apenas para fins acadêmicos e
apresentados com a data da coleta.

## 9. Conclusão
A atividade demonstra como Python pode automatizar a obtenção de informações
disponíveis em páginas de e-commerce. O uso de Requests e BeautifulSoup permite
realizar requisições, interpretar HTML e organizar os resultados em CSV. Também
foi possível observar que a manutenção de um scraper depende da estrutura do
site e da adoção de boas práticas éticas.

## 10. Referências
- LOJA CASTOR. Colchões. Disponível em: https://lojacastor.com.br/colchoes.
  Acesso em: 26 nov. 2026.
- PYTHON SOFTWARE FOUNDATION. Python Documentation. Disponível em:
  https://docs.python.org/3/. Acesso em: 26 nov. 2026.
- RICHARDSON, Leonard. Beautiful Soup Documentation. Disponível em:
  https://www.crummy.com/software/BeautifulSoup/bs4/doc/. Acesso em: 26 nov. 2026.
- REITZ, Kenneth. Requests: HTTP for Humans. Disponível em:
  https://requests.readthedocs.io/. Acesso em: 26 nov. 2026.
