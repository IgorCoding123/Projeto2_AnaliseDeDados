# 📈 Análise de Mercado Financeiro: AAPL vs MSFT

Fala pessoal! Esse aqui é um projeto que eu desenvolvi para colocar em prática o que estou aprendendo sobre **Análise de Dados** e **Mercado Financeiro** usando Python. 🐍🚀

O objetivo principal foi pegar dados reais lá do Yahoo Finance e tentar entender como dois gigantes da tecnologia — a **Apple (AAPL)** e a **Microsoft (MSFT)** — se comportam em relação um ao outro.

## 🧠 O que eu quis aprender com isso?
- **Pandas**: Manipulação de séries temporais (preços diários).
- **Estatística Básica**: Pra entender retornos e risco.
- **Visualização**: Criar gráficos que façam sentido e não sejam só um monte de linha bagunçada.
- **YFinance**: Como extrair dados do mercado em tempo real (ou quase isso rs).

## 📊 O que o código faz exatamente?
Eu foquei em 4 pontos principais de análise:
1. **Tendências**: Usei Médias Móveis (SMA e EMA) para ver para onde o preço está indo no curto/médio prazo.
2. **Distribuição de Lucros**: Fiz um histograma dos retornos diários pra ver a "cara" da rentabilidade.
3. **Risco (Volatilidade)**: Calculei o desvio padrão anualizado pra ver qual delas é mais "atentada" (mexe mais).
4. **Correlação**: Queria ver se quando a Apple sobe, a Microsoft vai atrás ou se cada uma vai pra um lado.

## 🛠️ Como rodar aí na sua máquina
Se quiser testar, é bem simples:

1. Instala as bibliotecas necessárias:
   ```bash
   pip install -r requirements.txt
   ```
2. Roda o script principal:
   ```bash
   python analysis.py
   ```

## 🚀 Próximos Passos
Pretendo melhorar esse script adicionando:
- Cálculo de Índice Sharpe.
- Mais ativos para comparar simultaneamente.
- Talvez uma interface web simples com Streamlit? Quem sabe...

---
Feito com ☕ e muito código por **Igor**.
