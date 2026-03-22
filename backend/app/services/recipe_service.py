from ..schemas import RecipeCard, RecipeDetail, Ingredient, RecipeStep

MOCK_RECIPES = [
    {
        "id": 1,
        "title": "Паста Карбонара",
        "image": "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=600",
        "ready_in_minutes": 30,
        "servings": 4,
        "summary": "Классическая итальянская паста с беконом, яйцами и пармезаном. Быстрое и сытное блюдо для всей семьи.",
        "ingredients": [
            {"name": "спагетти", "amount": "400г"},
            {"name": "бекон", "amount": "200г"},
            {"name": "яйца", "amount": "4 шт"},
            {"name": "пармезан", "amount": "100г"},
            {"name": "чеснок", "amount": "3 зубчика"},
            {"name": "соль", "amount": "по вкусу"},
            {"name": "перец", "amount": "по вкусу"},
        ],
        "steps": [
            {"number": 1, "description": "Отварите спагетти в подсоленной воде до состояния аль денте."},
            {"number": 2, "description": "Нарежьте бекон мелкими кубиками и обжарьте на сковороде до хрустящей корочки."},
            {"number": 3, "description": "Взбейте яйца с тёртым пармезаном, добавьте щепотку перца."},
            {"number": 4, "description": "Слейте воду с пасты, сохранив немного. Добавьте пасту к бекону."},
            {"number": 5, "description": "Снимите с огня и быстро влейте яичную смесь, перемешивая. Подавайте сразу."},
        ],
    },
    {
        "id": 2,
        "title": "Куриный стир-фрай с овощами",
        "image": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=600",
        "ready_in_minutes": 25,
        "servings": 3,
        "summary": "Быстрое азиатское блюдо с курицей и свежими овощами в соевом соусе.",
        "ingredients": [
            {"name": "куриная грудка", "amount": "500г"},
            {"name": "болгарский перец", "amount": "2 шт"},
            {"name": "морковь", "amount": "1 шт"},
            {"name": "соевый соус", "amount": "3 ст.л."},
            {"name": "чеснок", "amount": "2 зубчика"},
            {"name": "имбирь", "amount": "1 ч.л."},
            {"name": "растительное масло", "amount": "2 ст.л."},
            {"name": "рис", "amount": "200г"},
        ],
        "steps": [
            {"number": 1, "description": "Нарежьте курицу тонкими полосками, овощи — соломкой."},
            {"number": 2, "description": "Разогрейте масло в воке на сильном огне. Обжарьте курицу 3-4 минуты."},
            {"number": 3, "description": "Добавьте овощи и жарьте ещё 3 минуты, постоянно перемешивая."},
            {"number": 4, "description": "Добавьте чеснок, имбирь и соевый соус. Готовьте ещё 1 минуту."},
            {"number": 5, "description": "Подавайте с отварным рисом."},
        ],
    },
    {
        "id": 3,
        "title": "Греческий салат",
        "image": "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=600",
        "ready_in_minutes": 15,
        "servings": 2,
        "summary": "Классический средиземноморский салат с фетой, оливками и свежими овощами.",
        "ingredients": [
            {"name": "помидоры", "amount": "3 шт"},
            {"name": "огурцы", "amount": "2 шт"},
            {"name": "красный лук", "amount": "1 шт"},
            {"name": "фета", "amount": "150г"},
            {"name": "оливки", "amount": "100г"},
            {"name": "оливковое масло", "amount": "3 ст.л."},
            {"name": "соль", "amount": "по вкусу"},
        ],
        "steps": [
            {"number": 1, "description": "Нарежьте помидоры и огурцы крупными кубиками."},
            {"number": 2, "description": "Нарежьте лук тонкими полукольцами."},
            {"number": 3, "description": "Смешайте овощи, добавьте оливки и нарезанную фету."},
            {"number": 4, "description": "Заправьте оливковым маслом, посолите. Перемешайте и подавайте."},
        ],
    },
    {
        "id": 4,
        "title": "Борщ классический",
        "image": "https://images.unsplash.com/photo-1603105037880-880cd4f4f8a6?w=600",
        "ready_in_minutes": 90,
        "servings": 6,
        "summary": "Наваристый борщ с говядиной, свёклой и свежей зеленью. Подаётся со сметаной.",
        "ingredients": [
            {"name": "говядина", "amount": "500г"},
            {"name": "свёкла", "amount": "2 шт"},
            {"name": "картофель", "amount": "3 шт"},
            {"name": "капуста", "amount": "300г"},
            {"name": "морковь", "amount": "1 шт"},
            {"name": "лук", "amount": "1 шт"},
            {"name": "томатная паста", "amount": "2 ст.л."},
            {"name": "чеснок", "amount": "3 зубчика"},
            {"name": "сметана", "amount": "для подачи"},
        ],
        "steps": [
            {"number": 1, "description": "Сварите бульон из говядины (примерно 1.5 часа). Достаньте мясо и нарежьте."},
            {"number": 2, "description": "Натрите свёклу на крупной тёрке и потушите с томатной пастой 15 минут."},
            {"number": 3, "description": "В бульон добавьте нарезанный картофель и капусту. Варите 15 минут."},
            {"number": 4, "description": "Обжарьте лук и морковь, добавьте в борщ вместе со свёклой."},
            {"number": 5, "description": "Добавьте мясо и чеснок, варите ещё 5 минут. Подавайте со сметаной."},
        ],
    },
    {
        "id": 5,
        "title": "Омлет с сыром и зеленью",
        "image": "https://images.unsplash.com/photo-1525351484163-7529414344d8?w=600",
        "ready_in_minutes": 10,
        "servings": 1,
        "summary": "Пышный омлет на завтрак с ароматным сыром и свежей зеленью.",
        "ingredients": [
            {"name": "яйца", "amount": "3 шт"},
            {"name": "молоко", "amount": "50мл"},
            {"name": "сыр", "amount": "50г"},
            {"name": "зелень", "amount": "пучок"},
            {"name": "сливочное масло", "amount": "20г"},
            {"name": "соль", "amount": "по вкусу"},
        ],
        "steps": [
            {"number": 1, "description": "Взбейте яйца с молоком и щепоткой соли."},
            {"number": 2, "description": "Растопите сливочное масло на сковороде на среднем огне."},
            {"number": 3, "description": "Вылейте яичную смесь, накройте крышкой. Готовьте 3-4 минуты."},
            {"number": 4, "description": "Посыпьте тёртым сыром и зеленью. Сложите пополам и подавайте."},
        ],
    },
    {
        "id": 6,
        "title": "Блины на молоке",
        "image": "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=600",
        "ready_in_minutes": 40,
        "servings": 4,
        "summary": "Тонкие ажурные блины — идеальны с вареньем, сметаной или мёдом.",
        "ingredients": [
            {"name": "мука", "amount": "200г"},
            {"name": "молоко", "amount": "500мл"},
            {"name": "яйца", "amount": "2 шт"},
            {"name": "сахар", "amount": "2 ст.л."},
            {"name": "соль", "amount": "щепотка"},
            {"name": "растительное масло", "amount": "2 ст.л."},
        ],
        "steps": [
            {"number": 1, "description": "Взбейте яйца с сахаром и солью."},
            {"number": 2, "description": "Добавьте половину молока и муку, перемешайте до однородности."},
            {"number": 3, "description": "Добавьте оставшееся молоко и масло. Тесто должно быть жидким."},
            {"number": 4, "description": "Жарьте блины на раскалённой сковороде по 1-2 минуты с каждой стороны."},
        ],
    },
    {
        "id": 7,
        "title": "Салат Цезарь с курицей",
        "image": "https://images.unsplash.com/photo-1546793665-c74683f339c1?w=600",
        "ready_in_minutes": 20,
        "servings": 2,
        "summary": "Популярный салат с хрустящими сухариками, курицей и фирменным соусом.",
        "ingredients": [
            {"name": "куриная грудка", "amount": "300г"},
            {"name": "салат романо", "amount": "1 пучок"},
            {"name": "пармезан", "amount": "50г"},
            {"name": "хлеб белый", "amount": "2 ломтика"},
            {"name": "чеснок", "amount": "1 зубчик"},
            {"name": "оливковое масло", "amount": "3 ст.л."},
            {"name": "лимон", "amount": "0.5 шт"},
            {"name": "соль", "amount": "по вкусу"},
        ],
        "steps": [
            {"number": 1, "description": "Обжарьте куриную грудку до готовности и нарежьте ломтиками."},
            {"number": 2, "description": "Нарежьте хлеб кубиками и подсушите на сковороде с чесноком — сухарики готовы."},
            {"number": 3, "description": "Порвите салат руками в большую миску."},
            {"number": 4, "description": "Добавьте курицу, сухарики и тёртый пармезан. Заправьте маслом и лимонным соком."},
        ],
    },
    {
        "id": 8,
        "title": "Картофельное пюре с котлетами",
        "image": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=600",
        "ready_in_minutes": 50,
        "servings": 4,
        "summary": "Домашняя классика — нежное пюре с сочными котлетами из смешанного фарша.",
        "ingredients": [
            {"name": "картофель", "amount": "1 кг"},
            {"name": "фарш", "amount": "500г"},
            {"name": "лук", "amount": "1 шт"},
            {"name": "яйца", "amount": "1 шт"},
            {"name": "молоко", "amount": "100мл"},
            {"name": "сливочное масло", "amount": "50г"},
            {"name": "хлеб белый", "amount": "2 ломтика"},
            {"name": "соль", "amount": "по вкусу"},
            {"name": "перец", "amount": "по вкусу"},
        ],
        "steps": [
            {"number": 1, "description": "Очистите и отварите картофель в подсоленной воде до мягкости."},
            {"number": 2, "description": "Замочите хлеб в молоке. Смешайте фарш с луком, хлебом, яйцом, солью и перцем."},
            {"number": 3, "description": "Сформируйте котлеты и обжарьте на среднем огне по 5 минут с каждой стороны."},
            {"number": 4, "description": "Слейте воду с картофеля, добавьте масло и горячее молоко. Разомните в пюре."},
            {"number": 5, "description": "Подавайте пюре с котлетами, украсив зеленью."},
        ],
    },
]


