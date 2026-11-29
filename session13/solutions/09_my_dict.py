# Урок 21, срез — задача 5: Свой словарь (слайд 15)
# ЗАПУСК: python session13/solutions/09_my_dict.py


class MyDict(dict):
    def get(self, key, default=0):
        # Важно вызвать именно super().get(...), а не self.get(...),
        # иначе метод начнёт бесконечно вызывать сам себя (RecursionError).
        return super().get(key, default)


regular = {'apple': 5}
custom = MyDict({'apple': 5})

print('Обычный dict.get("banana"):', regular.get('banana'))
print('MyDict.get("apple"):', custom.get('apple'))
print('MyDict.get("banana"):', custom.get('banana'))
print('MyDict.get("banana", -1):', custom.get('banana', -1))
