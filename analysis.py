import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Configuração de estilo para os gráficos
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def download_data(tickers, start="2023-01-01", end="2024-01-01"):
    print(f"Baixando dados para: {tickers}...")
    # Com as versões recentes do yfinance, 'auto_adjust' é True por padrão, 
    # o que move os dados ajustados para a coluna 'Close'.
    data = yf.download(tickers, start=start, end=end, auto_adjust=True)['Close']
    return data

def calculate_metrics(df):
    # Retornos diários
    returns = df.pct_change().dropna()
    
    # Médias Móveis (SMA e EMA) para o primeiro ativo
    ticker = df.columns[0]
    metrics = pd.DataFrame(df[ticker])
    metrics['SMA_20'] = df[ticker].rolling(window=20).mean()
    metrics['EMA_20'] = df[ticker].ewm(span=20, adjust=False).mean()
    
    # Volatilidade (Desvio padrão móvel dos retornos)
    volatility = returns.rolling(window=20).std() * np.sqrt(252) # Anualizada
    
    return returns, metrics, volatility

def plot_analysis(df, returns, metrics, volatility, tickers):
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle(f'Análise de Mercado Financeiro: {tickers[0]} vs {tickers[1]}', fontsize=16)

    # 1. Preço e Médias Móveis
    axes[0, 0].plot(metrics.index, metrics[tickers[0]], label='Preço (Ajustado)', alpha=0.5)
    axes[0, 0].plot(metrics.index, metrics['SMA_20'], label='SMA 20', linewidth=2)
    axes[0, 0].plot(metrics.index, metrics['EMA_20'], label='EMA 20', linewidth=2)
    axes[0, 0].set_title(f'Preço e Médias Móveis ({tickers[0]})')
    axes[0, 0].legend()

    # 2. Retornos Diários (Distribuição)
    sns.histplot(returns[tickers[0]], kde=True, ax=axes[0, 1], label=tickers[0], color='blue', alpha=0.5)
    sns.histplot(returns[tickers[1]], kde=True, ax=axes[0, 1], label=tickers[1], color='orange', alpha=0.5)
    axes[0, 1].set_title('Distribuição de Retornos Diários')
    axes[0, 1].legend()

    # 3. Volatilidade Anualizada Móvel
    axes[1, 0].plot(volatility.index, volatility[tickers[0]], label=f'Vol {tickers[0]}')
    axes[1, 0].plot(volatility.index, volatility[tickers[1]], label=f'Vol {tickers[1]}')
    axes[1, 0].set_title('Volatilidade Móvel (Anualizada)')
    axes[1, 0].legend()

    # 4. Correlação Móvel
    correlation = returns[tickers[0]].rolling(window=60).corr(returns[tickers[1]])
    axes[1, 1].plot(correlation.index, correlation, color='purple')
    axes[1, 1].set_title(f'Correlação Móvel (60 dias): {tickers[0]} vs {tickers[1]}')
    axes[1, 1].axhline(correlation.mean(), color='red', linestyle='--', label='Média')
    axes[1, 1].legend()

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()

def main():
    tickers = ['AAPL', 'MSFT']
    data = download_data(tickers)
    
    if data.empty:
        print("Erro ao baixar dados. Verifique sua conexão ou os tickers.")
        return

    returns, metrics, volatility = calculate_metrics(data)
    
    # Exibir estatísticas básicas
    print("\n--- Estatísticas de Retornos ---")
    print(returns.describe())
    
    print("\n--- Correlação Global ---")
    print(returns.corr())
    
    # Gerar gráficos
    plot_analysis(data, returns, metrics, volatility, tickers)

if __name__ == "__main__":
    main()
