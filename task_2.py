from trie import Trie

class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        # Перевіряємо коректність суфікса
        if not isinstance(pattern, str):
            raise TypeError("Суфікс має бути рядком")

        count = 0

        # Перевіряємо всі слова
        for word in self.keys():
            if word.endswith(pattern):
                count += 1

        return count

    def has_prefix(self, prefix) -> bool:
        # Перевіряємо коректність префікса
        if not isinstance(prefix, str):
            raise TypeError("Префікс має бути рядком")

        current = self.root

        # Перевіряємо шлях префікса
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]

        return True
    

if __name__ == "__main__":
    trie = Homework()

    words = ["apple", "application", "banana", "cat"]

    # Додаємо слова до дерева
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка суфіксів
    assert trie.count_words_with_suffix("e") == 1
    assert trie.count_words_with_suffix("ion") == 1
    assert trie.count_words_with_suffix("a") == 1
    assert trie.count_words_with_suffix("at") == 1
    assert trie.count_words_with_suffix("z") == 0

    # Перевірка префіксів
    assert trie.has_prefix("app") == True
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True
    assert trie.has_prefix("ca") == True

    # Перевірка регістру
    assert trie.has_prefix("App") == False
    assert trie.count_words_with_suffix("E") == 0

    # Перевірка некоректних даних
    try:
        trie.count_words_with_suffix(123)
    except TypeError:
        print("Помилка для суфікса оброблена")

    try:
        trie.has_prefix(None)
    except TypeError:
        print("Помилка для префікса оброблена")

    print("Усі тести пройдено успішно")