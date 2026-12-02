# Atividades Bororo

Atividades para crianças com o **alfabeto Bororo** (17 letras: a b c d e g i j k m n o p r t u w),
feitas para o site da Plataforma Boe Eno Moto e preparadas para virar ebook e, depois, livro infantil impresso.

Abra `index.html` no navegador (não precisa de servidor nem de internet).

## As atividades

| Página | O que a criança faz |
|---|---|
| `so-vogais.html` | Vê a imagem de um objeto ou animal e escolhe, entre três, a palavra escrita **só com as vogais** (a, e, i, o, u). Ex.: `_o_i` = pori (pote). |
| `so-consoantes.html` | Vê a imagem e escolhe a palavra escrita **só com as consoantes** (b c d g j k m n p r t w). Ex.: `p_r_` = pori. |

- Dois temas em cada atividade: **Objetos** (12 objetos Bororo do dia a dia) e **Animais** (17 animais da Fauna Bororo). O tema pode ir no endereço: `so-vogais.html?tema=animais`.
- Rodadas de 8 perguntas; depois do acerto aparece a palavra inteira, o português e, quando há gravação, o botão 🔊.
- As três opções nunca têm a mesma máscara (ex.: *buke* e *baku* são ambas `b_k_` e não aparecem juntas).
- **Imprimir ficha**: gera uma folha A4 (nome, escola, data; 8 itens para circular e escrever) e a folha do gabarito. A ficha sai sempre igual para o mesmo tema, para o professor poder copiar.

## Arquivos

- `dados.js` — vocabulário único das atividades (palavra, português, imagem, crédito, áudio).
- `jogo.js` — o jogo e a ficha impressa (o mesmo arquivo serve às duas atividades).
- `atividades.css` — cores da Plataforma Boe Eno Moto (argila branca, carvão, urucum, pena amarela).
- `img/objetos/*.svg` — desenhos **provisórios**, no estilo de aquarela das atividades do Alfabeto Terena; refeitos com `python3 scripts/desenhar_objetos.py`.
- `img/animais/*.jpg` — fotos da Fauna Bororo (as mesmas do site Boe Eno Moto), com autor e licença abaixo.
- `audio/*.webm` — gravações do dicionário Boe Eno Moto (aria, beto, baku, kaibori, jugo, enokuri).

## Fontes e cuidado para não misturar os povos

Todas as palavras e todos os objetos são **Bororo (Boe)**. Cada objeto foi conferido no dicionário e na
Enciclopédia Bororo da Plataforma Boe Eno Moto (`plataformasindigenas/boeenomoto`):

| Objeto | Onde está atestado |
|---|---|
| baiga (boeiga) — arco | dicionário; Enciclopédia, verbetes *Adugo ika* e *Akirio ika* ("arco dos Bororo") |
| tugo — flecha | dicionário; Enciclopédia (17 verbetes) |
| kodorabo — cesto redondo | dicionário ("cesto redondo, feito de broto de babaçu") |
| beto — esteira | dicionário; Enciclopédia, *Boe ekudawu* (esteira lisa, sem desenhos) |
| aria — panela de barro | Enciclopédia, *Aria* e *Boe eke* (utensílios de cozinha) |
| pori — pote de barro | Enciclopédia, *Boe eke* ("pote para conservar água") |
| kaibori — mão de pilão | Enciclopédia, *Boe eke* ("kaia: pilão com respectiva kaibori") |
| micira — peneira | Enciclopédia, *Boe eke* ("peneira de nervuras de folíolos de palmeiras") |
| baku — bandeja trançada, abano | Enciclopédia, *Boe eke* e *Akigu enado* |
| kuiara — espátula de madeira | Enciclopédia, *Boe eke* |
| puduga — pente | Enciclopédia, *Aga* ("penteiam-se com o puduga") |
| buke — rede de pescar | dicionário; Enciclopédia, *Apuie eceba* ("tipo de buke, rede") |

**Retirados depois da conferência:** *taraiga* (remo) — a Enciclopédia diz que os Bororo não usavam canoa;
*toriga* (faca), *paro* (machado) e *buodo* (anzol) — os desenhos mostravam ferramentas de metal, de fora
(a Enciclopédia descreve a faca tradicional como lasca de quartzo); *kodo* — o dicionário diz "cesto, esteira",
mas a Enciclopédia descreve *kodo* como esteira de babaçu, e por isso o cesto ficou com *kodorabo*.

Seguindo o `CULTURA.md` do Boe Eno Moto, ficaram de fora enfeites de penas, pinturas de clã, objetos rituais e
funerários (ex.: *aroe jaro*). O arco, as flechas e a esteira foram desenhados lisos, sem enfeites nem
desenhos de clã (os enfeites de arco e os distintivos das flechas pertencem a clãs).

