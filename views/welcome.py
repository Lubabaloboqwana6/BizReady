import flet as ft


def welcome_view(on_get_started):
    return ft.Container(
        expand=True,
        bgcolor="#F4F7F4",
        padding=24,
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=22,
            controls=[
                # BizReady logo
                ft.Container(
                    width=90,
                    height=90,
                    bgcolor="#146B45",
                    border_radius=24,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Text(
                        "B",
                        size=48,
                        weight=ft.FontWeight.BOLD,
                        color="#FFFFFF",
                    ),
                ),

                # App name
                ft.Text(
                    "BizReady",
                    size=34,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                # Tagline
                ft.Text(
                    "Your business journey starts here.",
                    size=16,
                    color="#64746A",
                    text_align=ft.TextAlign.CENTER,
                ),

                ft.Container(height=12),

                # Introduction
                ft.Text(
                    "Manage your money, organise your business, "
                    "and track your progress — all in one place.",
                    size=16,
                    color="#405348",
                    text_align=ft.TextAlign.CENTER,
                ),

                ft.Container(height=18),

                # Get Started button
                ft.Button(
                    "Get Started",
                    on_click=on_get_started,
                    width=220,
                    style=ft.ButtonStyle(
                        bgcolor="#146B45",
                        color="#FFFFFF",
                        padding=18,
                    ),
                ),
            ],
        ),
    )