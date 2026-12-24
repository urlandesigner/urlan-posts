# Capas variadas (teste de 24/12/2026, aguardando aprovação do Urlan)
Estrutura fixa, fundo livre. Gerar: `python3 capa.py [nome]`. Fundos: Higgsfield nano_banana_pro, 2 créditos cada.
- freelancer: job ec1d6003-22c0-4223-8000-e9b4a8e80222 (xícara de baixo removida por retoque)
- viagem: job 3f5ccd87-9dc6-4b89-b588-cf92d132d8b0
- agentes: job cea006ae-894f-4c3d-8218-15f19dfe624b
- referencias: job 447a78e0-6b23-4e26-aa9e-722eea16b04f
- repos-4: job e95a3941-5746-4db3-a2a2-1fd765a5d2d1

## v2 (24/12/2026)
`python3 capa.py --v2`: título 176px peso 640 (era 210px/800), manuscrito 72px, mais textura. Mesmos fundos. Originais mantidas nesta pasta a pedido do Urlan; não apagar.

## v3 (24/12/2026): imagens novas, texto da primeira versão
`python3 capa.py v3/<nome>`. Urlan prefere o texto original (210px/800), não o da v2. Fundos: 2 créditos cada.
- papagaio 7d0b259a-f201-4179-aa9c-edb5aaa00c01, astronauta 41352fa9-c778-4cf8-a4fb-668e75d99d08, olho 092211ef-4a61-444d-99c5-8a426db7473a, busto d07222e1-2ab8-4c3e-9966-ac2b7ff86540, tinta 93cc3b1d-ec62-40fd-acdc-9bba926286e0

## v4 (24/12/2026): imagem sempre tratada
Correção do Urlan: a referência (@craftwork.design) quase nunca usa foto crua. A identidade vem do tratamento (cor irreal, pontilhado, pixel, letras, grão, luz borrada).
`python3 efeitos.py` gera os fundos; `python3 capa.py v4/<nome>` monta a capa. Sem custo de crédito, parte dos fundos das versões anteriores.

## v5 (24/12/2026): cenas e efeito localizado
Padrões da referência vistos de perto: cor por elemento (não um filtro só), efeito só em parte da imagem, contorno colorido com preto puro, forma abstrata com textura, interface como imagem. Não copiar composição de capa deles.
`python3 cenas.py` (nuvens, mar, couro, escritorio) e `python3 interface.py`; depois `python3 capa.py v5/<nome>`.
Só `bruto-escritorio.png` é gerado (job 7502ca54-cae3-4db2-bfb6-9ab329a2a181, 2 créditos); o resto é código.

## v6 (24/12/2026): sem imagem, a pedido do Urlan
Só cor, forma, degradê e textura (a referência faz isso em várias capas). Sem crédito.
`python3 abstratas.py` (barras, aneis, bolas, aura, relevo, arcos) e `python3 capa.py v6/<nome>`.
