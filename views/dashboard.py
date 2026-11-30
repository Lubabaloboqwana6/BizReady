
import flet as ft


def dashboard_view(business, on_add_transaction, on_view_history,on_readiness):

    # Load saved transactions
    from services.storage import load_transactions

    transactions = load_transactions()

    # Calculate income
    total_income = sum(
        transaction["amount"]
        for transaction in transactions
        if transaction["transaction_type"] == "Income"
    )

    # Calculate expenses
    total_expenses = sum(
        transaction["amount"]
        for transaction in transactions
        if transaction["transaction_type"] == "Expense"
    )

    # Calculate available balance
    balance = total_income - total_expenses

    return ft.Container(
        expand=True,
        bgcolor="#F4F7F4",
        padding=20,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[

                ft.Text(
                    f"Welcome back, {business.owner_name}!",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                ft.Container(
                    bgcolor="#146B45",
                    border_radius=16,
                    padding=20,
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            ft.Text(
                                "YOUR BUSINESS",
                                size=12,
                                color="#D5EBDD",
                            ),
                            ft.Text(
                                business.business_name,
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF",
                            ),
                            ft.Text(
                                business.category,
                                size=14,
                                color="#E3F2E8",
                            ),
                            ft.Text(
                                business.location,
                                size=13,
                                color="#E3F2E8",
                            ),
                        ],
                    ),
                ),

                ft.Text(
                    "Financial Overview",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                # Total income
                ft.Container(
                    bgcolor="#FFFFFF",
                    border_radius=14,
                    padding=18,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Text("Total Income", color="#64746A"),
                            ft.Text(
                                f"R {total_income:,.2f}",
                                size=25,
                                weight=ft.FontWeight.BOLD,
                                color="#146B45",
                            ),
                        ],
                    ),
                ),

                # Total expenses
                ft.Container(
                    bgcolor="#FFFFFF",
                    border_radius=14,
                    padding=18,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Text("Total Expenses", color="#64746A"),
                            ft.Text(
                                f"R {total_expenses:,.2f}",
                                size=25,
                                weight=ft.FontWeight.BOLD,
                                color="#C05A4A",
                            ),
                        ],
                    ),
                ),

                # Available balance
                ft.Container(
                    bgcolor="#FFFFFF",
                    border_radius=14,
                    padding=18,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Text(
                                "Available Balance",
                                color="#64746A",
                            ),
                            ft.Text(
                                f"R {balance:,.2f}",
                                size=25,
                                weight=ft.FontWeight.BOLD,
                                color="#173D2B",
                            ),
                        ],
                    ),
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

                ft.Button(
                    "View Transaction History",
                    icon=ft.Icons.HISTORY,
                    width=220,
                    on_click=on_view_history,
                    style=ft.ButtonStyle(
                        bgcolor="#FFFFFF",
                        color="#146B45",
                        padding=15,
                    ),
                ),
                ft.Button(
                    "Business Readiness Assessment",
                    icon=ft.Icons.CHECK_CIRCLE_OUTLINE,
                    on_click=on_readiness,
                    bgcolor="#FFFFFF",
                    color="#146B45",
                    ),

                ft.Text(
                    "Your financial overview updates "
                    "automatically when transactions are recorded.",
                    size=13,
                    color="#64746A",
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        ),
    )
