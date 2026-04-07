# SDET_test
test tasks for SDET practicum

Позитивный тест-кейс:

ID: SDET-test-01  
Название: Успешная отправка формы с корректными данными  
Предусловия: Открыт браузер, переход по ссылке  https://practice-automation.com/form-fields/
Шаги:  
1. В поле Name ввести "Kirill"  
2. В поле Password ввести "password"  
3. Выбрать чекбоксы Milk и Coffee  
4. Выбрать цвет Yellow  
5. Выбрать вариант Yes в Do you like automation?  
6. Ввести email: email@mail.com  
7. В поле Message ввести "5. Самый длинный инструмент: Katalon Studio"  
8. Нажать Submit  
Ожидаемый результат: Появляется alert "Message received!"

Негативный тест-кейс:

ID: SDET-test-02  
Название: Отправка формы с пустым полем Name  
Предусловия: Открыт браузер, переход по ссылке  https://practice-automation.com/form-fields/
Шаги:  
1. Поле Name оставить пустым  
2. В поле Password ввести "password"  
3. Выбрать чекбоксы Milk и Coffee  
4. Выбрать цвет Yellow  
5. Выбрать вариант Yes в Do you like automation?  
6. Ввести email: email@mail.com 
7. В поле Message ввести "5. Самый длинный инструмент: Katalon Studio"  
8. Нажать Submit  
**Ожидаемый результат:** Форма не отправляется