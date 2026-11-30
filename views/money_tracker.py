import flet as ft


def money_tracker_view(on_save, on_back):

    transaction_type = ft.Dropdown(
        label="Transaction type",
        value="Income",
        options=[
            ft.dropdown.Option("Income"),
            ft.dropdown.Option("Expense"),
        ],
    )

    description = ft.TextField(
        label="Description",
        hint_text="e.g. Catering order",
        border_radius=10,
    )

    amount = ft.TextField(
        label="Amount (R)",
        hint_text="e.g. 1500",
        border_radius=10,
    )

    category = ft.Dropdown(
        label="Category",
        options=[
            ft.dropdown.Option("Sales"),
            ft.dropdown.Option("Services"),
            ft.dropdown.Option("Stock"),
            ft.dropdown.Option("Transport"),
            ft.dropdown.Option("Rent"),
            ft.dropdown.Option("Utilities"),
            ft.dropdown.Option("Other"),
        ],
    )

    error_message = ft.Text(
        color="#C62828",
        size=13,
    )

    def submit_transaction(e):

        if (
            not description.value
            or not amount.value
            or not category.value
            or not transaction_type.value
        ):
            error_message.value = "Please complete all fields."
            error_message.update()
            return

        try:
            transaction_amount = float(amount.value)
        except ValueError:
            error_message.value = "Please enter a valid amount."
            error_message.update()
            return

        if transaction_amount <= 0:
            error_message.value = "Amount must be greater than zero."
            error_message.update()
            return

        transaction_details = {
            "description": description.value,
            "transaction_type": transaction_type.value,
            "amount": transaction_amount,
            "category": category.value,
        }

        on_save(transaction_details)

    return ft.Container(
        expand=True,
        bgcolor="#F4F7F4",
        padding=24,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[

                ft.Button(
                    "Back to Dashboard",
                    icon=ft.Icons.ARROW_BACK,
                    on_click=on_back,
                    bgcolor="#FFFFFF",
                    color="#146B45",
                ),

                ft.Text(
                    "Money Tracker",
                    size=27,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                ft.Text(
                    "Keep track of the money coming "
                    "into and going out of your business.",
                    size=15,
                    color="#64746A",
                ),

                transaction_type,
                description,
                amount,
                category,
                error_message,

                ft.Button(
                    "Save Transaction",
                    width=220,
                    on_click=submit_transaction,
                    style=ft.ButtonStyle(
                        bgcolor="#146B45",
                        color="#FFFFFF",
                        padding=16,
                    ),
                ),
            ],
        ),
    )