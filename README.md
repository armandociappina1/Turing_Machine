\# 🧠 Máquina de Turing Interativa

1 Turing Machine



\[!\[Streamlit App](https://static.streamlit.io/badges/streamlit\_badge\_black\_white.svg)](https://turingmachine-etdrqmfq68iqdsmjeu4jep.streamlit.app/)

\[!\[Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://python.org)

\[!\[License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)



> Uma implementação interativa e didática da \*\*Máquina de Turing\*\* desenvolvida em Python com Streamlit. Visualize, execute e aprenda os fundamentos da Teoria da Computação de forma dinâmica e acessível.



🔗 \*\*Demo online:\*\* \[turingmachine-etdrqmfq68iqdsmjeu4jep.streamlit.app](https://turingmachine-etdrqmfq68iqdsmjeu4jep.streamlit.app/)



\---



\## ✨ Funcionalidades



\- 🎯 \*\*Execução controlada\*\*: Execute a Máquina de Turing passo a passo ou automaticamente

\- 📊 \*\*Visualização em tempo real\*\*: Acompanhe o estado da fita, cabeçote e estado atual

\- ⚙️ \*\*Configuração flexível\*\*: Defina estados, alfabeto, regras de transição e entrada inicial

\- 🔄 \*\*Múltiplos algoritmos\*\*: Suporte a diferentes critérios de parada e lógica de transição

\- 🎨 \*\*Interface intuitiva\*\*: Design responsivo que funciona em desktop e mobile

\- 💾 \*\*Persistência\*\*: Carregue e salve configurações para reutilização

\- 🐍 \*\*Código aberto\*\*: Totalmente transparente e modificável



\---



\## 🚀 Como Rodar Localmente



\### Pré-requisitos



\- Python 3.8 ou superior

\- pip (gerenciador de pacotes Python)

\- Git (opcional, para clonar o repositório)



\### Passo a Passo



1\. \*\*Clone o repositório:\*\*

```bash

git clone https://github.com/armandociappina1/Turing\_Machine.git

cd Turing\_Machine



Crie um ambiente virtual (recomendado):

bash

12345

Instale as dependências:

bash

1

Execute a aplicação:

bash

1

Acesse no navegador:

1

📦 Dependências

Pacote

Versão

Finalidade

streamlit

>=1.32.0

Framework para interface web interativa

pandas

>=2.2.1

Manipulação e estruturação dos dados da fita

numpy

>=1.26.4

Operações numéricas e suporte à lógica de transição

💡 Nota: As versões estão travadas (==) para garantir reprodutibilidade. Para deploy em ambientes variados, considere usar >= para permitir atualizações compatíveis.

🗂️ Estrutura do Projeto

12345678910111213

🎮 Como Usar a Aplicação

1\. Inicie o App

bash

1

2\. Configure a Máquina

Na interface web, defina:

Estados: Nomeie os estados iniciais, finais e de trabalho

Alfabeto: Símbolos permitidos na fita (ex: 0, 1, \_)

Regras de transição: Formato (estado\_atual, símbolo\_lido) → (novo\_estado, símbolo\_escrito, direção)

Entrada inicial: Conteúdo inicial da fita

3\. Execute

Botão

Ação

▶️ Run

Execução automática completa até parada

⏭️ Step

Avança um passo por vez (ideal para aprendizado)

🔄 Reset

Reinicia a máquina com as configurações atuais

4\. Acompanhe

📊 Tabela da fita atualizada em tempo real

🔦 Destaque do cabeçote de leitura/escrita

📝 Log de execução com histórico de passos

🏁 Indicador de estado atual e condição de parada

🧪 Exemplo Rápido: Máquina que Inverte Bits

Configuração:

Estados: q0 (inicial), q\_accept (final)

Alfabeto: 0, 1, \_ (branco)

Regras:

123

Entrada: 1010\_

Resultado esperado: 0101\_ ✅

🤝 Contribuindo

Contribuições são muito bem-vindas! Siga o fluxo:

Fork o repositório

Crie uma branch para sua feature:

bash

1

Commit suas mudanças com mensagens claras:

bash

1

Push para sua branch:

bash

1

Abra um Pull Request descrevendo a alteração 🎉

📋 Diretrizes para PRs

Mantenha o código legível e comentado

Adicione testes para novas funcionalidades (quando aplicável)

Atualize a documentação se alterar comportamento

🐛 Encontrou um Bug? Tem uma Sugestão?

📋 Abra uma Issue: github.com/armandociappina1/Turing\_Machine/issues

📸 Inclua:

Passos para reproduzir o problema

Comportamento esperado vs. observado

Prints ou logs de erro (se aplicável)

Versão do Python e do Streamlit

📜 Licença

Este projeto está licenciado sob a Licença MIT — veja o arquivo LICENSE para detalhes.

123456789101112131415161718192021

👨‍💻 Autor

Armando Ciappina

🔗 GitHub: @armandociappina1

📧 Email: armandociappina@gmail.com

🌐 App: turingmachine-etdrqmfq68iqdsmjeu4jep.streamlit.app

"A computação não é apenas sobre máquinas — é sobre expandir a forma como pensamos e resolvemos problemas."

🙏 Agradecimentos

À comunidade Python e Streamlit pelas ferramentas incríveis que tornam o desenvolvimento acessível

Aos pioneiros da Teoria da Computação, especialmente Alan Turing, cuja visão inspira este projeto

A todos os colaboradores e usuários que contribuíram com feedback, ideias e reportes de bugs

<div align="center">

<h3>Feito com ❤️ e Python 🐍</h3>

<p><strong>Explore. Aprenda. Crie.</strong></p>

</div>

```





