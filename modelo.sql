CREATE TABLE categoria (nome TEXT PRIMARY KEY);
CREATE TABLE produto (nome TEXT PRIMARY KEY, categoria TEXT NOT NULL REFERENCES categoria(nome));
CREATE TABLE item (
    id INTEGER PRIMARY KEY, pedido TEXT NOT NULL, produto TEXT NOT NULL REFERENCES produto(nome),
    quantidade INTEGER NOT NULL CHECK (quantidade > 0),
    preco_centavos INTEGER NOT NULL CHECK (preco_centavos >= 0)
);
INSERT INTO categoria SELECT DISTINCT trim(categoria) FROM bronze;
INSERT INTO produto SELECT DISTINCT trim(produto), trim(categoria) FROM bronze;
INSERT INTO item SELECT item, pedido, trim(produto), quantidade, preco_centavos FROM bronze;
