"""Carga de demonstração. Os triggers de total continuam ligados."""

import itertools
import random
from datetime import date, timedelta

LOJAS = [
    (1, "Duda e Jay Casa Forte", "Recife", "PE", "Helena Duarte"),
    (2, "Duda e Jay Olinda", "Olinda", "PE", "Caio Lins"),
    (3, "Duda e Jay Boa Viagem", "Recife", "PE", "Marina Costa"),
    (4, "Duda e Jay Tambaú", "João Pessoa", "PB", "Paulo Ribeiro"),
    (5, "Duda e Jay Manaíra", "João Pessoa", "PB", "Lívia Martins"),
    (6, "Duda e Jay Caruaru", "Caruaru", "PE", "André Pacheco"),
]

FORNECEDORES = [
    (1, "Sítio da Serra"),
    (2, "Flores do Vale"),
    (3, "Estufa Boa Viagem"),
    (4, "Ateliê do Vaso"),
]

CATEGORIAS = [
    (1, "Buquês"),
    (2, "Plantas"),
    (3, "Vasos"),
    (4, "Folhagens"),
    (5, "Flores secas"),
    (6, "Presentes"),
    (7, "Orquídeas"),
]

# id, codigo, nome, fornecedor, categoria, especie, preco, custo, ano, peso de venda
PRODUTOS = [
    (1, "FL-001", "Buquê de tulipas", 1, 1, "Tulipa", 64.90, 28.00, 2024, 40),
    (2, "FL-002", "Buquê de rosas", 2, 1, "Rosa", 49.90, 22.00, 2024, 3),
    (3, "FL-003", "Orquídea phalaenopsis", 1, 7, "Phalaenopsis", 89.00, 36.00, 2023, 32),
    (4, "FL-004", "Buquê do campo", 3, 1, "Mistura", 42.00, 18.00, 2022, 2),
    (5, "FL-005", "Vaso de suculenta", 3, 2, "Echeveria", 36.00, 15.00, 2024, 4),
    (6, "FL-006", "Kit de folhagens", 2, 4, "Philodendron", 72.00, 30.00, 2023, 3),
    (7, "FL-007", "Ramalhete seco", 2, 5, "Lavanda", 32.00, 12.00, 2022, 2),
    (8, "FL-008", "Arranjo de mesa", 1, 1, "Lírio", 54.00, 22.00, 2024, 26),
    (9, "FL-009", "Costela-de-adão", 3, 2, "Monstera", 96.00, 40.00, 2021, 5),
    (10, "FL-010", "Buquê de lírios", 1, 1, "Lírio", 45.00, 19.00, 2024, 3),
    (11, "FL-011", "Vaso de vidro fino", 4, 3, "Vidro", 39.90, 58.00, 2025, 8),
    (12, "FL-012", "Terrário pequeno", 4, 6, "Suculenta", 38.00, 16.00, 2023, 3),
    (13, "FL-013", "Cesta de girassóis", 2, 1, "Girassol", 68.00, 27.00, 2024, 2),
    (14, "FL-014", "Orquídea cattleya", 1, 7, "Cattleya", 110.00, 46.00, 2022, 2),
    (15, "FL-015", "Mudinha de lavanda", 3, 2, "Lavanda", 34.00, 14.00, 2023, 2),
    (16, "FL-016", "Cachepô de cerâmica", 4, 3, "Cerâmica", 80.00, 33.00, 2021, 2),
]

FUNCIONARIOS = [
    (1, "Rita Melo", 1, "Florista"),
    (2, "Caio Lins", 2, "Gerente"),
    (3, "Marina Costa", 3, "Gerente"),
    (4, "Paulo Ribeiro", 4, "Florista"),
    (5, "Lívia Martins", 5, "Gerente"),
    (6, "André Pacheco", 6, "Gerente"),
    (7, "Davi Nunes", 1, "Caixa"),
    (8, "Sofia Klein", 3, "Florista"),
]

