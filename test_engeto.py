import pytest
from playwright.sync_api import Page, expect


@pytest.fixture
def page(browser):
    """Fixture that provides a new browser page for each test."""
    page = browser.new_page()
    yield page
    page.close()


class TestEngetoWebsite:
    """Automated test suite for Engeto.cz using Playwright framework.
    
    Tests cover:
    - Homepage functionality and page title
    - Course overview page and course cards
    - Individual course pages
    - Learning portal button and navigation
    - Social media links existence and validity
    """

    def test_homepage_loads_with_correct_title(self, page: Page):
        """Verify that the homepage loads with the correct title and main heading.
        
        Navigates to engeto.cz homepage and validates:
        - Page title matches expected value
        - Main heading (h1) is visible
        """
        page.goto("https://www.engeto.cz")
        page.wait_for_load_state("networkidle")
        
        expected_title = "Kurzy programování a dalších IT technologií | ENGETO"
        expect(page).to_have_title(expected_title)
        
        main_heading = page.locator("h1").first
        assert main_heading.is_visible(), "Main heading should be visible on homepage"

    def test_courses_overview_page_loads(self, page: Page):
        """Verify that the courses overview page loads and displays course cards.
        
        Tests:
        - Navigation to courses overview page (prehled-kurzu)
        - Page URL is correct
        - Course cards are displayed on the page
        - Page contains at least one heading
        """
        page.goto("https://engeto.cz/prehled-kurzu/")
        page.wait_for_load_state("networkidle")
        
        expect(page).to_have_url("https://engeto.cz/prehled-kurzu/")
        
        course_cards = page.locator("[class*='card'], [class*='course'], article")
        assert course_cards.count() > 0, "Courses page should contain course cards"
        
        page_heading = page.locator("h1")
        assert page_heading.count() > 0, "Courses page should have a heading"

    def test_python_akademie_course_page_loads(self, page: Page):
        """Verify that the Python Akademie course page loads successfully.
        
        Validates:
        - Navigation to Python Academy page
        - URL contains 'python-akademie'
        - Main heading contains 'Python'
        - Course content is visible
        """
        page.goto("https://engeto.cz/python-akademie/")
        page.wait_for_load_state("networkidle")
        
        assert "python-akademie" in page.url, "Should be on Python Academy page"
        
        python_heading = page.locator("h1")
        heading_text = python_heading.first.text_content()
        assert "Python" in heading_text, f"Course title should contain 'Python', got: {heading_text}"
        
        page_content = page.locator("main, article, section").first
        assert page_content.is_visible(), "Course content should be visible"

    def test_learning_portal_button_navigates(self, page: Page):
        """Verify that the learning portal button is visible and navigates correctly.
        
        Tests:
        - Learning portal link exists on homepage
        - At least one portal link is visible
        - Link contains 'Výukový portál' text
        - Link href points to https://portal.engeto.com/
        """
        page.goto("https://www.engeto.cz")
        page.wait_for_load_state("networkidle")
        
        portal_links = page.locator("a[href*='portal.engeto.com']")
        assert portal_links.count() > 0, "Portal links should exist on the page"
        
        visible_portal_link = None
        for i in range(portal_links.count()):
            if portal_links.nth(i).is_visible():
                visible_portal_link = portal_links.nth(i)
                break
        
        assert visible_portal_link is not None, "At least one portal link should be visible"
        
        link_text = visible_portal_link.text_content()
        assert "Výukový portál" in link_text or "portál" in link_text.lower(), "Portal link should contain portal text"
        
        href = visible_portal_link.get_attribute("href")
        assert href == "https://portal.engeto.com/", f"Portal link should point to https://portal.engeto.com/, got: {href}"

    def test_social_media_links_exist(self, page: Page):
        """Verify that all social media links exist and are visible at the bottom of the page.
        
        Validates the existence and visibility of:
        - Facebook: https://www.facebook.com/engetocom/
        - YouTube: https://www.youtube.com/channel/UCZ5B-ZhfonFTmFH13KUhFNA
        - Instagram: https://www.instagram.com/engeto_academy/?hl=cs
        - LinkedIn: https://www.linkedin.com/company/engeto/
        - Discord: https://discord.gg/MnGxSHVPW9
        - Spotify: https://open.spotify.com/show/2OekVhFJDa5hSZvh2kAJAH?si=e3520f47a5b7437f
        """
        page.goto("https://www.engeto.cz")
        page.wait_for_load_state("networkidle")
        
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(500)
        
        expected_social_links = {
            "Facebook": "https://www.facebook.com/engetocom/",
            "YouTube": "https://www.youtube.com/channel/UCZ5B-ZhfonFTmFH13KUhFNA",
            "Instagram": "https://www.instagram.com/engeto_academy/?hl=cs",
            "LinkedIn": "https://www.linkedin.com/company/engeto/",
            "Discord": "https://discord.gg/MnGxSHVPW9",
            "Spotify": "https://open.spotify.com/show/2OekVhFJDa5hSZvh2kAJAH?si=e3520f47a5b7437f"
        }
        
        for platform, expected_url in expected_social_links.items():
            link = page.locator(f"a[href*='{platform.lower()}']").first
            assert link.count() > 0, f"{platform} link should exist on the page"
            assert link.is_visible(), f"{platform} link should be visible"
            
            actual_url = link.get_attribute("href")
            assert actual_url == expected_url, f"{platform} should link to {expected_url}, got {actual_url}"

    def test_social_media_links_are_accessible(self, page: Page):
        """Verify that all social media links are accessible and point to valid URLs.
        
        For each social media platform (Facebook, YouTube, Instagram, LinkedIn, Discord, Spotify):
        - Link exists on the page
        - Link is a valid HTTPS URL
        - Link points to the correct social media platform
        """
        page.goto("https://www.engeto.cz")
        page.wait_for_load_state("networkidle")
        
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(500)
        
        platforms = [
            ("facebook", "facebook.com/engetocom"),
            ("youtube", "youtube.com/channel"),
            ("instagram", "instagram.com/engeto_academy"),
            ("linkedin", "linkedin.com/company/engeto"),
            ("discord", "discord.gg"),
            ("spotify", "open.spotify.com/show")
        ]
        
        for platform_name, platform_identifier in platforms:
            link_locator = page.locator(f"a[href*='{platform_name}']").first
            
            if link_locator.count() > 0:
                href = link_locator.get_attribute("href")
                
                assert platform_identifier in href, \
                    f"{platform_name} link href should contain '{platform_identifier}', got: {href}"
                
                assert href.startswith("https://") or href.startswith("http://"), \
                    f"{platform_name} link should be a valid URL, got: {href}"
            else:
                raise AssertionError(f"{platform_name} link not found on the page")
