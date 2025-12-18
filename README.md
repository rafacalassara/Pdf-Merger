# 📄 PDF Merger

Uma aplicação web simples para unir múltiplos arquivos PDF em um único documento, respeitando a ordem de seleção.

## ✨ Funcionalidades

- Selecionar múltiplos arquivos PDF
- Visualizar a ordem dos arquivos selecionados
- Unir todos os PDFs em um único arquivo
- Download do arquivo PDF resultante

## 🛠️ Tecnologias

- **Python 3.11+**
- **Gradio** - Interface web
- **pypdf** - Manipulação de PDFs
- **uv** - Gerenciador de pacotes e ambiente virtual

## 🚀 Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd pdf-merger
```

2. Instale as dependências com uv:
```bash
uv sync
```

## ▶️ Executar

```bash
uv run python main.py
```

A aplicação estará disponível em: http://127.0.0.1:7860

## 📖 Como usar

1. Clique em "Selecione os arquivos PDF" e escolha os PDFs que deseja unir
2. Confira a ordem dos arquivos no painel à direita
3. Clique em "🔗 Unir PDFs"
4. Faça o download do arquivo unido

## 📝 Licença

MIT
