from selenium.webdriver.common.by import By

class ImportantQuestionsPageLocators:
    @staticmethod
    def get_question_locator(question):
        return (By.XPATH, f".//div[contains(@class, 'accordion__button') and text()='{question}']")

    @staticmethod
    def get_answer_locator(question):
        return (By.XPATH, f".//div[contains(@class, 'accordion__panel') and preceding-sibling::div[contains(., '{question}')]]")