def _normalize(text: str) -> str:
    return text.lower().strip()


def search_by_ingredients(pantry_ingredients: list[str]) -> list[RecipeCard]:
    normalized_pantry = {_normalize(i) for i in pantry_ingredients}
    results = []

    for recipe in MOCK_RECIPES:
        recipe_ingredients = {_normalize(ing["name"]) for ing in recipe["ingredients"]}
        used = recipe_ingredients & normalized_pantry
        missed = recipe_ingredients - normalized_pantry

        if len(used) >= 1:
            results.append(
                RecipeCard(
                    id=recipe["id"],
                    title=recipe["title"],
                    image=recipe["image"],
                    ready_in_minutes=recipe["ready_in_minutes"],
                    used_ingredient_count=len(used),
                    missed_ingredient_count=len(missed),
                )
            )

    results.sort(key=lambda r: r.used_ingredient_count, reverse=True)
    return results


def get_recipe_detail(recipe_id: int, pantry_ingredients: list[str] | None = None) -> RecipeDetail | None:
    pantry_set = {_normalize(i) for i in (pantry_ingredients or [])}

    for recipe in MOCK_RECIPES:
        if recipe["id"] == recipe_id:
            ingredients = [
                Ingredient(
                    name=ing["name"],
                    amount=ing["amount"],
                    in_pantry=_normalize(ing["name"]) in pantry_set,
                )
                for ing in recipe["ingredients"]
            ]
            steps = [RecipeStep(**s) for s in recipe["steps"]]
            return RecipeDetail(
                id=recipe["id"],
                title=recipe["title"],
                image=recipe["image"],
                ready_in_minutes=recipe["ready_in_minutes"],
                servings=recipe["servings"],
                summary=recipe["summary"],
                ingredients=ingredients,
                steps=steps,
            )
    return None
