                                          
import flet as ft

def main(page: ft.Page):
    page.title = "Interface com OS"
    page.theme_mode = "dark"

    
    # Função para criar pastas
    def criar_pasta(e):
        texto = texto_recebido.value
        try:
            os.mkdir(texto)
            informativo.value = f"Pasta criada: '{texto}'"
        except FileExistsError:
            informativo.value = f"A pasta '{texto}' já existe."
        page.update()
    
    # Função para criar arquivos
    def criar_arquivo(e):
        texto = texto_recebido.value
        try:


            open(texto, "w").close()
            informativo.value = f"Arquivo criado: '{texto}'"
        except Exception as erro:
            informativo.value = f"Erro: {erro}"
        page.update()

    # Campos e botões
    texto_recebido = ft.TextField(label="Escreva o nome do arquivo/pasta...")
    botao_pasta = ft.ElevatedButton("CRIAR PASTA", bgcolor="PURPLE", color="WHITE", width=200, on_click=criar_pasta)
    botao_arquivo = ft.ElevatedButton("CRIAR ARQUIVO", bgcolor="CYAN", color="BLACK", width=200, on_click=criar_arquivo)
    informativo = ft.Text("", size=20, color="white")

    # Layout
    page.add(
        ft.Row([texto_recebido], alignment="center"),
        ft.Row([botao_pasta, botao_arquivo], alignment="center"),
        ft.Row([informativo], alignment="center")
    )

ft.app(target=main)