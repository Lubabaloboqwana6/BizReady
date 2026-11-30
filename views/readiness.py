
import flet as ft

from services.storage import save_readiness, load_readiness


def readiness_view(page, business, on_back):

    # Assessment questions
    questions = [
        {
            "title": "Business bank account",
            "description": "Do you have a separate bank account for your business?",
            "key": "bank_account",
        },
        {
            "title": "Financial records",
            "description": "Do you keep records of your income and expenses?",
            "key": "financial_records",
        },
        {
            "title": "Business pricing",
            "description": "Have you calculated the prices of your products or services?",
            "key": "business_pricing",
        },
        {
            "title": "Marketing",
            "description": "Do you have a way to promote your business?",
            "key": "marketing",
        },
        {
            "title": "Customer management",
            "description": "Do you keep track of your customers and their orders?",
            "key": "customer_management",
        },
    ]

    # Load previously saved answers
    saved_answers = load_readiness()

    # Check business registration
    registration_completed = business.is_registered

    # Create checkbox controls
    checkboxes = []

    assessment_cards = []

    for question in questions:

        checkbox = ft.Checkbox(
            label=question["title"],
            value=saved_answers.get(question["key"], False),
            active_color="#146B45",
        )

        checkboxes.append({
            "control": checkbox,
            "key": question["key"],
        })

        assessment_cards.append(
            ft.Container(
                bgcolor="#FFFFFF",
                border_radius=12,
                padding=16,
                content=ft.Column(
                    spacing=8,
                    controls=[
                        checkbox,
                        ft.Text(
                            question["description"],
                            size=13,
                            color="#64746A",
                        ),
                    ],
                ),
            )
        )

    # Registration status
    registration_status = (
        "Completed" if registration_completed
        else "Not completed"
    )

    registration_color = (
        "#146B45" if registration_completed
        else "#C05A4A"
    )

    registration_card = ft.Container(
        bgcolor="#FFFFFF",
        border_radius=12,
        padding=16,
        content=ft.Column(
            spacing=8,
            controls=[
                ft.Text(
                    "Business registration",
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),
                ft.Text(
                    "Is your business officially registered?",
                    size=13,
                    color="#64746A",
                ),
                ft.Text(
                    registration_status,
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color=registration_color,
                ),
            ],
        ),
    )

    # Score display
    score_text = ft.Text(
        "0%",
        size=32,
        weight=ft.FontWeight.BOLD,
        color="#146B45",
    )

    progress_bar = ft.ProgressBar(
        value=0,
        color="#146B45",
        bgcolor="#DCE7DF",
    )

    completed_text = ft.Text(
        "0 of 6 areas completed",
        size=13,
        color="#64746A",
    )

    feedback_text = ft.Text(
        "",
        size=13,
        color="#64746A",
    )

    # Update score and save answers
    def update_score(e=None):

        completed = 0

        if registration_completed:
            completed += 1

        answers = {}

        for item in checkboxes:

            is_checked = item["control"].value

            answers[item["key"]] = is_checked

            if is_checked:
                completed += 1

        # Save assessment answers
        save_readiness(answers)

        # Calculate score
        total_questions = 6
        score = completed / total_questions

        score_text.value = f"{score * 100:.0f}%"
        progress_bar.value = score

        completed_text.value = (
            f"{completed} of {total_questions} areas completed"
        )

        # Provide feedback
        if score == 1:
            feedback_text.value = (
                "Excellent! Your business has completed "
                "all the readiness checks."
            )

        elif score >= 0.7:
            feedback_text.value = (
                "Good progress! You are getting closer "
                "to being business ready."
            )

        elif score >= 0.4:
            feedback_text.value = (
                "You are making progress. Keep working "
                "on the remaining areas."
            )

        else:
            feedback_text.value = (
                "There is still work to do. Start with "
                "the essential areas above."
            )

        page.update()

    # Connect checkbox events
    for item in checkboxes:
        item["control"].on_change = update_score

    # Calculate initial score using saved answers
    completed = 1 if registration_completed else 0

    for item in checkboxes:
        if item["control"].value:
            completed += 1

    initial_score = completed / 6

    score_text.value = f"{initial_score * 100:.0f}%"
    progress_bar.value = initial_score

    completed_text.value = (
        f"{completed} of 6 areas completed"
    )

    if initial_score == 1:
        feedback_text.value = (
            "Excellent! Your business has completed "
            "all the readiness checks."
        )
    elif initial_score >= 0.7:
        feedback_text.value = (
            "Good progress! You are getting closer "
            "to being business ready."
        )
    elif initial_score >= 0.4:
        feedback_text.value = (
            "You are making progress. Keep working "
            "on the remaining areas."
        )
    else:
        feedback_text.value = (
            "There is still work to do. Start with "
            "the essential areas above."
        )

    # Return assessment screen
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
                    on_click=on_back,
                ),

                ft.Text(
                    "Business Readiness",
                    size=26,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                ft.Text(
                    "Check how prepared your business is "
                    "for growth and success.",
                    size=14,
                    color="#64746A",
                ),

                ft.Container(
                    bgcolor="#FFFFFF",
                    border_radius=14,
                    padding=20,
                    content=ft.Column(
                        spacing=12,
                        controls=[
                            ft.Text(
                                "Your readiness score",
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                color="#173D2B",
                            ),
                            score_text,
                            progress_bar,
                            completed_text,
                            feedback_text,
                        ],
                    ),
                ),

                ft.Text(
                    "Business essentials",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color="#173D2B",
                ),

                registration_card,

                *assessment_cards,
            ],
        ),
    )
