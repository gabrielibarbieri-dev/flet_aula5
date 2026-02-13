import flet as ft

def main(page: ft.Page):
    mensagem = ft.Text("Escolha a opção correta!")
    resposta_correta = "Gato"

    def verificar_resposta(e):
        if e.control.content == resposta_correta:
            mensagem.value = "Parabéns" 
        else:
            mensagem.value = "Resposta errada"
            page.update()

    page.title = "Game: Adivinhe a imagem"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = "#812c94"

    page.add(
        ft.Column(
            controls=[
                ft.Text(
                    "ACERTE A RAÇA",
                    color= "#c4c47a",
                    size=24,
                    weight="bold"
                ),
                ft.Image(
                    src="images/cocker spaniel.jpg",
                    height=200
                ),
                ft.Row(
                    controls=[
                        ft.Button(
                        content="cocker spaniel",
                        bgcolor = "#dbdb70",
                        color = "white",
                        on_click=verificar_resposta
                        ),
                        ft.Button(
                        content="Springer Spaniel",
                         bgcolor = "#dbdb70",
                        color = "white",
                        on_click=verificar_resposta
                        ),
                        ft.Button(
                        content="Clumber Spaniel",
                         bgcolor = "#dbdb70",
                        color = "white",
                        on_click=verificar_resposta
                        )
                    ],
                    alignment = ft.MainAxisAlignment.CENTER,
                    wrap=True
                ), 
                mensagem
            ],
            horizontal_alignment = ft.CrossAxisAlignment.CENTER
        )
    )

ft.run(main)