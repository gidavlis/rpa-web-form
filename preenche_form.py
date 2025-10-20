from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install())) # inicializar o ChromeDriver e instala a versao correta do driver
driver.get("https://www.selenium.dev/selenium/web/web-form.html") # abrir a página web

wait = WebDriverWait(driver, 10) # criar um WebDriverWait para esperar até 10 segundos

texto = wait.until(EC.element_to_be_clickable((By.ID, "my-text-id"))) # localiza o campo de texto pelo ID
texto.clear() # limpa o campo de texto
texto.send_keys("Teste de preenchimento") # preenche o campo de texto

textarea = driver.find_element(By.NAME, "my-textarea") # localiza a área de texto pelo atributo NAME
textarea.clear() # limpa a área de texto
textarea.send_keys("Este é um teste de preenchimento de área de texto.") # preenche a área de texto

select = driver.find_element(By.NAME, "my-select") # localiza o menu suspenso (select) pelo NAME
select.click() # abre o menu suspenso

# aguarda a opção estar clicável e seleciona a opção desejada
wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='my-select'] option[value='2']"))).click() # seleciona a opção com valor '2'

driver.find_element(By.ID, 'my-check-1').click() # marca a checkbox com ID 'my-check-1'

driver.find_element(By.ID, 'my-radio-2').click() # seleciona o rádio button com ID 'my-radio-2'

# ---- enviando formulario
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click() # clica no botão de submit

mensagem = wait.until(EC.presence_of_element_located((By.TAG_NAME, 'h1'))) # aguarda a mensagem de confirmação aparecer

print("Resultado do formulário:", mensagem.text) # imprime a mensagem de confirmação

driver.quit() # fecha o navegador