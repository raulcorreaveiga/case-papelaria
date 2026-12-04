# Case · Pipeline de Dados prontos para Visualização

![Arquitetura do pipeline de BI, da origem SQL aos indicadores](arquitetura.png)

## Do fluxo de produção à demonstração

O fluxo em produção parte do SQL Server e organiza a entrega de dados analíticos em camadas. A figura mostra a arquitetura e aplicações de negócio dos indicadores. Aqui você pode reproduzir um recorte desse fluxo em uma papelaria fictícia e conferir a receita de quatro pedidos, item a item.

| Etapa | O que observar ao executar |
| --- | --- |
| Streamlit | O botão dispara uma execução completa e exibe o andamento. |
| Bronze | Os seis registros do CSV entram no SQLite como texto, com os valores de origem. |
| Silver | O SQL normaliza nomes, define tipos e separa itens, produtos e categorias. Chaves e restrições validam os vínculos. |
| Gold | As três tabelas tratadas são copiadas para tabelas de consumo em memória. |
| Views | Uma consulta sobre a Gold calcula unidades e receita por categoria para a interface. |

O exemplo usa um banco SQLite novo a cada execução. Todos os dados são sintéticos.

## Modelo dimensional

| Tabela | O que representa uma linha | Chave |
| --- | --- | --- |
| item | Um produto vendido em um pedido, com quantidade e preço praticado | id |
| produto | Um produto do catálogo fictício | nome |
| categoria | Uma categoria de produto | nome |

O esquema em floco de neve liga cada item ao produto e cada produto à categoria. Os nomes são identificadores únicos neste catálogo pequeno. O pedido pode aparecer em várias linhas. O preço fica no item para preservar o valor praticado em cada venda.

## Como executar

Use Python 3.12 e abra um terminal na pasta extraída do ZIP, ou clone o repositório:

```sh
git clone https://github.com/raulcorreaveiga/case-papelaria.git
cd case-papelaria
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Abra o endereço local exibido no terminal e clique em **Executar pipeline**. Para reproduzir somente o processamento no terminal, execute `python executar.py` com a biblioteca padrão.

Os arquivos principais são [a entrada bruta](vendas.csv), [o orquestrador](executar.py), [a modelagem Silver](modelo.sql) e [a consulta dos indicadores](indicadores.sql).

## Resultado esperado

| Categoria | Unidades | Receita |
| --- | ---: | ---: |
| Papel | 6 | R$ 60,00 |
| Escrita | 6 | R$ 30,00 |

As duas categorias empataram em volume. Papel gerou dois terços da receita porque o preço médio por unidade foi R$ 10,00, contra R$ 5,00 em Escrita. A consulta multiplica quantidade pelo preço em centavos antes de somar, mantendo o cálculo monetário inteiro.

## Experimento

Em uma cópia do CSV, altere a quantidade do item 1 de 2 para 3 e execute novamente. Papel passa a 7 unidades e R$ 75,00. O resultado de Escrita permanece em 6 unidades e R$ 30,00.

## Referência de apresentação

A organização do estudo em problema, arquitetura, modelagem e reprodução segue o [case de lakehouse de Patrick Verol](https://github.com/patrickverol/datalakehouse-snowflake-databricks).

