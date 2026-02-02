import random
import os
import file_operations

from faker import Faker

fake = Faker("ru_RU")

alphabet_spisok = {
    'а': 'а͠',
    'б': 'б̋',
    'в': 'в͒͠',
    'г': 'г͒͠',
    'д': 'д̋',
    'е': 'е͠',
    'ё': 'ё͒͠',
    'ж': 'ж͒',
    'з': 'з̋̋͠',
    'и': 'и',
    'й': 'й͒͠',
    'к': 'к̋̋',
    'л': 'л̋͠',
    'м': 'м͒͠',
    'н': 'н͒',
    'о': 'о̋',
    'п': 'п̋͠',
    'р': 'р̋͠',
    'с': 'с͒',
    'т': 'т͒',
    'у': 'й͒͠',
    'ф': 'ф̋̋͠',
    'х': 'х͒͠',
    'ц': 'ц̋',
    'ч': 'ч̋͠',
    'ш': 'ш͒͠',
    'щ': 'щ̋',
    'ъ': 'ъ̋͠',
    'ы': 'ы̋͠',
    'ь': 'ь̋',
    'э': 'э͒͠͠',
    'ю': 'ю̋͠',
    'я': 'я̋',
    'А': 'А͠',
    'Б': 'Б̋',
    'В': 'В͒͠',
    'Г': 'Г͒͠',
    'Д': 'Д̋',
    'Е': 'Е',
    'Ё': 'Ё͒͠',
    'Ж': 'Ж͒',
    'З': 'З̋̋͠',
    'И': 'И',
    'Й': 'Й͒͠',
    'К': 'К̋̋',
    'Л': 'Л̋͠',
    'М': 'М͒͠',
    'Н': 'Н͒',
    'О': 'О̋',
    'П': 'П̋͠',
    'Р': 'Р̋͠',
    'С': 'С͒',
    'Т': 'Т͒',
    'У': 'У͒͠',
    'Ф': 'Ф̋̋͠',
    'Х': 'Х͒͠',
    'Ц': 'Ц̋',
    'Ч': 'Ч̋͠',
    'Ш': 'Ш͒͠',
    'Щ': 'Щ̋',
    'Ъ': 'Ъ̋͠',
    'Ы': 'Ы̋͠',
    'Ь': 'Ь̋',
    'Э': 'Э͒͠͠',
    'Ю': 'Ю̋͠',
    'Я': 'Я̋',
    ' ': ' ',
}


output_dir = "cards"
abilities_list = [
    'Ледяной Прыжок',
    'Тайный побег',
    'Ледяной выстрел',
    'Стремительный удар',
    'Электрический выстрел',
    'Кислотный взгляд',
    'Огненный гуленый',
    'Ледяной удар',
]


def generate_character_context(index: int) -> tuple[dict, str]:
    full_name = fake.name()
    job = fake.job()
    address = fake.address()
    strengh = random.randint(3, 18)
    speed = random.randint(3, 18)
    stamina = random.randint(3, 18)
    education = random.randint(3, 18)
    lucky = random.randint(3, 18)

    selected = [random.choice(abilities_list) for _ in range(3)]
    abilities_result = (
        ' '.join(selected)
        .translate(str.maketrans(alphabet_spisok))
    )

    context = {
        "full_name": full_name,
        "job": job,
        "address": address,
        "strengh": strengh,
        "speed": speed,
        "stamina": stamina,
        "education": education,
        "lucky": lucky,
        "abilities_result": abilities_result
    }

    clean_name = full_name.replace(' ', '_').replace('.', '')
    path_to_file = os.path.join(output_dir, f"card_{index}_{clean_name}.svg")

    return context, path_to_file


def generate_cards(count: int = 10) -> None:
    os.makedirs(output_dir, exist_ok=True)

    for i in range(1, count + 1):
        context, path_to_file = generate_character_context(i)
        file_operations.render_template("charsheet.svg", path_to_file, context)


if __name__ == "__main__":
    generate_cards()
