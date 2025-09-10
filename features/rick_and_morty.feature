Feature: Landing page of Rick and Morty API Page

    Scenario: See characters returned on page
        Given I am on the Rick and Morty API homepage
        Then I should see 6 random character names on the page

    Scenario: Documentation Page is working
        Given I am on the Rick and Morty API homepage
        When I click the "Docs" navigation option
        Then I see the "Documentation" page title
        And I see the "GraphQL" subheading