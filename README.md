# PreçoCerto Burger

Programa instalável (PWA) de precificação para hamburguerias, adaptável para
celular e PC. Não é PDV: é a ferramenta de custo, preço e margem da loja.

Funcionalidades:

- Onboarding rápido para montar o 1º lanche em minutos.
- Ingredientes e embalagens com aproveitamento, fornecedor e histórico de
  preço; tela "Revisar hoje" com impacto em reais quando um insumo muda.
- Importação de ingredientes do Excel (.xlsx) ou CSV, com revisão antes de
  confirmar.
- Ficha técnica de lanches, combos, preparos/sub-receitas (com rendimento,
  ex.: molho que rende 500 ml) e adicionais.
- Desconto máximo de combo sem furar a meta de margem.
- Canais separados: balcão, WhatsApp/motoboy, iFood Básico, iFood Entrega e
  outro app, com taxa, cupom, campanha, entrega grátis, custo por pedido,
  preço próprio por canal e sobra em reais por canal.
- Custos fixos rateados, impostos, meta de margem geral, por categoria e por
  canal, arredondamento comercial do preço sugerido e semáforo com texto
  (Na meta / Atenção / Abaixo da meta / Prejuízo).
- Custo direto, lucro/sobra, margem, CMV, preço sugerido por canal e ponto de
  equilíbrio.
- Ficha da cozinha para imprimir, só com quantidades e montagem, sem custos.
- Exportação CSV e backup/restauração dos dados.

Os dados ficam salvos localmente no aparelho/navegador (localStorage).

Publicado via GitHub Pages em
https://danymalaguttimika-afk.github.io/precocerto-burger/

Fase 2:

- Perfis locais Dono, Gerente e Cozinha (cozinha sem custo nem preço), com
  PIN opcional por aparelho.
- Sincronização manual local-first entre celular e PC por arquivo, com
  mesclagem pelo registro mais novo. Ainda não há nuvem automática.
- Importação de XML de NF-e com revisão e alerta de variação de preço.
- Entrada assistida por texto e voz, com foto da nota como referência local;
  tudo com revisão antes de salvar e sem serviço externo.
- Simulador "e se subir?" em lote, com confirmação antes de aplicar.
- Engenharia de cardápio/ABC com mix de vendas manual.
- CMV real mensal comparado ao CMV teórico das fichas.
- Estoque leve com quantidade, mínimo, validade, contagem e lista de compras.
