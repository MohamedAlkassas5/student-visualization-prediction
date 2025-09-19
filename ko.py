from bs4 import BeautifulSoup

html = "<html><body><h1>Hello, World!</h1></body></html>"
soup = BeautifulSoup(html, "html.parser")

print(soup.h1.text)  # يجب أن يطبع: Hello, World!
from bs4 import BeautifulSoup

print("BeautifulSoup is working!")

from bs4 import BeautifulSoup

html_doc = """
<!DOCTYPE html>
<html lang="ar">
<head>
    <meta charset="UTF-8">
    <title>تجربة</title>
</head>
<body>
    <h1>السلام عليكم</h1> 
    
</body>
</html>
"""

soup = BeautifulSoup(html_doc, 'html.parser')
print(soup.h1.text)  # المفروض يطبع: السلام عليكم

from bs4 import BeautifulSoup

html = '<span class="aok-offscreen"> $16.99 with 47 percent savings </span>'
soup = BeautifulSoup(html, 'html.parser')

price_elem = soup.find('span', class_='aok-offscreen')
if price_elem:
    print(price_elem.get_text(strip=True))
else:
    print("العنصر مش موجود")
