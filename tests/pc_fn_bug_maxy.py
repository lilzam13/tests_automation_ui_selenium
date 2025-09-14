# -*- coding: utf-8 -*-
"""
Created by: Liliana
Created date: 31 July, 2025
"""
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import unittest
import allure
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.functions.Functions import Functions as Selenium

@allure.feature("Test Udemy 1")
@allure.story("T001: Prueba basica de la automatizacion")
@allure.testcase("TC001", "https://clickup.com")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Se require visitar el sitio de google: </br>" \
"Deseamos la fecha en el input principal</br></br>")


class DummyTest(Selenium, unittest.TestCase):
    def setUp(self):
        with allure.step("PASO 1: Ingresar a Google"):
            Selenium.abrir_navegador(self, URL="https://wmxrwq14uc.execute-api.us-east-1.amazonaws.com/Prod/Account/Login")
            Selenium.get_json_file(self, "paylocity")

    def test_length_First_name(self):
        with allure.step("PASO 2: Hacer login"):
            Selenium.send_key_text(self, "userName", "TestUser803")
            Selenium.send_key_text(self, "password", ";PX7m}9t}TVZ")
            Selenium.js_click(self, "login_btn")
            Selenium.esperar(self, 4)
            Selenium.js_click(self, "add_btn")
            Selenium.send_key_text(self, "name_txt", "contar letras · Escribe o pega tu texto en este cont")
            Selenium.send_key_text(self, "ln_txt", "Toscano")
            Selenium.send_key_text(self, "dependants_txt", "0")
            Selenium.js_click(self, "add_emp_btn")
            modal = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(By.CLASS_NAME, "modal show"))
            

    def tearDown(self):
        with allure.step("PASO 3: Cerrar el navegador"):
            Selenium.tearDown(self)

if __name__ == "__main__":
    unittest.main()