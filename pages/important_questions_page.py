import allure
from locators.important_questions_locators import ImportantQuestionsPageLocators
from pages.base_page import BasePage

class ImportantQuestionsPage(BasePage):
    @allure.step("Кликнуть на вопрос {question}")
    def click_question(self, question):
        question_locator = ImportantQuestionsPageLocators.get_question_locator(question)
        self.click_element(question_locator)

    @allure.step("Получить текст ответа для вопроса {question}")
    def get_answer_text(self, question):
        answer_locator = ImportantQuestionsPageLocators.get_answer_locator(question)
        return self.get_text(answer_locator)

    @allure.step("Проверить видимость ответа для вопроса {question}")
    def is_answer_visible(self, question):
        answer_locator = ImportantQuestionsPageLocators.get_answer_locator(question)
        try:
            self.wait_for_element_visible(answer_locator)
            return True
        except:
            return False
