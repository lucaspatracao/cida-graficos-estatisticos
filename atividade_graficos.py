"""
Atividade - Gráficos Estatísticos (CIDA - CST ADS - 26/11/2026)

Gera os gráficos trabalhados na aula e responde às perguntas dos slides:
  1. Setores, barras, colunas e linhas (exemplo prático com Matplotlib)
  2. Linhas: evolução da acurácia de um modelo no treinamento
  3. Histograma + polígono de frequência: tempos de processamento (classes de 100 ms)
  4. Boxplot: tempos de 10 alunos (identificação de outlier pelo IQR)
  5. Boxplot na indústria: tempo de produção de peças

Requisitos: pip install matplotlib numpy
Execução:   python atividade_graficos.py   (as imagens são salvas na pasta ./graficos)
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

PASTA_SAIDA = Path("graficos")
PASTA_SAIDA.mkdir(exist_ok=True)


# ----------------------------------------------------------------------
# Funções auxiliares
# ----------------------------------------------------------------------
def salvar(fig, nome):
    """Salva a figura em PNG e libera memória."""
    caminho = PASTA_SAIDA / nome
    fig.tight_layout()
    fig.savefig(caminho, dpi=150)
    plt.close(fig)
    print(f"[OK] {caminho}")


def analisar_outliers(dados):
    """Calcula quartis, IQR e limites (Q1 - 1,5*IQR e Q3 + 1,5*IQR).

    Usa o mesmo método de quartis do Matplotlib (interpolação linear do NumPy),
    para que os números batam com o desenho do boxplot.
    """
    dados = np.asarray(dados, dtype=float)
    q1, q2, q3 = np.percentile(dados, [25, 50, 75])
    iqr = q3 - q1
    lim_inf = q1 - 1.5 * iqr
    lim_sup = q3 + 1.5 * iqr
    outliers = dados[(dados < lim_inf) | (dados > lim_sup)]
    return {"Q1": q1, "Q2 (mediana)": q2, "Q3": q3, "IQR": iqr,
            "Limite inferior": lim_inf, "Limite superior": lim_sup,
            "Outliers": outliers.tolist()}


def imprimir_analise(titulo, analise):
    print(f"\n=== {titulo} ===")
    for chave, valor in analise.items():
        print(f"{chave:>16}: {valor if isinstance(valor, list) else f'{valor:.2f}'}")


# ----------------------------------------------------------------------
# 1. Exemplo prático do slide: colunas, barras, linhas e setores
# ----------------------------------------------------------------------
def graficos_basicos():
    categorias = ["A", "B", "C", "D"]
    quantidades = [50, 70, 40, 60]

    fig, axs = plt.subplots(2, 2, figsize=(10, 8))

    axs[0, 0].bar(categorias, quantidades)                      # colunas (vertical)
    axs[0, 0].set_title("Gráfico de Colunas")

    axs[0, 1].barh(categorias, quantidades)                     # barras (horizontal)
    axs[0, 1].set_title("Gráfico de Barras")

    axs[1, 0].plot(categorias, quantidades, marker="o")         # linhas
    axs[1, 0].set_title("Gráfico de Linhas")

    axs[1, 1].pie(quantidades, labels=categorias, autopct="%1.1f%%")  # setores
    axs[1, 1].set_title("Gráfico de Setores")

    salvar(fig, "1_graficos_basicos.png")


# ----------------------------------------------------------------------
# 2. Linhas: acurácia do modelo ao longo das épocas de treinamento
# ----------------------------------------------------------------------
def grafico_linhas_acuracia():
    epocas = np.arange(1, 21)
    # Curva típica: sobe rápido e estabiliza (dados ilustrativos)
    acc_treino = [0.52, 0.61, 0.68, 0.73, 0.77, 0.80, 0.82, 0.84, 0.86, 0.87,
                  0.88, 0.89, 0.90, 0.91, 0.92, 0.93, 0.94, 0.94, 0.95, 0.96]
    acc_validacao = [0.50, 0.59, 0.66, 0.71, 0.75, 0.78, 0.80, 0.81, 0.83, 0.84,
                     0.84, 0.85, 0.85, 0.85, 0.84, 0.84, 0.83, 0.83, 0.82, 0.82]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(epocas, acc_treino, marker="o", label="Treino")
    ax.plot(epocas, acc_validacao, marker="s", label="Validação")
    melhor = int(np.argmax(acc_validacao)) + 1
    ax.axvline(melhor, linestyle="--", color="gray")
    ax.annotate(f"Melhor validação (época {melhor})",
                xy=(melhor, max(acc_validacao)), xytext=(melhor + 1, 0.62),
                arrowprops={"arrowstyle": "->"})
    ax.set_title("Evolução da acurácia do modelo durante o treinamento")
    ax.set_xlabel("Época")
    ax.set_ylabel("Acurácia")
    ax.set_xticks(epocas)
    ax.grid(alpha=0.3)
    ax.legend()
    salvar(fig, "2_linhas_acuracia.png")


# ----------------------------------------------------------------------
# 3. Histograma + polígono de frequência: tempos de processamento
# ----------------------------------------------------------------------
def histograma_tempos():
    rng = np.random.default_rng(42)  # semente fixa = resultado reproduzível
    # Distribuição lognormal => assimétrica à direita (cauda longa de tempos altos)
    tempos_ms = rng.lognormal(mean=np.log(300), sigma=0.45, size=500)

    classes = np.arange(0, tempos_ms.max() + 100, 100)  # intervalos de 100 ms
    freq, bordas = np.histogram(tempos_ms, bins=classes)
    pontos_medios = (bordas[:-1] + bordas[1:]) / 2

    media, mediana = tempos_ms.mean(), np.median(tempos_ms)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(tempos_ms, bins=classes, edgecolor="black", alpha=0.7, label="Histograma")
    # Polígono: liga os pontos médios das classes (fechado no eixo nas pontas)
    # max(0, ...) evita um ponto em tempo negativo (que não existe)
    x_pol = np.concatenate(([max(0, pontos_medios[0] - 100)], pontos_medios, [pontos_medios[-1] + 100]))
    y_pol = np.concatenate(([0], freq, [0]))
    ax.plot(x_pol, y_pol, marker="o", color="darkred", label="Polígono de frequência")
    ax.axvline(mediana, color="green", linestyle="--", label=f"Mediana = {mediana:.0f} ms")
    ax.axvline(media, color="orange", linestyle="--", label=f"Média = {media:.0f} ms")
    ax.set_title("Distribuição dos tempos de processamento do algoritmo (classes de 100 ms)")
    ax.set_xlabel("Tempo de processamento (ms)")
    ax.set_ylabel("Frequência")
    ax.legend()
    salvar(fig, "3_histograma_tempos.png")

    print(f"\nTempos: média={media:.1f} ms | mediana={mediana:.1f} ms "
          f"-> média > mediana indica assimetria à direita")


# ----------------------------------------------------------------------
# 4. Boxplot: tempos (min) de 10 alunos
# ----------------------------------------------------------------------
def boxplot_alunos():
    tempos = [12, 13, 14, 15, 15, 16, 17, 18, 19, 55]
    analise = analisar_outliers(tempos)
    imprimir_analise("Tempos dos alunos (min)", analise)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.boxplot(tempos, flierprops={"marker": "o", "markerfacecolor": "red"})
    ax.axhline(analise["Limite superior"], color="red", linestyle=":",
               label=f"Limite superior = {analise['Limite superior']:.2f}")
    ax.axhline(analise["Limite inferior"], color="blue", linestyle=":",
               label=f"Limite inferior = {analise['Limite inferior']:.2f}")
    ax.annotate("Outlier: 55 min", xy=(1, 55), xytext=(1.15, 50),
                arrowprops={"arrowstyle": "->"})
    ax.set_title("Tempo para concluir a atividade (10 alunos)")
    ax.set_ylabel("Tempo (min)")
    ax.set_xticks([1], ["Alunos"])
    ax.legend(loc="center right")
    salvar(fig, "4_boxplot_alunos.png")


# ----------------------------------------------------------------------
# 5. Boxplot na indústria: tempo de produção de uma peça
# ----------------------------------------------------------------------
def boxplot_industria():
    rng = np.random.default_rng(7)
    # Maioria das peças entre 8 e 12 min + 1 peça que levou 45 min
    tempos = np.round(rng.uniform(8, 12, size=29), 1).tolist() + [45.0]
    analise = analisar_outliers(tempos)
    imprimir_analise("Tempo de produção das peças (min)", analise)

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.boxplot(tempos, orientation="horizontal",
               flierprops={"marker": "D", "markerfacecolor": "red"})
    ax.annotate("45 min: investigar\n(falha? matéria-prima? registro?)",
                xy=(45, 1), xytext=(28, 1.3), arrowprops={"arrowstyle": "->"})
    ax.set_title("Tempo de produção de uma peça (30 peças)")
    ax.set_xlabel("Tempo (min)")
    ax.set_yticks([1], ["Linha de produção"])
    salvar(fig, "5_boxplot_industria.png")


if __name__ == "__main__":
    graficos_basicos()
    grafico_linhas_acuracia()
    histograma_tempos()
    boxplot_alunos()
    boxplot_industria()
