# Comparaison cas par cas

## N0 LLM seul → N1 RAG hybride

- Améliorés (16) : D01, D02, D03, D04, D06, D07, D08, D10, D11, D12, D13, D14, D17, D19, D20, M10
- Dégradés (3) : A03, A05, M03
- Inchangés : 21

## N1 RAG hybride → N2 agent

- Améliorés (5) : A01, A03, D15, M04, M09
- Dégradés (9) : D04, D07, D11, D13, D17, D19, D20, M10, N01
- Inchangés : 26

## N2 agent → N3a agent + rerank

- Améliorés (2) : D18, D19
- Dégradés (0) : —
- Inchangés : 38

## N3a agent + rerank → N3b agent + rerank + CRAG

- Améliorés (0) : —
- Dégradés (0) : —
- Inchangés : 40

## N1 RAG hybride → N1 + rerank

- Améliorés (3) : D16, D18, M06
- Dégradés (0) : —
- Inchangés : 37

## N1 + rerank → N1 + rerank + CRAG

- Améliorés (0) : —
- Dégradés (1) : M06
- Inchangés : 39
