import sys
from hashapp import HashPasswordClient

users = {} #{username:hashed_password}



menu={
    "1. Register":1,
    "2. Authentificate":2,
    "3. Exit":3
}

while True:
    # iteration_count = input("Введите кол-во символов:")
    print(menu)
    user_action = int(input("\nВыберите дейстиве:"))
    match user_action:
        case 1:
            username, password = input("Введите имя и пароль в одну строку через пробел:").split()
            password = password
            if username in users:
                print("Вы уже зарегистрированы пожалуйста выполните аутентификацию")
                continue
            users[username]=HashPasswordClient.hash_password(password)
            print("Вы уже успешно зарегистрированы!")
            continue
        case 2:
            username, password = input("Введите имя и пароль в одну строку через пробел:").split()
            
            if users.get(username)is None:
                print("Вы не зарегистрированы")
                continue
            is_authentificated=HashPasswordClient.verify_password(password, users[username])
            if is_authentificated:
                print("Добро пожаловать в систему!\n", users[username])
            else:
                print("Неверный пароль!")
        case 3:
            print("Выход из программы")
            sys.exit(0)