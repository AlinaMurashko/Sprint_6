import pytest
import allure
from selenium import webdriver
from pages.important_questions_page import ImportantQuestionsPage
from data.test_data import TestData

class TestImportantQuestions:

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()

        cls.page = ImportantQuestionsPage(cls.driver)

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

    def setup_method(self):
        self.page.open()

    @allure.title("Проверка открытия ответов на вопросы")
    @allure.description("При клике на каждый вопрос должен открываться соответствующий текст ответа")
    @pytest.mark.parametrize(
        "question, expected_answer",
        TestData.IMPORTANT_QUESTIONS_AND_ANSWERS.items()
    )
    def test_important_questions_click_on_questions_item_answer_expands(self, question, expected_answer):
        self.page.click_question(question)
        assert self.page.is_answer_visible(question)
        assert self.page.get_answer_text(question) == expected_answer
