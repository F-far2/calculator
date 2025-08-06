import flet as ft

def main(page: ft.Page):
    page.title = "เครื่องคิดเลข"
    page.window_width = 300
    page.window_height = 400
    page.window_resizable = False

    expression = ft.TextField(value="", text_align="right", read_only=True, width=280)

    def button_click(e):
        if e.control.text == "=":
            try:
                expression.value = str(eval(expression.value))
            except:
                expression.value = "ข้อผิดพลาด"
        elif e.control.text == "C":
            expression.value = ""
        else:
            expression.value += e.control.text
        page.update()

    buttons = [
        ["1", "2", "3", "+"],
        ["4", "5", "6", "-"],
        ["7", "8", "9", "*"],
        ["C", "0", "=", "/"],
    ]

    rows = []
    for row in buttons:
        row_buttons = []
        for btn_text in row:
            row_buttons.append(
                ft.ElevatedButton(
                    text=btn_text,
                    width=60,
                    height=60,
                    on_click=button_click
                )
            )
        rows.append(ft.Row(row_buttons, alignment="center"))

    page.add(
        ft.Column(
            [
                expression,
                ft.Divider(),
                *rows
            ],
            alignment="center",
            horizontal_alignment="center"
        )
    )

ft.app(target=main)
