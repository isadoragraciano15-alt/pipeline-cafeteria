☕ Pipeline de Dados: Inteligência de Vendas Cafeteria

Este projeto apresenta um pipeline completo de Engenharia e Análise de Dados, transformando dados brutos de um banco de dados SQL em insights estratégicos para uma cafeteria. 

O projeto marca a minha transição de scripts simples de lógica para um ecossistema completo de dados.

## 🚀 Fluxo do Projeto
1. **Extração**: Conexão com banco de dados **MySQL** via Python utilizando **SQLAlchemy**.
2. **Transformação**: Limpeza pesada de dados com **Pandas** e **Expressões Regulares (Regex)** para tratar inconsistências financeiras e de datas.
3. **Carga**: Geração de arquivo otimizado (.csv) para consumo em ferramentas de BI.
4. **Análise**: Dashboard no **Power BI** para visualização de faturamento e tendências.

## 🛠️ Tecnologias e Ferramentas
- **Linguagem**: Python 3.x
- **Bibliotecas**: Pandas, SQLAlchemy
- **Banco de Dados**: MySQL
- **Visualização**: Power BI
- **Ambiente**: VS Code (Virtual Environment)

## 📈 Principais Resultados
- Processamento automatizado de **3.636 registros** de vendas.
- Tratamento de erros de formatação (ex: conversão de strings sujas para floats numéricos).
- Identificação de um faturamento total de **R$ 115.431,58**.
