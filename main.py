
import flet as ft

from views.welcome import welcome_view
from views.business_setup import business_setup_view
from views.dashboard import dashboard_view
from views.money_tracker import money_tracker_view
from views.transaction_history import transaction_history_view
from views.readiness import readiness_view

from models.business import Business
from models.transaction import Transaction

from services.storage import (
    save_business,
    load_business,
    save_transaction,
    load_transactions,
)


def main(page: ft.Page):

    # PAGE SETTINGS
    page.title = "BizReady"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#F4F7F4"
    page.padding = 0

    business = None
    selected_index = 0

    # NAVIGATION BAR
    def create_navigation_bar():

        return ft.NavigationBar(
            selected_index=selected_index,
            on_change=change_navigation,
            bgcolor="#FFFFFF",
            indicator_color="#DCEFE3",
            destinations=[
                ft.NavigationBarDestination(
                    icon=ft.Icons.HOME_OUTLINED,
                    label="Home",
                ),
                ft.NavigationBarDestination(
                    icon=ft.Icons.ACCOUNT_BALANCE_WALLET_OUTLINED,
                    label="Money",
                ),
                ft.NavigationBarDestination(
                    icon=ft.Icons.HISTORY,
                    label="History",
                ),
                ft.NavigationBarDestination(
                    icon=ft.Icons.CHECK_CIRCLE_OUTLINE,
                    label="Readiness",
                ),
            ],
        )

    # SHOW MAIN APPLICATION
    def show_main_app(index=0):

        nonlocal selected_index

        if business is None:
            return

        selected_index = index

        # Keep navigation visible across the main app.
        page.navigation_bar = create_navigation_bar()

        # Clear the current screen.
        page.clean()

        # HOME TAB
        if selected_index == 0:

            page.add(
                dashboard_view(
                    business,
                    lambda e: show_main_app(1),
                    lambda e: show_main_app(2),
                    lambda e: show_main_app(3),
                )
            )

        # MONEY TRACKER TAB
        elif selected_index == 1:

            page.add(
                money_tracker_view(
                    save_transaction_details,
                    lambda e: show_main_app(0),
                )
            )

        # TRANSACTION HISTORY TAB
        elif selected_index == 2:

            transactions = load_transactions()

            page.add(
                transaction_history_view(
                    transactions,
                    lambda e: show_main_app(0),
                )
            )

        # BUSINESS READINESS TAB
        elif selected_index == 3:

            page.add(
                readiness_view(
                    page,
                    business,
                    lambda e: show_main_app(0),
                )
            )

        page.update()

    # NAVIGATION BAR EVENT
    def change_navigation(e):

        selected_tab = e.control.selected_index
        show_main_app(selected_tab)

    # GET STARTED
    def get_started(e):

        page.navigation_bar = None
        page.clean()

        page.add(
            business_setup_view(save_business_details)
        )

        page.update()

    # SAVE BUSINESS DETAILS
    def save_business_details(details):

        nonlocal business

        business = Business(
            details["business_name"],
            details["owner_name"],
            details["category"],
            details["location"],
            details["is_registered"],
        )

        save_business(business)

        print("Business saved successfully!")

        show_main_app(0)

    # SAVE TRANSACTION
    def save_transaction_details(details):

        transaction = Transaction(
            details["description"],
            details["transaction_type"],
            details["amount"],
            details["category"],
        )

        save_transaction(transaction)

        print("Transaction saved successfully!")

        show_main_app(0)

    # START APPLICATION
    saved_business = load_business()

    if saved_business:

        business = Business(
            saved_business["business_name"],
            saved_business["owner_name"],
            saved_business["category"],
            saved_business["location"],
            saved_business["is_registered"],
        )

        show_main_app(0)

        print("Saved business profile loaded successfully!")

    else:

        page.navigation_bar = None

        page.add(
            welcome_view(get_started)
        )


ft.run(main)
