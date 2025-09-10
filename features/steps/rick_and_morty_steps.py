from behave import given, when, then
from pages.rick_and_morty_page import RickAndMortyPage

@given('I am on the Rick and Morty API homepage')
def step_given_on_rick_and_morty_homepage(context):
    context.rick_and_morty_page = RickAndMortyPage(context.driver)
    context.rick_and_morty_page.navigate_to_homepage()


@then('I should see 6 random character names on the page')
def step_see_six_names_on_homepage(context):
    character_names = context.rick_and_morty_page.get_character_names()
    actual_count = len(character_names)

    print("\nFound the following character names:")
    for name in character_names:
        print(f"- {name}")

    expected_count = 6
    assert actual_count == expected_count, f"Expected {expected_count} names, but found {actual_count}."


@when('I click the "{nav_option}" navigation option')
def step_click_navigation_option(context, nav_option):
    context.rick_and_morty_page.click_nav_option(nav_option)


@then('I see the "{page_title}" page title')
def step_see_page_title(context, page_title):
    context.rick_and_morty_page.assert_page_title_visible(page_title)


@then('I see the "{subheading}" subheading')
def step_see_page_subheading(context, subheading):
    context.rick_and_morty_page.assert_page_subheading_visible(subheading)
