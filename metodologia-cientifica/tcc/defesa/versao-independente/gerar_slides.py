from pathlib import Path
import re

import pymupdf as pdf
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.util import Pt


ROOT = Path(__file__).resolve().parent
script = (ROOT / 'Roteiro.md').read_text(encoding='utf-8')
sections = re.findall(r'^## (\d \| [^\n]+)\n\n(.*?)(?=\n## |\Z)', script, re.M | re.S)
assert len(sections) == 7
deck = Presentation()
W, H = 960, 540
deck.slide_width, deck.slide_height = Pt(W), Pt(H)
deck.core_properties.author = 'Gabriel Rodrigues da Silva'
deck.core_properties.title = 'Causas e estratégias de mitigação de testes intermitentes em integração contínua: uma revisão'
doc = pdf.open()
ink, paper, teal, mute, light, chalk, sun = '122F39', 'F9F8F3', '006F66', '445D63', 'CEE2D9', 'FFFFFF', 'F5BA65'
fontdir = Path('/System/Library/Fonts/Supplemental')
fonts = [pdf.Font(fontfile=str(fontdir / name)) for name in ('Arial.ttf', 'Arial Bold.ttf')]
mono_font = pdf.Font(fontfile=str(fontdir / 'Courier New.ttf'))


def rgb(s):
    return tuple(int(s[i:i+2], 16)/255 for i in (0, 2, 4))


def rect(x, y, w, h, color):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Pt(x), Pt(y), Pt(w), Pt(h))
    s.fill.solid(); s.fill.fore_color.rgb = RGBColor.from_string(color)
    s.line.fill.background(); s.shadow.inherit = False
    page.draw_rect((x, y, x+w, y+h), color=None, fill=rgb(color))


def text(x, y, w, content, sz=20, color=ink, bold=False, *, mono=False):
    font = mono_font if mono else fonts[int(bold)]
    pdf_font = 'CourierNew' if mono else ('ArialB' if bold else 'ArialR')
    assert font.text_length(content, fontsize=sz) <= w, (content, w, font.text_length(content, fontsize=sz))
    height = sz*1.35
    assert x+w <= W and y+height <= H
    s = slide.shapes.add_textbox(Pt(x), Pt(y), Pt(w), Pt(height))
    f = s.text_frame
    f.margin_top = f.margin_bottom = f.margin_left = f.margin_right = 0
    f.word_wrap = False; f.auto_size = MSO_AUTO_SIZE.NONE; f.vertical_anchor = MSO_ANCHOR.TOP
    p = f.paragraphs[0]; p.space_before = p.space_after = Pt(0)
    r = p.add_run(); r.text = content
    r.font.name = 'Courier New' if mono else 'Arial'; r.font.size = Pt(sz); r.font.bold = bold; r.font.color.rgb = RGBColor.from_string(color)
    if mono: page.insert_font(fontname=pdf_font, fontbuffer=font.buffer)
    page.insert_text((x, y+sz*.97), content, fontname=pdf_font, fontsize=sz, color=rgb(color))


def start(n, label, title=None, dark=False):
    global slide, page
    slide = deck.slides.add_slide(deck.slide_layouts[6]); page = doc.new_page(width=W, height=H)
    for i, f in enumerate(fonts): page.insert_font(fontname=['ArialR', 'ArialB'][i], fontbuffer=f.buffer)
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb = RGBColor.from_string(ink if dark else paper)
    page.draw_rect(page.rect, color=None, fill=rgb(ink if dark else paper))
    c = light if dark else teal
    text(42, 27, 820, label, 15, c, True); text(864, 27, 64, f'{n} / {len(sections)}', 15, c)
    rect(42, 58, 876, 2, c)
    if title: text(42, 78, 880, title, 32, chalk if dark else ink, True)
    title_note, body = sections[n-1]
    slide.notes_slide.notes_text_frame.text = title_note + '\n\n' + body.strip()


def foot(s, dark=False):
    text(42, 505, 882, s, 13, light if dark else mute)


start(1, 'UFSCar   /   Especialização em Desenvolvimento de Software', dark=True)
text(42, 92, 850, 'DEFESA DE TCC', 17, sun, True)
for i, line in enumerate(('Causas e estratégias de mitigação', 'de testes intermitentes em', 'integração contínua:')):
    text(42, 143+i*57, 880, line, 43, chalk, True)
