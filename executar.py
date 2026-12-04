"""Reproduz o case em um banco SQLite em memória."""
import csv
import sqlite3
from pathlib import Path

pasta = Path(__file__).resolve().parent
def executar(banco, informar=print):
    informar("Bronze · leitura dos registros brutos")
    banco.execute("PRAGMA foreign_keys = ON")
    banco.execute(
        "CREATE TABLE bronze (item TEXT, pedido TEXT, produto TEXT, categoria TEXT,"
        " quantidade TEXT, preco_centavos TEXT)"
    )
    with (pasta / "vendas.csv").open(encoding="utf-8", newline="") as arquivo:
        linhas = csv.reader(arquivo)
        cabecalho = next(linhas)
        esperado = [coluna[1] for coluna in banco.execute("PRAGMA table_info(bronze)")]
        if cabecalho != esperado:
            raise ValueError("Confira as colunas de vendas.csv")
        banco.executemany("INSERT INTO bronze VALUES (?, ?, ?, ?, ?, ?)", linhas)
    informar("Silver · normalização e validação das chaves")
    banco.executescript((pasta / "modelo.sql").read_text(encoding="utf-8"))
    informar("Gold · publicação das tabelas")
    for tabela in ("item", "produto", "categoria"):
        banco.execute(f"CREATE TABLE gold_{tabela} AS SELECT * FROM {tabela}")
    informar("Views · receita por categoria")
    banco.executescript((pasta / "indicadores.sql").read_text(encoding="utf-8"))
    return banco.execute(
        "SELECT * FROM vw_receita ORDER BY receita_centavos DESC, categoria"
    ).fetchall()


if __name__ == "__main__":
    with sqlite3.connect(":memory:") as banco:
        for categoria, unidades, centavos in executar(banco):
            print(f"{categoria}: {unidades} unidades | R$ {centavos // 100},{centavos % 100:02d}")
