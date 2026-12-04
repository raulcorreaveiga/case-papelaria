CREATE VIEW vw_receita AS
SELECT p.categoria, SUM(i.quantidade) AS unidades,
       SUM(i.quantidade * i.preco_centavos) AS receita_centavos
FROM gold_item AS i JOIN gold_produto AS p ON p.nome = i.produto
GROUP BY p.categoria;