text(44, 322, 870, 'uma revisão sistemática da literatura', 30, light)
rect(43, 409, 55, 5, sun)
text(42, 434, 850, 'Gabriel Rodrigues da Silva', 24, chalk, True)
foot('Metodologia Científica   /   2026', True)

start(2, '01   /   Oportunidade', 'O que a segunda execução nos diz?')
rect(42, 148, 428, 89, ink); rect(486, 148, 432, 89, teal)
text(60, 160, 384, 'EXECUÇÃO 1  ·  MESMO CÓDIGO', 14, light, True)
text(60, 183, 384, 'O teste falhou.', 29, chalk, True)
text(504, 160, 392, 'EXECUÇÃO 2  ·  MESMO CÓDIGO', 14, chalk, True)
text(504, 183, 392, 'O teste passou.', 29, chalk, True)
text(42, 250, 878, 'Neste exemplo, o resultado mudou. A causa da falha continua em aberto.', 20, mute)
text(42, 311, 880, 'QUESTÃO DE PESQUISA', 15, teal, True)
text(42, 343, 880, 'Quais causas e estratégias de mitigação de testes', 28, ink, True)
text(42, 382, 880, 'intermitentes no contexto de integração contínua', 28, ink, True)
text(42, 421, 880, 'são relatadas em estudos empíricos?', 28, ink, True)
foot('Motivação: manutenção de testes automatizados em CI e formação em testes de software.')

start(3, '02   /   Método e seleção', 'De 89 registros a 12 estudos incluídos')
text(42, 139, 875, 'Scopus  ·  novembro de 2026  ·  título, resumo e palavras-chave', 20, teal, True)
rect(42, 170, 876, 109, 'E8F0EC')
rect(42, 170, 4, 109, teal)
text(59, 176, 842, 'TITLE-ABS-KEY (', 17, teal, mono=True)
text(79, 200, 820, '("flaky test*" OR "test flakiness" OR "flaky build*" OR "intermittent test*"', 17, mono=True)
text(79, 224, 820, ' OR "non-deterministic test*" OR "nondeterministic test*")', 17, mono=True)
text(79, 248, 820, 'AND ("continuous integration" OR "CI"))', 17, teal, mono=True)
for i, (n, tag) in enumerate([('89','identificados'), ('86','triados'), ('28','para leitura'), ('14','recuperados'), ('12','incluídos')]):
    x = 42+i*177
    rect(x, 292, 168, 97, teal if i==4 else light)
    text(x+11, 296, 144, n, 39, chalk if i==4 else ink, True)
    text(x+11, 353, 145, tag, 17, chalk if i==4 else ink)
text(42, 408, 880, '3 duplicatas ou versões preliminares  ·  58 excluídos na triagem', 18, ink)
text(42, 442, 880, '2 excluídos na leitura completa: a CI aparecia apenas como motivação.', 18, ink)
foot('Estudos primários empíricos sobre causas ou mitigação em CI. Fonte: protocolo, §§3–4 e 8.')

start(4, '03   /   Resultados: causas', 'O ambiente aparece nos 12 estudos')
text(42, 132, 875, '2020–2026   /   6 na indústria · 5 em código aberto · 1 survey com análise do Stack Overflow', 17, mute)
text(42, 184, 495, 'Quantos estudos relatam cada categoria?', 21, ink, True)
for i, (label, n) in enumerate([('Ambiente e infraestrutura de CI',12),('Código e projeto do teste',6),('Dependências e estado externos',4),('Fatores humanos e de processo',1)]):
    y = 229+i*57
    text(42, y, 470, label, 17); rect(42, y+28, 397, 10, light); rect(42, y+28, 397*n/12, 10, teal)
    text(459, y+9, 40, str(n), 21, ink, True)
