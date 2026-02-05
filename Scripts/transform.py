import sys
import os
import pandas as pd

# Garante que o Python encontre o arquivo extract_sql.py
sys.path.append(os.path.abspath('.'))
from extract_sql import extrair_dados

def transformar_e_salvar():
    # 1. Extração
    df = extrair_dados()
    
    if df is not None:
        print("🛠️ Iniciando a limpeza pesada dos dados...")
        
        # 2. Limpeza do Valor (Tratamento de Inconsistências)
        # O regex r'[^\d,.]' remove qualquer letra ou símbolo, mantendo só números e pontos/vírgulas
        df['valor_cafe'] = df['valor_cafe'].str.replace(r'[^\d,.]', '', regex=True).str.replace(',', '.')
        
        # Converte para número real (float)
        df['valor_cafe'] = pd.to_numeric(df['valor_cafe'], errors='coerce')
        
        # 3. Ajuste de Data
        df['data_venda'] = pd.to_datetime(df['data_venda'], dayfirst=True)
        
        # 4. Cálculo de Check (Para o seu Pitch)
        faturamento = df['valor_cafe'].sum()
        print(f"💰 Faturamento Total calculado: R$ {faturamento:.2f}")
        
        # 5. Carregamento (Salvando o CSV final)
        # Usamos '..' para subir uma pasta e entrar na 'output'
        output_path = os.path.join('..', 'output', 'dados_finais.csv')
        df.to_csv(output_path, index=False)
        
        print(f"✅ Arquivo salvo com sucesso em: {output_path}")
        return df

if __name__ == "__main__":
    transformar_e_salvar()