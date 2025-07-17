import configparser



config = configparser.ConfigParser()




# Читання конфігураційного файлу
config.read("C:/Users/hbilo/Desktop/P/pythonProject1/Config/config.ini")

# Перевіряємо, чи є секція 'urls'
if 'urls' not in config:
    raise KeyError("The 'urls' section is missing in the configuration file")

# Читання URL для країни
country = 'ua'  # Наприклад, для України
url = config['urls'][country]
print(f"URL for {country}: {url}")


