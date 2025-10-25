from selenium.webdriver.common.by import By
from selenium import webdriver

def test_carrito(login_in_driver):
    try:
        producto_nombre = ""
        
        driver = login_in_driver
        
        productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
        producto_nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
        productos[0].find_element(By.TAG_NAME,"button").click()
        
        carrito_contador = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        assert carrito_contador == "1", f"El contador del carrito no es 1, es {carrito_contador}"
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        assert "cart.html" in driver.current_url, "No se navegó correctamente a la página del carrito"
        
        elementos_en_carrito = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        nombre_en_carrito = elementos_en_carrito[0].text
        assert nombre_en_carrito == producto_nombre, f"El producto en el carrito ({nombre_en_carrito}) no coincide con el añadido ({producto_nombre})"
        
        
    except Exception as e:
        print(f"Error en test_carrito: {e}")
        raise
    finally:
        driver.quit()    
    