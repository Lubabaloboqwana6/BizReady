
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

    # ---------------------------------
    # PAGE SETTINGS
    # ---------------------------------

    page.title = "BizReady"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#F4F7F4"
    page.padding = 0

    business = None

    # ---------------------------------
    # WELCOME SCREEN
    # ---------------------------------

    def get_started(e):

        page.clean()
        page.add(
            business_setup_view(save_business_details)
        )

    # ---------------------------------
    # SAVE BUSINESS DETAILS
    # ---------------------------------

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

        page.clean()
        page.add(
            dashboard_view(
                business,
                open_money_tracker,
                open_transaction_history,
                open_readiness,
            )
        )

    # ---------------------------------
    # OPEN DASHBOARD
    # ---------------------------------

    def open_dashboard(e=None):

        nonlocal business

        # Load saved business details if necessary
        if business is None:

            business_data = load_business()

            if business_data:

                business = Business(
                    business_data["business_name"],
                    business_data["owner_name"],
                    business_data["category"],
                    business_data["location"],
                    business_data["is_registered"],
                )

        if business is not None:

            page.clean()
            page.add(
                dashboard_view(
                    business,
                    open_money_tracker,
                    open_transaction_history,
                    open_readiness,
                )
            )

    # ---------------------------------
    # OPEN MONEY TRACKER
    # ---------------------------------

    def open_money_tracker(e=None):

        page.clean()
        page.add(
            money_tracker_view(save_transaction_details)
        )

    # ---------------------------------
    # SAVE TRANSACTION
    # ---------------------------------

    def save_transaction_details(details):

        transaction = Transaction(
            details["description"],
            details["transaction_type"],
            details["amount"],
            details["category"],
        )

        save_transaction(transaction)

        print("Transaction saved successfully!")
        print("All transactions:", load_transactions())

        # Return to dashboard
        open_dashboard()

    # ---------------------------------
    # OPEN TRANSACTION HISTORY
    # ---------------------------------

    def open_transaction_history(e=None):

        transactions = load_transactions()

        page.clean()
        page.add(
            transaction_history_view(transactions)
        )

    # ---------------------------------
    # OPEN BUSINESS READINESS
    # ---------------------------------

    def open_readiness(e=None):

        page.clean()

        page.add(
            readiness_view(
                page,
                business,
                open_dashboard,
        )
    )

    # ---------------------------------
    # START APPLICATION
    # ---------------------------------

    page.add(
        welcome_view(get_started)
    )


ft.run(main)
