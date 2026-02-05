import pandas as pd
from sqlalchemy import create_engine

# Configurações de acesso (Lembre-se da sua senha do MySQL!)
USER = "root"
PASSWORD = "ISADORA"
HOST = "localhost"
DATABASE = "cafeteria_db"

def extrair_dados():
    # Cria o motor de conexão
    engine = create_engine(f"mysql+pymysql://{USER}:{PASSWORD}@{HOST}/{DATABASE}")
    
    # Busca os dados da tabela que criamos
    query = "SELECT * FROM vendas"
    df = pd.read_sql(query, engine)
    
    print(f"✅ Sucesso! {len(df)} linhas extraídas do banco de dados.")
    return df

if __name__ == "__main__":
    # 1. Aqui a gente recebe os dados e batiza de 'df'
    df = extrair_dados() 
    
    # 2. Agora o Python sabe que 'df' existe e pode mostrar as primeiras linhas
    if df is not None:
        print(df.head())