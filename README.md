# Automação de Relatório de Vendas com Python

Este projeto automatiza a tarefa manual de baixar bases de dados de um arquivo Excel no Google Drive, realizar o cálculo de indicadores de vendas (Faturamento e Quantidade de Produtos) via Python e enviar o resumo automaticamente por e-mail, reduzindo o erro humano e o tempo de execução.

## Tecnologias Utilizadas
* **Python 3.x**
* **Pandas**: Para manipulação e análise de dados.
* **PyAutoGUI**: Para automação de interface e navegação web (RPA).
* **Pyperclip**: Para suporte a caracteres especiais no envio do e-mail.
* **Openpyxl**: Para leitura de arquivos Excel (.xlsx).

## Observações Técnicas e Portabilidade
> **Nota de Portabilidade:** Este projeto foi desenvolvido como um MVP (Mínimo Produto Viável) otimizado para as configurações específicas de hardware e resolução de tela da minha estação de trabalho atual. Estou ciente de que a automação via `PyAutoGUI` utiliza coordenadas e caminhos de diretórios locais. Caso haja necessidade de escalar este script para diferentes ambientes ou servidores, o código pode ser facilmente refatorado para utilizar seletores dinâmicos (como Selenium/Playwright) e variáveis de ambiente para caminhos de arquivos.

## Como Executar o Projeto

1. **Pré-requisitos:**
   * Certifique-se de ter o Python instalado.
   * Como o script utiliza coordenadas de tela, ele foi configurado para uma resolução específica. Para rodar em outras máquinas, as coordenadas de `click()` podem precisar de ajuste.

2. **Instalação:**
   Clone o repositório e instale as dependências:
   ```bash
   pip install -r requirements.txt