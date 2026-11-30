
import flet as ft


def transaction_history_view(transactions, on_back):

    # CALCULATE TOTALS
    total_income = sum(
        float(transaction["amount"])
        for transaction in transactions
        if transaction["transaction_type"] == "Income"
    )

    total_expenses = sum(
        float(transaction["amount"])
        for transaction in transactions
        if transaction["transaction_type"] == "Expense"
    )

    # SUMMARY CARD
    def summary_card(title, amount, color, icon, col_size):

        return ft.Container(
            col=col_size,
            bgcolor="#FFFFFF",
            border_radius=14,
            padding=16,
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Icon(
                        icon,
                        color=color,
                        size=22,
                    ),
                    ft.Text(
                        title,
                        size=13,
                        color="#64746A",
                    ),
                    ft.Text(
                        f"R {amount:,.2f}",
                        size=19,
                        weight=ft.FontWeight.BOLD,
                        color=color,
                    ),
                ],
            ),
        )

    # TRANSACTION CARDS
    transaction_cards = []

    if not transactions:

        transaction_cards.append(
            ft.Container(
                bgcolor="#FFFFFF",
                border_radius=14,
                padding=25,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=12,
                    controls=[
                        ft.Icon(
                            ft.Icons.RECEIPT_LONG_OUTLINED,
                            size=40,
                            color="#89968E",
                        ),
                        ft.Text(
                            "No transactions yet",
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color="#173D2B",
                        ),
                        ft.Text(
                            "Your recorded income and expenses "
                            "will appear here.",
                            size=13,
                            color="#64746A",
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
            )
        )

    else:

        # SHOW NEWEST TRANSACTIONS FIRST
        for transaction in reversed(transactions):

            is_income = (
                transaction["transaction_type"] == "Income"
            )

            amount_color = (
                "#146B45" if is_income else "#C05A4A"
            )

            amount_prefix = "+" if is_income else "-"

            transaction_icon = (
                ft.Icons.TRENDING_UP
                if is_income
                else ft.Icons.TRENDING_DOWN
            )

            transaction_cards.append(
                ft.Container(
                    bgcolor="#FFFFFF",
                    border_radius=14,
                    padding=16,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        controls=[

                            # TRANSACTION INFORMATION
                            ft.Row(
                                expand=True,
                                spacing=12,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Container(
                                        width=42,
                                        height=42,
                                        border_radius=12,
                                        bgcolor=(
                                            "#E5F2E9"
                                            if is_income
                                            else "#FCEBE8"
                                        ),
                                        alignment=ft.Alignment.CENTER,
                                        content=ft.Icon(
                                            transaction_icon,
                                            color=amount_color,
                                            size=21,
                                        ),
                                    ),

                                    ft.Column(
                                        expand=True,
                                        spacing=4,
                                        controls=[
                                            ft.Text(
                                                transaction["description"],
                                                size=14,
                                                weight=ft.FontWeight.BOLD,
                                                color="#173D2B",
                                                max_lines=2,
                                                overflow=ft.TextOverflow.ELLIPSIS,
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
                                ],
                            ),

                            # TRANSACTION AMOUNT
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
                                        f"{amount_prefix} R {float(transaction['amount']):,.2f}",
                                        size=14,
                                        weight=ft.FontWeight.BOLD,
                                        color=amount_color,
                                    ),
                                ],
                            ),
                        ],
                    ),
                )
            )

    # PAGE LAYOUT
    return ft.Container(
        expand=True,
        bgcolor="#F4F7F4",
        padding=20,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[

                # HEADER
                ft.Column(
                    spacing=5,
                    controls=[
                        ft.Text(
                            "Transaction History",
                            size=25,
                            weight=ft.FontWeight.BOLD,
                            color="#173D2B",
                        ),
                        ft.Text(
                            "Review your business income and expenses.",
                            size=14,
                            color="#64746A",
                        ),
                    ],
                ),

                # TRANSACTION COUNT
                ft.Container(
                    bgcolor="#E5F2E9",
                    border_radius=12,
                    padding=15,
                    content=ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.RECEIPT_LONG_OUTLINED,
                                color="#146B45",
                                size=22,
                            ),
                            ft.Text(
                                f"{len(transactions)} transaction(s) recorded",
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color="#173D2B",
                            ),
                        ],
                    ),
                ),

                # FINANCIAL SUMMARY
                ft.Text(
                    "Financial Summary",
                    size=19,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                ft.ResponsiveRow(
                    spacing=10,
                    run_spacing=10,
                    controls=[
                        summary_card(
                            "Total Income",
                            total_income,
                            "#146B45",
                            ft.Icons.TRENDING_UP,
                            {"xs": 12, "sm": 6, "md": 6},
                        ),

                        summary_card(
                            "Total Expenses",
                            total_expenses,
                            "#C05A4A",
                            ft.Icons.TRENDING_DOWN,
                            {"xs": 12, "sm": 6, "md": 6},
                        ),
                    ],
                ),

                # TRANSACTION LIST
                ft.Text(
                    "Recent Transactions",
                    size=19,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                *transaction_cards,

                # BACK BUTTON
                ft.OutlinedButton(
                    "Back to Home",
                    icon=ft.Icons.ARROW_BACK,
                    on_click=on_back,
                    style=ft.ButtonStyle(
                        color="#146B45",
                    ),
                ),
            ],
        ),
    )
