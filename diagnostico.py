"""
Laboratório de Diagnóstico NIST CSF 2.0 - Construtora Alicerce (fictícia)

Lê a avaliação das 22 categorias (dados/avaliacao.csv), calcula a média
atual e a média alvo de cada função e desenha o gráfico de radar (radar.svg).

Como rodar:  python diagnostico.py
"""
import csv
import math

FUNCOES = ["Governar", "Identificar", "Proteger", "Detectar", "Responder", "Recuperar"]

with open("dados/avaliacao.csv", encoding="utf-8") as f:
    linhas = list(csv.DictReader(f))

resumo = []
for funcao in FUNCOES:
    cats = [l for l in linhas if l["funcao"] == funcao]
    atual = sum(int(c["atual"]) for c in cats) / len(cats)
    alvo = sum(int(c["alvo"]) for c in cats) / len(cats)
    resumo.append((funcao, len(cats), atual, alvo, alvo - atual))

print(f"{'Função':<12} {'Cat.':>4} {'Atual':>6} {'Alvo':>6} {'Lacuna':>7}")
for funcao, n, atual, alvo, lacuna in resumo:
    print(f"{funcao:<12} {n:>4} {atual:>6.2f} {alvo:>6.2f} {lacuna:>7.2f}")
total_atual = sum(int(l["atual"]) for l in linhas) / len(linhas)
total_alvo = sum(int(l["alvo"]) for l in linhas) / len(linhas)
print(f"{'Geral':<12} {len(linhas):>4} {total_atual:>6.2f} {total_alvo:>6.2f} {total_alvo - total_atual:>7.2f}")

# Gráfico de radar em SVG (escala de 0 a 4)
CX, CY, R = 480, 380, 260


def ponto(i, valor):
    ang = -math.pi / 2 + i * 2 * math.pi / len(FUNCOES)
    r = R * valor / 4
    return CX + r * math.cos(ang), CY + r * math.sin(ang)


def poligono(valores):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in (ponto(i, v) for i, v in enumerate(valores)))


partes = [f'<svg xmlns="http://www.w3.org/2000/svg" aria-label="Radar com a maturidade atual e a maturidade alvo nas seis funções do NIST CSF 2.0" width="960" height="760" viewBox="0 0 960 760">']
for nivel in range(1, 5):
    partes.append(f'<polygon points="{poligono([nivel] * 6)}" fill="none" stroke="#D6CFC1" stroke-width="1.5"/>')
for i in range(6):
    x, y = ponto(i, 4)
    partes.append(f'<line x1="{CX}" y1="{CY}" x2="{x:.1f}" y2="{y:.1f}" stroke="#D6CFC1" stroke-width="1.5"/>')
partes.append(f'<polygon points="{poligono([r[3] for r in resumo])}" fill="none" stroke="#8A5A2E" stroke-width="4" stroke-dasharray="12 8"/>')
partes.append(f'<polygon points="{poligono([r[2] for r in resumo])}" fill="#1E3348" fill-opacity="0.35" stroke="#1E3348" stroke-width="4"/>')
for i, (funcao, _, atual, alvo, _) in enumerate(resumo):
    x, y = ponto(i, 4.6)
    ancora = "middle" if abs(x - CX) < 5 else ("start" if x > CX else "end")
    partes.append(f'<text x="{x:.1f}" y="{y + 9:.1f}" text-anchor="{ancora}" font-family="Inter, Arial, sans-serif" font-size="32" font-weight="600" fill="#0F1B2A">{funcao}</text>')
for nivel in range(1, 4):  # o nível 4 é o anel externo
    x, y = ponto(0, nivel)
    partes.append(f'<text x="{x + 8:.1f}" y="{y - 6:.1f}" font-family="IBM Plex Mono, monospace" font-size="31" fill="#5B6876">{nivel}</text>')
partes.append("</svg>")
with open("radar.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(partes))
print("radar.svg gerado")
