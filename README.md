# Projeto de Estudos Apache Airflow

Este é um projeto de estudos focado no Apache Airflow, uma plataforma de orquestração de workflows que permite agendar e monitorar pipelines de dados.

## Estrutura do Projeto

```
.
├── dags/                   # Diretório contendo as DAGs
│   ├── dados_climaticos.py # DAG para coleta de dados climáticos
│   ├── meu_primeiro_dag.py # DAG inicial de exemplo
│   └── atividade_aula_4.py # DAG de atividades
├── logs/                   # Logs das execuções das DAGs
└── airflow.cfg            # Arquivo de configuração do Airflow
```

## DAGs Implementadas

### 1. Dados Climáticos (dados_climaticos.py)
- **Objetivo**: Coleta e processamento de dados climáticos de Boston
- **Agendamento**: Executa toda segunda-feira
- **Tarefas**:
  - Criação de pasta para armazenamento dos dados
  - Extração de dados climáticos via API
  - Geração de arquivos CSV com temperaturas e condições climáticas

### 2. Meu Primeiro DAG (meu_primeiro_dag.py)
- **Objetivo**: DAG de exemplo para aprendizado inicial
- **Agendamento**: Execução diária
- **Tarefas**:
  - Demonstração de uso do EmptyOperator
  - Criação de pastas usando BashOperator

## Configuração do Ambiente

1. Clone este repositório
2. Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:
   ```
   AIRFLOW_BASE_PATH=<caminho_base_para_arquivos>
   WEATHER_API_KEY=<sua_chave_api_weather>
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Tecnologias Utilizadas

- Apache Airflow
- Python
- Pandas
- Visual Crossing Weather API

## Funcionalidades Implementadas

- Orquestração de tarefas com Apache Airflow
- Integração com APIs externas
- Manipulação de dados com Pandas
- Gerenciamento de arquivos e diretórios
- Agendamento de tarefas

## Aprendizados

- Conceitos fundamentais do Apache Airflow
- Criação e configuração de DAGs
- Utilização de diferentes tipos de Operators
- Gerenciamento de dependências entre tarefas
- Boas práticas na estruturação de pipelines de dados

---
*Este projeto foi desenvolvido como parte dos estudos do curso de Apache Airflow da Alura.*