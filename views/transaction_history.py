
import flet as ft


def transaction_history_view(transactions, on_back):

    transaction_cards = []

    if not transactions:
        transaction_cards.append(
            ft.Container(
                padding=25,
                bgcolor="#FFFFFF",
                border_radius=14,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.Text(
                            "No transactions yet",
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color="#173D2B",
                        ),
                        ft.Text(
                            "Your income and expenses will "
                            "appear here once recorded.",
                            size=13,
                            color="#64746A",
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
            )
        )

    else:
        # Show newest transactions first
        for transaction in reversed(transactions):

            is_income = transaction["transaction_type"] == "Income"

            amount_color = "#146B45" if is_income else "#C05A4A"

            amount_prefix = "+" if is_income else "-"

            transaction_cards.append(
                ft.Container(
                    bgcolor="#FFFFFF",
                    border_radius=14,
                    padding=16,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=5,
                                expand=True,
                                controls=[
                                    ft.Text(
                                        transaction["description"],
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color="#173D2B",
                                    ),
                                    ft.Text(
                                        transaction["category"],
                                        size=12,
                                        color="#64746A",
                                    ),
                                    ft.Text(
                                        transaction["date"],
                                        size=11,
                                        color="#89968E",
                                    ),
                                ],
                            ),
                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.END,
                                spacing=5,
                                controls=[
                                    ft.Text(
                                        transaction["transaction_type"],
                                        size=11,
                                        color=amount_color,
                                    ),
                                    ft.Text(
                                        f"{amount_prefix} R {transaction['amount']:.2f}",
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color=amount_color,
                                    ),
                                ],
                            ),
                        ],
                    ),
                )
            )

    return ft.Container(
        expand=True,
        bgcolor="#F4F7F4",
        padding=20,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=16,
            controls=[
                ft.Button(
                    "Back to Dashboard",
                    icon=ft.Icons.ARROW_BACK,
                    on_click=on_back,
                    bgcolor="#FFFFFF",
                    color="#146B45",
                ),

                ft.Text(
                    "Transaction History",
                    size=26,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                ft.Text(
                    "Review your business income and expenses.",
                    size=14,
                    color="#64746A",
                ),

                ft.Text(
                    f"Total transactions: {len(transactions)}",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color="#146B45",
                ),

                *transaction_cards,
            ],
        ),
    )
