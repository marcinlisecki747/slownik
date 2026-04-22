def add_or_remove_grades(data: list[dict]) -> None:
    user_id = int(input("wpisz ID: "))
    user = find_user_by_id(data, user_id)

    if not user:
        print("nie ma takiego ID")
        return
    subject = input("Wybierz przedmiot: (matma/polski/angielski): ").strip().lower()
    key = f"grades {subject}"
    if key not in user:
        print("zły przedmiot")
        return
    dodac_usunąc = input("dodać ocene albo usunąc? (+/-): ").lower()
    if dodac_usunąc == "+":
        oceny = int(input("wpisz ocenę: "))
        user[key].append(oceny)
    elif dodac_usunąc == "-":
        oceny = int(input("wpisz ocenę: "))
        if oceny in user[key]:
            user[key].remove(oceny)
        else:
            print("Nie ma takiej oceny")

def find_user_by_id(data: list[dict], user_id: int) -> dict | None:
    for user in data:
        if user.get("id") == user_id:
            return user
    return None

def find_users_by_name(data: list[dict], name: str) -> list[dict]:
    if not name:
        return []
    name = name.lower()
    imiona = []
    for user in data:
        if user.get("name") == name:
            imiona.append(user)
    return imiona

def delete_user_by_id(data: list[dict], user_id: int) -> bool:
    for i, user in enumerate(data):
        if user.get("id") == user_id:
            data.pop(i)
            return True
    return False

def update_user_name(data: list[dict],user_id: int,new_name: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["imię"] = new_name.lower() or None
        return True
    else:
        return False

def update_user_surname(data: list[dict],user_id: int,new_surname: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["nazwisko"] = new_surname.lower() or None
        return True
    return False

def update_user_birth_date(data: list[dict],user_id: int,new_birth_date: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["data urodzenia"] = new_birth_date
        return True
    return False

def is_name_taken(data: list[dict],name: str,surname: str) -> bool:
    name = name.lower()
    surname = surname.lower()
    for user in data:
        if (user.get("imię") == name and user.get("nazwisko") == surname):
            return True
    return False

def show_one_user(user: dict) -> None:
    if not user:
        print("User not found.")
        return
    print("===" * 20)
    for k, v in user.items():
        print(f"{k} ----- {v}")

def count_all_users(data: list[dict]) -> int:
    return len(data)

def count_users_with_missing_name(data: list[dict]) -> int:
    count = 0
    for user in data:
        if not user.get("name"):
            count += 1
    return count

def average_math_for_user(user: dict) -> float | None:
    oceny = user.get("grades mathematics")
    if not oceny:
        return None
    return sum(oceny) / len(oceny)

def average_polish_for_user(user: dict) -> float | None:
    oceny = user.get("grades polish")
    if not oceny:
        return None
    return sum(oceny) / len(oceny)

def average_english_for_user(user: dict) -> float | None:
    oceny = user.get("grades english")
    if not oceny:
        return None
    return sum(oceny) / len(oceny)

def overall_average_for_user(user: dict) -> float | None:
    all_grades = (user.get("grades mathematics", [])+ user.get("grades polish", [])+ user.get("grades english", []))
    if not all_grades:
        return None
    return sum(all_grades) / len(all_grades)

def best_student_in_subject(data: list[dict],subject: str) -> dict | None:
    subject = subject.lower()
    key = f"grades {subject}"
    best_user = None
    best_sred = -1
    for user in data:
        grades = user.get(key, [])
        if grades:
            srednia = sum(grades) / len(grades)
            if srednia > best_sred:
                best_sred = srednia
                best_user = user
    return best_user

def subject_average_for_all_users(data: list[dict],subject: str) -> float | None:
    subject = subject.lower()
    key = f"grades {subject}"
    all_grades = []
    for user in data:
        all_grades += user.get(key, [])
    if not all_grades:
        return None
    return sum(all_grades) / len(all_grades)
