
import flet as ft


def business_setup_view(on_continue):

    business_name = ft.TextField(
        label="Business name",
        hint_text="e.g. Thando's Catering",
        border_radius=10,
    )

    owner_name = ft.TextField(
        label="Owner's name",
        hint_text="Enter your full name",
        border_radius=10,
    )

    category = ft.Dropdown(
        label="Business category",
        options=[
            ft.dropdown.Option("Food & Catering"),
            ft.dropdown.Option("Retail"),
            ft.dropdown.Option("Beauty & Wellness"),
            ft.dropdown.Option("Agriculture"),
            ft.dropdown.Option("Technology"),
            ft.dropdown.Option("Other"),
        ],
    )

    location = ft.TextField(
        label="Business location",
        hint_text="e.g. Tsitsikamma",
        border_radius=10,
    )

    registration = ft.Dropdown(
        label="Is your business registered?",
        options=[
            ft.dropdown.Option("Yes"),
            ft.dropdown.Option("No"),
        ],
    )

    error_message = ft.Text(
        color="#C62828",
        size=13,
    )

    def submit_form(e):
        if (
            not business_name.value
            or not owner_name.value
            or not category.value
            or not location.value
            or not registration.value
        ):
            error_message.value = "Please complete all fields."
            error_message.update()
            return

        business_details = {
            "business_name": business_name.value,
            "owner_name": owner_name.value,
            "category": category.value,
            "location": location.value,
            "is_registered": registration.value == "Yes",
        }

        on_continue(business_details)

    return ft.Container(
        expand=True,
        bgcolor="#F4F7F4",
        padding=24,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[
                ft.Text(
                    "Let's set up your business",
                    size=27,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                ft.Text(
                    "Tell us a little about your business "
                    "to get started.",
                    size=15,
                    color="#64746A",
                ),

                business_name,
                owner_name,
                category,
                location,
                registration,
                error_message,

                ft.Button(
                    "Continue",
                    width=220,
                    on_click=submit_form,
                    style=ft.ButtonStyle(
                        bgcolor="#146B45",
                        color="#FFFFFF",
                        padding=16,
                    ),
                ),
            ],
        ),
    )