**Do Alfabeto Terena veio só a técnica de desenho** (papel creme, aquarela, contorno marrom, 1200 × 900).
Nenhum objeto, padrão (ex.: o losango Terena), cor ou palavra Terena foi usado nestas atividades.

- **Animais:** este repositório (`fauna.csv`) e `boeenomoto/data/fauna.yaml` (fotos e créditos).

## Vocabulário

### Objetos

| Bororo | Português | Imagem | Áudio |
|---|---|---|---|
| baiga | arco | desenho provisório | — |
| tugo | flecha | desenho provisório | — |
| kodorabo | cesto redondo | desenho provisório | — |
| beto | esteira | desenho provisório | sim |
| aria | panela grande de barro | desenho provisório | sim |
| pori | pote de barro | desenho provisório | — |
| kaibori | mão de pilão | desenho provisório | sim |
| micira | peneira | desenho provisório | — |
| puduga | pente | desenho provisório | — |
| buke | rede de pescar | desenho provisório | — |
| baku | bandeja trançada, abano | desenho provisório | sim |
| kuiara | espátula de madeira | desenho provisório | — |

### Animais

| Bororo | Português | Imagem | Áudio |
|---|---|---|---|
| adugo | Onça pintada | © Charles J. Sharp, CC BY-SA 4.0, via Wikimedia Commons | — |
| ki | Anta | © Bernard DUPONT from FRANCE, CC BY-SA 2.0, via Wikimedia Commons | — |
| jui | Caititu | © Chrumps, CC BY-SA 3.0, via Wikimedia Commons | — |
| jugo | Queixada | © Ana_Cotta, CC BY 2.0, via Wikimedia Commons | sim |
| akiwa | Capivara | © Clodomiro Esteves Junior, CC BY-SA 4.0, via Wikimedia Commons | — |
| aka | Gambá | © Alex Popovkin, Bahia, Brazil, CC BY 2.0, via Wikimedia Commons | — |
| okwa | Graxaim-do-mato | © Jan Ebr & Ivana Ebrová, CC BY 4.0, via Wikimedia Commons | — |
| atubo | Cariacu | © Raul654., CC BY-SA 3.0, via Wikimedia Commons | — |
| iwe | Ouriço | © Eric Kilby from Somerville, MA, USA, CC BY-SA 2.0, via Wikimedia Commons | — |
| kudobo | Quati | © Liz Roy, CC BY-SA 3.0, via Wikimedia Commons | — |
| buke | Tamanduá-bandeira | © Malene Thyssen, CC BY-SA 3.0, via Wikimedia Commons | — |
| enokuri | Tatu-bola | © Ltshears (derivative work: MAURILBERT), CC BY-SA 3.0, via Wikimedia Commons | sim |
| jerigigi | Jabuti | © Mike Brady, CC BY 4.0, via Wikimedia Commons | — |
| uwai | Jacaré | © Lea Maimone, CC BY-SA 2.0, via Wikimedia Commons | — |
| pari | Ema | © Rufus46, CC BY-SA 3.0, via Wikimedia Commons | — |
| kudoro | Arara-azul-grande | © Leonardo Ramos, CC BY-SA 4.0, via Wikimedia Commons | — |
| mea | Cutía | © Charles J. Sharp, CC BY-SA 4.0, via Wikimedia Commons | — |

As fotos CC BY-SA podem ser usadas no site e no livro impresso, citando o autor e a licença (já citados na ficha impressa).

## Pendências antes do ebook e do livro impresso

- Conferir as grafias com professoras e professores Boe (o alfabeto segue o dicionário, com **c**; o ABCDário da SIL escreve **č**).
- *beto*: a Enciclopédia diz que a esteira lisa é "primacial" de um clã (Iwagududoge); confirmar com a comunidade se pode ficar numa atividade para todas as crianças.
- Confirmar *baiga* × *boeiga* (arco) e *micira* × *kimicira* (peneira).
- *buke* quer dizer "rede de pescar" (objetos) e também "tamanduá-bandeira" (animais) — bom assunto para a aula, mas confirmar.
- Os nomes da Fauna às vezes usam **y** (ex.: *Kurirewyge*), letra que não está no alfabeto do dicionário; as palavras escolhidas aqui não têm *y*.
- Trocar os desenhos provisórios por desenhos ou fotos feitos nas aldeias, com autorização.
- Gravar os áudios que faltam (com consentimento).
- Livro impresso: definir formato e gráfica; a ficha A4 já serve de base para as páginas.