# id, nome, email, cidade, uf, telefone, versao, atualizado_em
CLIENTES = [
    (1, "Lia Monteiro", "lia.monteiro@dudaejay.example", "Olinda", "PE", "(81) 98801-1001", 3, "2025-11-01"),
    (2, "Bruno Lima", "bruno.lima@dudaejay.example", "Recife", "PE", "(81) 98802-2002", 2, "2025-03-01"),
    (3, "Clara Nunes", None, "Recife", "PE", "(81) 98803-3003", 1, "2023-01-01"),
    (4, "Diego Alves", "diego.alves@dudaejay.example", "João Pessoa", "PB", "(83) 98804-4004", 1, "2023-01-01"),
    (5, "Elena Prado", "elena.prado@dudaejay.example", "Caruaru", "PE", "(81) 98805-5005", 1, "2023-01-01"),
    (6, "Fabio Torres", None, "Olinda", "PE", "(81) 98806-6006", 1, "2023-01-01"),
    (7, "Helena Dias", "helena.dias@dudaejay.example", "Recife", "PE", "(81) 98807-7007", 1, "2023-01-01"),
    (8, "Igor Santos", "igor.santos@dudaejay.example", "Olinda", "PE", "(81) 98808-8008", 1, "2023-01-01"),
    (9, "Júlia Ferraz", "julia.ferraz@dudaejay.example", "João Pessoa", "PB", "(83) 98809-9009", 1, "2023-01-01"),
    (10, "Marcos Pires", "marcos.pires@dudaejay.example", "Caruaru", "PE", "(81) 98810-1010", 1, "2023-01-01"),
    (11, "Nina Rocha", "nina.rocha@dudaejay.example", "Recife", "PE", "(81) 98811-1111", 1, "2023-01-01"),
    (12, "Otávio Cruz", "otavio.cruz@dudaejay.example", "João Pessoa", "PB", "(83) 98812-1212", 1, "2023-01-01"),
]

# Histórico anterior à cidade atual. valido_ate é exclusivo.
VERSOES = [
    (1, "Lia Monteiro", "lia.monteiro@dudaejay.example", "Recife", "PE", "(81) 98801-1001", 1, "2023-01-01", "2024-08-01"),
    (1, "Lia Monteiro", "lia.monteiro@dudaejay.example", "João Pessoa", "PB", "(81) 98801-1001", 2, "2024-08-01", "2025-11-01"),
    (2, "Bruno Lima", "bruno.lima@dudaejay.example", "Caruaru", "PE", "(81) 98802-2002", 1, "2023-01-01", "2025-03-01"),
]

# cliente, data, loja, funcionario, status, pagar, itens (produto, qtd, desconto)
PEDIDOS_FIXOS = [
    (1, "2024-03-15", 1, 1, "FATURADO", True, [(1, 2, 0), (5, 1, 0)]),
    (1, "2025-02-10", 1, 7, "FATURADO", True, [(3, 1, 0.10), (8, 2, 0)]),
    (1, "2026-01-20", 2, 2, "FATURADO", True, [(1, 1, 0), (10, 1, 0)]),
    (2, "2024-06-01", 1, 1, "FATURADO", True, [(8, 1, 0), (12, 1, 0)]),
    (2, "2025-09-12", 1, 7, "FATURADO", True, [(3, 2, 0)]),
    (4, "2025-05-05", 4, 4, "FATURADO", False, [(14, 1, 0.50), (11, 1, 0)]),
    (5, "2026-11-20", 5, 5, "ABERTO", False, [(2, 1, 0)]),
    (7, "2024-07-18", 3, 3, "ABERTO", False, [(5, 1, 0)]),
    (6, "2024-04-02", 6, 6, "CANCELADO", False, [(7, 1, 0)]),
]

FUNCIONARIOS_DA_LOJA = {
    1: [1, 7],
    2: [2],
    3: [3, 8],
    4: [4],
    5: [5],
    6: [6],
}

PRECOS = {produto[0]: produto[6] for produto in PRODUTOS}


