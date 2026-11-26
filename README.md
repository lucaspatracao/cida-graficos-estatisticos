# Gráficos Estatísticos com Python e Matplotlib

Atividade da Unidade Curricular **CIDA** do curso **CST em Análise e Desenvolvimento de Sistemas** do **SENAI Antonio Adolpho Lobbe**, feita na aula de Gráficos Estatísticos de 26/11/2026.

O script gera os gráficos vistos em aula (setores, barras, colunas, linhas, histograma com polígono de frequência e boxplot) e calcula os quartis, o IQR e os outliers usados nas respostas dos exercícios.

## Stack

- **Python 3**
- **Matplotlib**: criação dos gráficos
- **NumPy**: geração dos dados e cálculo dos quartis

## Como rodar

```bash
pip install -r requirements.txt
python atividade_graficos.py
```

As imagens são salvas na pasta `graficos/`, e a análise dos quartis e outliers aparece no terminal.

## Gráficos

### 1. Setores, barras, colunas e linhas
![Gráficos básicos](graficos/1_graficos_basicos.png)
*O mesmo conjunto de dados (categorias A a D) mostrado em quatro tipos de gráfico.*

### 2. Linhas: acurácia do modelo
![Acurácia por época](graficos/2_linhas_acuracia.png)
*Acurácia de treino e de validação ao longo de 20 épocas, com a melhor época de validação marcada.*

### 3. Histograma e polígono de frequência
![Histograma dos tempos](graficos/3_histograma_tempos.png)
*Tempos de processamento de 500 execuções em classes de 100 ms, com a média e a mediana marcadas.*

### 4. Boxplot: tempos dos alunos
![Boxplot dos alunos](graficos/4_boxplot_alunos.png)
*Tempos de 10 alunos para concluir a atividade, com os limites do IQR e o outlier de 55 min.*

### 5. Boxplot na indústria
![Boxplot da indústria](graficos/5_boxplot_industria.png)
*Tempo de produção de 30 peças. A peça de 45 min fica bem fora do padrão de 8 a 12 min.*

## Respostas da aula

### a) Como identificar se o modelo está melhorando?
Pela curva de **validação**: enquanto ela sobe, o modelo está aprendendo algo que vale para dados novos. Na **época 12** a validação chega ao máximo (0,85), para de subir e depois cai, enquanto o treino continua subindo. Isso é **overfitting**: o modelo passa a decorar os dados de treino. A solução é o **early stopping**, que encerra o treinamento (ou guarda o modelo) na melhor época de validação.

### b) Como é a distribuição dos tempos de processamento?
É **assimétrica à direita**: a maioria dos tempos fica concentrada perto de 300 ms, e uma cauda longa de execuções lentas puxa os valores para a direita. Por isso a **média (328 ms) é maior que a mediana (300 ms)**. Nesse caso, a **mediana** e o **percentil 95 (p95)** descrevem melhor o desempenho típico e o pior caso do que a média.

### c) Boxplot dos tempos dos alunos
Dados (min): 12, 13, 14, 15, 15, 16, 17, 18, 19, 55

| Medida | Valor |
|---|---|
| Q1 | 14,25 |
| Q2 (mediana) | 15,5 |
| Q3 | 17,75 |
| IQR (Q3 − Q1) | 3,5 |
| Limite inferior (Q1 − 1,5 × IQR) | 9 |
| Limite superior (Q3 + 1,5 × IQR) | 23 |
| Outlier | **55** |

O valor 55 está acima do limite superior (23), então é um **outlier**.

> Observação: no Excel, com a função `QUARTIL.EXC`, os quartis mudam um pouco por causa do método de cálculo, mas a conclusão é a mesma: 55 continua sendo outlier.

### d) Exemplo da indústria
A peça que levou **45 min** é um **outlier**, já que as outras ficam entre 8 e 12 min. Ela deve ser **investigada antes de ser excluída** da análise: pode indicar falha de máquina, problema na matéria-prima ou erro de registro. Excluir sem investigar esconderia um problema real do processo.

## Autor

**Lucas Nunes Patracão**
