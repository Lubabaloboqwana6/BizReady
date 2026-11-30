
import math
import flet as ft


def money_tracker_view(on_save, on_back):

    # TRANSACTION TYPE
    transaction_type = ft.Dropdown(
        label="Transaction type",
        value="Income",
        options=[
            ft.dropdown.Option("Income"),
            ft.dropdown.Option("Expense"),
        ],
        border_radius=10,
    )

    # DESCRIPTION
    description = ft.TextField(
        label="Description",
        hint_text="e.g. Catering order",
        border_radius=10,
        border_color="#D5DED7",
        focused_border_color="#146B45",
    )

    # AMOUNT
    amount = ft.TextField(
        label="Amount (R)",
        hint_text="e.g. 1500",
        border_radius=10,
        border_color="#D5DED7",
        focused_border_color="#146B45",
    )

    # CATEGORY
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
        border_radius=10,
    )

    # ERROR MESSAGE
    error_message = ft.Text(
        color="#C62828",
        size=13,
        visible=False,
    )

    # VALIDATE AND SAVE TRANSACTION
    def submit_transaction(e):

        description_value = (
            description.value.strip()
            if description.value
            else ""
        )

        amount_value = (
            amount.value.strip()
            if amount.value
            else ""
        )

        if (
            not description_value
            or not amount_value
            or not category.value
            or not transaction_type.value
        ):
            error_message.value = "Please complete all fields."
            error_message.visible = True
            error_message.update()
            return

        try:
            transaction_amount = float(amount_value)

        except ValueError:
            error_message.value = "Please enter a valid amount."
            error_message.visible = True
            error_message.update()
            return

        if not math.isfinite(transaction_amount):
            error_message.value = "Please enter a valid amount."
            error_message.visible = True
            error_message.update()
            return

        if transaction_amount <= 0:
            error_message.value = "Amount must be greater than zero."
            error_message.visible = True
            error_message.update()
            return

        # PREPARE TRANSACTION DATA
        transaction_details = {
            "description": description_value,
            "transaction_type": transaction_type.value,
            "amount": transaction_amount,
            "category": category.value,
        }

        # SAVE TRANSACTION
        on_save(transaction_details)

    # PAGE LAYOUT
    return ft.Container(
        expand=True,
        bgcolor="#F4F7F4",
        padding=20,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[

                # HEADER
                ft.Column(
                    spacing=6,
                    controls=[
                        ft.Text(
                            "Money Tracker",
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color="#173D2B",
                        ),
                        ft.Text(
                            "Record the money coming into "
                            "and going out of your business.",
                            size=14,
                            color="#64746A",
                        ),
                    ],
                ),

                # INFORMATION CARD
                ft.Container(
                    bgcolor="#E5F2E9",
                    border_radius=12,
                    padding=16,
                    content=ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.INFO_OUTLINE,
                                color="#146B45",
                                size=24,
                            ),
                            ft.Container(
                                expand=True,
                                content=ft.Text(
                                    "Keep your records updated "
                                    "to understand your business "
                                    "financial position.",
                                    size=13,
                                    color="#173D2B",
                                ),
                            ),
                        ],
                    ),
                ),

                # TRANSACTION FORM
                ft.Container(
                    bgcolor="#FFFFFF",
                    border_radius=16,
                    padding=20,
                    content=ft.Column(
                        spacing=16,
                        controls=[

                            ft.Text(
                                "Transaction Details",
                                size=19,
                                weight=ft.FontWeight.BOLD,
                                color="#173D2B",
                            ),

                            ft.Text(
                                "Select the transaction type first.",
                                size=13,
                                color="#64746A",
                            ),

                            transaction_type,

                            description,

                            amount,

                            category,

                            error_message,

                            # SAVE BUTTON
                            ft.Button(
                                "Save Transaction",
                                icon=ft.Icons.SAVE_OUTLINED,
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
                ),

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