rect(527, 180, 391, 281, ink)
text(547, 198, 353, 'NO EXPERIMENTO DE SILVA ET AL.', 14, light, True)
text(547, 234, 350, '283 de 608', 43, chalk, True)
text(547, 302, 345, 'testes intermitentes foram', 21, chalk)
text(547, 332, 345, 'sensíveis aos recursos disponíveis.', 21, chalk)
text(547, 400, 350, 'O resultado não vale como taxa', 17, light)
text(547, 425, 350, 'geral de falhas em CI.', 17, light)
foot('Um estudo pode aparecer em mais de uma barra. Fontes: TCC, tabela 3; Silva et al. (2024), p. 6 da versão lida.')

start(5, '04   /   Resultados: reexecução', 'Reexecutar pode liberar o build, mas tem custo alto')
rect(42, 147, 429, 267, light)
text(63, 168, 385, 'TRAVIS CI  /  RESULTADO', 16, teal, True)
text(60, 200, 389, '46,77%', 62, ink, True)
text(63, 295, 385, 'dos builds reiniciados após falha ou', 22)
text(63, 326, 385, 'erro passaram na nova execução.', 22)
text(63, 378, 385, 'Durieux et al. (2020), pp. 4–5', 15, mute)
rect(489, 147, 429, 267, ink)
text(510, 168, 385, 'SAP HANA  /  CUSTO', 16, light, True)
text(507, 200, 389, '500 h/dia', 62, chalk, True)
text(510, 287, 385, 'de computação em reexecuções por', 22, chalk)
text(510, 316, 385, 'falhas intermitentes nos testes', 21, chalk)
text(510, 345, 385, 'pré-submit da linha principal.', 21, chalk)
text(510, 378, 385, 'Berndt, Bach e Baltes (2024), p. 2', 15, light)
rect(42, 449, 5, 33, teal)
text(60, 449, 858, 'Um build aprovado na segunda tentativa não é prova de correção.', 25, ink, True)

start(6, '05   /   Resultados: estratégias de mitigação', 'Só 5 dos 12 estudos avaliaram alguma estratégia')
text(42, 144, 876, 'Um exemplo para cada situação da evidência.', 24, teal, True)
for i, (tag,a,b) in enumerate([
    ('AVALIADA','Testar com um snapshot do grafo social','No modo online, 4 de 8 testes foram intermitentes; no offline, 0 (em 3 dias).'),
    ('OBSERVADA','Esperar pela condição necessária, não por um tempo fixo','Relatada por desenvolvedores; nenhum estudo incluído mediu seu efeito.'),
    ('RECOMENDADA','Padronizar o ambiente de CI','Xiao e colegas propõem usar contêineres, mas não avaliam a medida.')]):
    y = 205 + i*92
    rect(42, y, 876, 2, light)
    text(42, y+18, 185, tag, 18, teal, True)
    text(235, y+10, 683, a, 22, ink, True); text(235, y+45, 683, b, 19)
foot('Fontes: Ahlgren et al. (2021), tabela II; Parry et al. (2022); Xiao et al. (2026); TCC, tabela 4.')

start(7, '06   /   Conclusão', 'Um teste verde não encerra a investigação', True)
text(42, 145, 876, 'O QUE A REVISÃO MOSTROU', 15, sun, True)
text(42, 175, 876, 'Os 12 estudos apontam fatores de ambiente; 6 também citam o código do teste.', 22, chalk)
text(42, 210, 876, 'Reexecutar é a resposta mais comum, mas não identifica a causa.', 22, chalk)
text(42, 245, 876, 'Só 5 estudos avaliaram alguma estratégia de mitigação.', 22, chalk)
text(42, 283, 876, 'A busca foi feita apenas na Scopus.', 17, light)
rect(42, 326, 876, 2, light)
text(42, 350, 876, 'O QUE LEVO PARA A PRÁTICA', 15, sun, True)
text(42, 383, 876, 'Antes de reexecutar, guardo o registro da falha. Depois,', 25, chalk, True)
text(42, 420, 876, 'comparo o ambiente e os dados de entrada das duas execuções.', 25, chalk, True)
foot('Gabriel Rodrigues da Silva   /   gabriel.rodrigues47@estudante.ufscar.br', True)

deck.save(ROOT / 'Defesa.pptx')
doc.set_metadata({'title': deck.core_properties.title, 'author': deck.core_properties.author})
doc.subset_fonts(); doc.save(ROOT / 'Defesa.pdf', garbage=4, deflate=True)















