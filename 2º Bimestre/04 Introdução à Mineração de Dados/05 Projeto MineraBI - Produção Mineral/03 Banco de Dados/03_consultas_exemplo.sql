-- =====================================================================
-- MineraBI | Consultas de exemplo (DML - validação do modelo físico)
-- =====================================================================

-- 1) Valor total comercializado (venda) por classe de substância, no último ano disponível
SELECT c.nome_classe,
       ROUND(SUM(p.valor_venda_rs), 2) AS valor_total_venda_rs
FROM producao_mineral p
JOIN substancia_mineral s ON s.id_substancia = p.id_substancia
JOIN classe_substancia  c ON c.id_classe     = s.id_classe
WHERE p.ano_base = (SELECT MAX(ano_base) FROM producao_mineral)
GROUP BY c.nome_classe
ORDER BY valor_total_venda_rs DESC;

-- 2) Top 5 estados produtores de minério ROM (toneladas), somando toda a série histórica
SELECT e.nome_estado, e.regiao,
       ROUND(SUM(p.qtd_producao_rom_t), 2) AS producao_total_t
FROM producao_mineral p
JOIN estado e ON e.uf_estado = p.uf_estado
GROUP BY e.nome_estado, e.regiao
ORDER BY producao_total_t DESC
LIMIT 5;

-- 3) Evolução anual do valor de venda do Ouro
SELECT p.ano_base, ROUND(SUM(p.valor_venda_rs), 2) AS valor_venda_rs
FROM producao_mineral p
JOIN substancia_mineral s ON s.id_substancia = p.id_substancia
WHERE s.nome_substancia = 'Ouro'
GROUP BY p.ano_base
ORDER BY p.ano_base;

-- 4) Percentual do minério ROM que é efetivamente vendido, por substância (indicador de negócio)
SELECT s.nome_substancia,
       ROUND(100.0 * SUM(p.qtd_venda_t) / NULLIF(SUM(p.qtd_producao_rom_t),0), 2) AS pct_vendido
FROM producao_mineral p
JOIN substancia_mineral s ON s.id_substancia = p.id_substancia
GROUP BY s.nome_substancia
HAVING SUM(p.qtd_producao_rom_t) > 0
ORDER BY pct_vendido DESC
LIMIT 10;
