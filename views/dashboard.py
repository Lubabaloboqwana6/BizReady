
import flet as ft

from services.storage import load_transactions


def dashboard_view(business, on_add_transaction, on_view_history, on_readiness):

    # LOAD TRANSACTIONS
    transactions = load_transactions()

    # CALCULATE FINANCIAL TOTALS
    total_income = sum(
        transaction["amount"]
        for transaction in transactions
        if transaction["transaction_type"] == "Income"
    )

    total_expenses = sum(
        transaction["amount"]
        for transaction in transactions
        if transaction["transaction_type"] == "Expense"
    )

    balance = total_income - total_expenses

    # FINANCIAL CARD
    def financial_card(title, amount, icon, color, col_size):

        return ft.Container(
            col=col_size,
            bgcolor="#FFFFFF",
            border_radius=14,
            padding=18,
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Row(
                        controls=[
                            ft.Icon(
                                icon,
                                color=color,
                                size=22,
                            ),
                            ft.Text(
                                title,
                                size=14,
                                color="#64746A",
                            ),
                        ],
                    ),
                    ft.Text(
                        f"R {amount:,.2f}",
                        size=23,
                        weight=ft.FontWeight.BOLD,
                        color=color,
                    ),
                ],
            ),
        )

    # DASHBOARD LAYOUT
    return ft.Container(
        expand=True,
        bgcolor="#F4F7F4",
        padding=20,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[

                # WELCOME HEADER
                ft.Column(
                    spacing=5,
                    controls=[
                        ft.Text(
                            f"Welcome back, {business.owner_name}!",
                            size=23,
                            weight=ft.FontWeight.BOLD,
                            color="#173D2B",
                        ),
                        ft.Text(
                            "Here is how your business is doing.",
                            size=14,
                            color="#64746A",
                        ),
                    ],
                ),

                # BUSINESS PROFILE CARD
                ft.Container(
                    bgcolor="#146B45",
                    border_radius=16,
                    padding=22,
                    content=ft.Column(
                        spacing=9,
                        controls=[
                            ft.Text(
                                "YOUR BUSINESS",
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color="#D5EBDD",
                            ),
                            ft.Text(
                                business.business_name,
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF",
                            ),
                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        ft.Icons.CATEGORY_OUTLINED,
                                        size=16,
                                        color="#E3F2E8",
                                    ),
                                    ft.Text(
                                        business.category,
                                        size=14,
                                        color="#E3F2E8",
                                    ),
                                ],
                            ),
                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        ft.Icons.LOCATION_ON_OUTLINED,
                                        size=16,
                                        color="#E3F2E8",
                                    ),
                                    ft.Text(
                                        business.location,
                                        size=13,
                                        color="#E3F2E8",
                                    ),
                                ],
                            ),
                        ],
                    ),
                ),

                # FINANCIAL OVERVIEW
                ft.Column(
                    spacing=5,
                    controls=[
                        ft.Text(
                            "Financial Overview",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color="#173D2B",
                        ),
                        ft.Text(
                            "Your business financial snapshot",
                            size=13,
                            color="#64746A",
                        ),
                    ],
                ),

                # AVAILABLE BALANCE
                ft.Container(
                    bgcolor="#FFFFFF",
                    border_radius=14,
                    padding=20,
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        ft.Icons.ACCOUNT_BALANCE_WALLET_OUTLINED,
                                        color="#146B45",
                                        size=23,
                                    ),
                                    ft.Text(
                                        "Available Balance",
                                        size=14,
                                        color="#64746A",
                                    ),
                                ],
                            ),
                            ft.Text(
                                f"R {balance:,.2f}",
                                size=29,
                                weight=ft.FontWeight.BOLD,
                                color="#146B45",
                            ),
                            ft.Text(
                                "Income minus expenses",
                                size=12,
                                color="#64746A",
                            ),
                        ],
                    ),
                ),

                # INCOME AND EXPENSE CARDS
                ft.ResponsiveRow(
                    spacing=12,
                    run_spacing=12,
                    controls=[
                        financial_card(
                            "Total Income",
                            total_income,
                            ft.Icons.TRENDING_UP,
                            "#146B45",
                            {"xs": 12, "sm": 6, "md": 6},
                        ),

                        financial_card(
                            "Total Expenses",
                            total_expenses,
                            ft.Icons.TRENDING_DOWN,
                            "#C05A4A",
                            {"xs": 12, "sm": 6, "md": 6},
                        ),
                    ],
                ),

                # QUICK ACTION
                ft.Column(
                    spacing=10,
                    controls=[
                        ft.Text(
                            "Quick Action",
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color="#173D2B",
                        ),

                        ft.Button(
                            "Record a Transaction",
                            icon=ft.Icons.ADD,
                            width=220,
                            on_click=on_add_transaction,
                            style=ft.ButtonStyle(
                                bgcolor="#146B45",
                                color="#FFFFFF",
                                padding=15,
                            ),
                        ),
                    ],
                ),

                # FOOTER
                ft.Text(
                    "BizReady helps you keep track of your "
                    "business finances and readiness.",
                    size=12,
                    color="#64746A",
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        ),
    )