def popular(conn):
    for linha in LOJAS:
        conn.execute(
            "INSERT INTO loja (id, nome, cidade, uf, gerente) VALUES (?, ?, ?, ?, ?)",
            linha,
        )
    for linha in FORNECEDORES:
        conn.execute("INSERT INTO fornecedor (id, nome) VALUES (?, ?)", linha)
    for linha in CATEGORIAS:
        conn.execute("INSERT INTO categoria (id, nome) VALUES (?, ?)", linha)
    for produto in PRODUTOS:
        conn.execute(
            """
            INSERT INTO produto (
              id, codigo, nome, id_fornecedor, id_categoria, especie, preco_tabela, custo, ano
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            produto[:9],
        )
    for linha in FUNCIONARIOS:
        conn.execute(
            "INSERT INTO funcionario (id, nome, id_loja, cargo) VALUES (?, ?, ?, ?)",
            linha,
        )
    for linha in CLIENTES:
        conn.execute(
            """
            INSERT INTO cliente (
              id, nome, email, cidade, uf, telefone, versao, atualizado_em
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            linha,
        )
    for linha in VERSOES:
        conn.execute(
            """
            INSERT INTO cliente_versao (
              id_cliente, nome, email, cidade, uf, telefone, versao, valido_de, valido_ate
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            linha,
        )

    formas = itertools.cycle(["Pix", "Cartão", "Dinheiro"])
    for pedido in PEDIDOS_FIXOS:
        _pedido(conn, *pedido, formas)

    rng = random.Random(42)
    inicio = date(2024, 2, 1)
    span = (date(2026, 11, 15) - inicio).days
    ids = [produto[0] for produto in PRODUTOS]
    pesos = [produto[9] for produto in PRODUTOS]
    for _ in range(24):
        dia = inicio + timedelta(days=rng.randrange(span + 1))
        sorte = rng.random()
        if sorte < 0.14:
            status = "ABERTO"
        elif sorte < 0.20:
            status = "CANCELADO"
        else:
            status = "FATURADO"
        loja = rng.randint(1, 6)
        funcionario = rng.choice(FUNCIONARIOS_DA_LOJA[loja])
        cliente = rng.choice(list(range(3, 13)))
        itens = []
        usados = set()
        for _item in range(rng.randint(1, 3)):
            produto = rng.choices(ids, weights=pesos, k=1)[0]
            if produto in usados:
                continue
            usados.add(produto)
            desconto = 0.10 if rng.random() < 0.22 else 0
            itens.append((produto, rng.randint(1, 3), desconto))
        if not itens:
            itens.append((1, 1, 0))
        _pedido(
            conn,
            cliente,
            dia.isoformat(),
            loja,
            funcionario,
            status,
            status == "FATURADO",
            itens,
            formas,
        )


def _pedido(conn, cliente, data, loja, funcionario, status, pagar, itens, formas):
    cur = conn.execute(
        """
        INSERT INTO pedido (
          id_cliente, id_loja, id_funcionario, data_pedido, status, numero_nota
        ) VALUES (?, ?, ?, ?, ?, NULL)
        """,
        (cliente, loja, funcionario, data, status),
    )
    pedido_id = cur.lastrowid
    for produto_id, quantidade, desconto in itens:
        conn.execute(
            """
            INSERT INTO item_pedido (
              id_pedido, id_produto, quantidade, preco_unitario, desconto
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (pedido_id, produto_id, quantidade, PRECOS[produto_id], desconto),
        )
    if status != "FATURADO":
        return
    conn.execute(
        "UPDATE pedido SET numero_nota = ? WHERE id = ?",
        (f"NF-{data[:4]}-{pedido_id:04d}", pedido_id),
    )
    if not pagar:
        return
    total = conn.execute(
        "SELECT valor_total FROM pedido WHERE id = ?", (pedido_id,)
    ).fetchone()[0]
    conn.execute(
        """
        INSERT INTO pagamento (id_pedido, forma, valor, data_pagamento)
        VALUES (?, ?, ?, ?)
        """,
        (pedido_id, next(formas), total, data),
    )
