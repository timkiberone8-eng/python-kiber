# Урок 20, шаг 2 (вопрос со слайда 15): что будет, если сделать
# атрибуты родителя приватными (__attr)?
# ЗАПУСК: python session13/02_private_inheritance.py


class PetPrivate:
    # Если написать __legs и __has_tail с двумя подчёркиваниями,
    # Python переименует их внутри PetPrivate в _PetPrivate__legs и _PetPrivate__has_tail.
    __legs = 4
    __has_tail = True

    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def __str__(self):
        tail = 'ДА' if self.__has_tail else 'НЕТ'
        return f'Всего ног: {self.__legs}\nХвост присутствует - {tail}'


class BrokenSpider(PetPrivate):
    # Внутри наследника __legs станет _BrokenSpider__legs — это ДРУГОЕ имя!
    # Поэтому PetPrivate.__str__ всё равно прочитает свои 4 ноги и ДА.
    __legs = 8
    __has_tail = False

    def try_read_private_name(self):
        # Прямое обращение к self.__name тоже сломается: здесь ищется _BrokenSpider__name.
        return self.__name


print('--- Проблема с __ при наследовании (слайд 15) ---')
broken = BrokenSpider('Паук')
print(broken)  # Выведет 4 и ДА вместо 8 и НЕТ!

try:
    print(broken.try_read_private_name())
except AttributeError as err:
    print('Ошибка доступа к self.__name в наследнике:', err)

# Зато геттер, написанный внутри самого родителя, работает нормально:
print('Через родительский геттер get_name():', broken.get_name())


# Как принято делать на практике:
# Если атрибут должен быть доступен наследникам, но скрыт от внешнего кода,
# ставят ОДНО подчёркивание (_legs, _has_tail) — договорённость «для своих» (protected).
class PetProtected:
    _legs = 4
    _has_tail = True

    def __init__(self, name):
        self._name = name

    def __str__(self):
        tail = 'ДА' if self._has_tail else 'НЕТ'
        return f'{self._name}: ног {self._legs}, хвост - {tail}'


class GoodSpider(PetProtected):
    _legs = 8
    _has_tail = False


print('\n--- Решение с одним подчёркиванием (_attr) ---')
print(GoodSpider('Паук'))
