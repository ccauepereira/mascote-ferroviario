# Roteiro da montagem a seco (G3-06d)

Para a impressão de teste (G4). Nada é colado até a última linha da tabela. As folgas são hipóteses até o teste dos cupons.

## Antes
1. Imprima o cupom de cada máquina: `cupom_Ender-3_V3.stl`, `cupom_SPARKX_i7.stl` e `cupom_AD5X.stl`, já na mesa, sem suporte.
2. Passe cada pino (5, 8 e 10 mm) pelos quatro furos da linha dele (0,2 · 0,3 · 0,4 · 0,5 mm). Anote a menor folga em que o pino entra com a mão e não balança.
3. Se as três máquinas não concordarem em 0,4 mm, mude `CLEAR` em `scripts/g3/joints.py` e gere as peças de novo. Só o furo muda, o pino não.
4. Tire rebarba e pé de elefante da boca dos furos. Lixe os pinos só se o cupom pedir.

## Ordem

| # | Junta | Como entra | O que conferir | Ainda não colar |
| ---: | --- | --- | --- | --- |
| 1 | Topo → corpo da base | de cima para baixo | borda nivelada em toda a volta; os quatro furos alinhados | sim |
| 2 | Pinos da base (4) e chuteiras | pinos na base, chuteira de cima | sola assentada no rebaixo, sem balançar | sim |
| 3 | Meião → chuteira, com o pino do tornozelo | de cima | listras niveladas; tornozelo dentro da boca da chuteira | sim |
| 4 | Pino da perna → meião → perna → short | na direção da perna | perna encosta no meião em toda a volta; as duas pernas entram no short ao mesmo tempo | sim: é a junta mais apertada para alinhar |
| 5 | Pino central no short | de cima | pino no prumo, sem tocar o fundo | sim |
| 6 | Fatias 1 → 2 → 3 → 4 | de cima, uma por vez | aba vermelha desce pelo recorte das fatias 2 e 3; sem degrau nas divisas | sim |
| 7 | Punho → fatia 5, com o pino do ombro | na direção do braço | vermelho para cima, branco, preto; sem degrau com a manga | sim |
| 8 | Braço → punho | na direção do braço | mão na altura certa; braço não gira | sim |
| 9 | Fatia 5 → fatia 4 | de cima | divisa branca e vermelha contínua | sim |
| 10 | Olhos → cabeça | pela frente, na direção do olhar | borda da pálpebra encostada | sim |
| 11 | Arcada de cima | pela boca: recuar, subir | encosto local de até 0,15 mm; lixar se marcar | sim |
| 12 | Língua | pela boca | encosta no assoalho e no fundo | sim |
| 13 | Arcada de baixo | pela boca, reta, cerca de 2 mm acima do lugar; recuar e descer | encosto local de até 0,15 mm; não torcer, lixar se marcar | sim |
| 14 | Garganta → cabeça | por baixo | rente ao corte do pescoço | sim |
| 15 | Pino do pescoço → cabeça → fatia 5 | de cima | cabeça assenta na gola em toda a volta e não gira | sim |
| 16 | Plaquinhas do peito e do short | de frente | rente ao rebaixo; estrelas separadas entram com a mesma folga | sim |

## Depois
- Pese cada peça e anote ao lado da estimativa de `reports/g3_geometria.md`.
- Aperte o topo da base com o polegar no meio e entre as nervuras: não pode afundar.
- Incline a base montada até quase tombar e compare com o ângulo do relatório.
- Só então desmonte e cole, na mesma ordem. Pinos: cola só em um dos lados até a peça seguinte assentar.
