import gradio as gr
from pypdf import PdfWriter
from pathlib import Path
import tempfile
import os


def merge_pdfs(pdf_files: list[str]) -> str | None:
    """Merge multiple PDF files in the order they were selected."""
    if not pdf_files:
        gr.Warning("Nenhum arquivo PDF selecionado!")
        return None

    if len(pdf_files) < 2:
        gr.Warning("Selecione pelo menos 2 arquivos PDF para juntar!")
        return None

    merger = PdfWriter()

    try:
        for pdf_path in pdf_files:
            merger.append(pdf_path)

        # Create output file
        output_path = os.path.join(tempfile.gettempdir(), "merged_output.pdf")
        merger.write(output_path)
        merger.close()

        gr.Info(
            f"PDFs unidos com sucesso! Total de {len(pdf_files)} arquivos.")
        return output_path

    except Exception as e:
        gr.Error(f"Erro ao unir PDFs: {str(e)}")
        return None


def get_file_names(pdf_files: list[str]) -> str:
    """Return a formatted list of selected files."""
    if not pdf_files:
        return "Nenhum arquivo selecionado"

    file_list = []
    for i, path in enumerate(pdf_files, 1):
        name = Path(path).name
        file_list.append(f"{i}. {name}")

    return "\n".join(file_list)


# Create Gradio interface
with gr.Blocks(title="PDF Merger") as app:
    gr.Markdown(
        """
        # 📄 PDF Merger
        ### Selecione múltiplos arquivos PDF e junte-os em um único arquivo
        
        Os arquivos serão unidos na **ordem de seleção**.
        """
    )

    with gr.Row():
        with gr.Column(scale=2):
            file_input = gr.File(
                label="Selecione os arquivos PDF",
                file_count="multiple",
                file_types=[".pdf"],
                type="filepath",
            )

        with gr.Column(scale=1):
            file_list_display = gr.Textbox(
                label="Ordem dos arquivos",
                placeholder="Os arquivos selecionados aparecerão aqui...",
                lines=10,
                interactive=False,
            )

    merge_btn = gr.Button("🔗 Unir PDFs", variant="primary", size="lg")

    output_file = gr.File(
        label="📥 Download do PDF unido",
        interactive=False,
    )

    # Event handlers
    file_input.change(
        fn=get_file_names,
        inputs=[file_input],
        outputs=[file_list_display],
    )

    merge_btn.click(
        fn=merge_pdfs,
        inputs=[file_input],
        outputs=[output_file],
    )


if __name__ == "__main__":
    app.launch(theme=gr.themes.Soft())
