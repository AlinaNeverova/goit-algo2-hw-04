class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None


class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key, value=None):
        # Перевіряємо коректність ключа
        if not isinstance(key, str) or not key:
            raise TypeError("Ключ має бути непорожнім рядком")

        current = self.root

        # Додаємо символи слова
        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]

        # Збільшуємо розмір тільки для нового слова
        if current.value is None:
            self.size += 1

        current.value = value

    def get(self, key):
        # Перевіряємо коректність ключа
        if not isinstance(key, str) or not key:
            raise TypeError("Ключ має бути непорожнім рядком")

        current = self.root

        # Шукаємо слово в дереві
        for char in key:
            if char not in current.children:
                return None
            current = current.children[char]

        return current.value

    def contains(self, key):
        # Перевіряємо наявність слова
        return self.get(key) is not None

    def _collect(self, node, path, result):
        # Додаємо слово, якщо вузол кінцевий
        if node.value is not None:
            result.append("".join(path))

        # Обходимо дочірні вузли
        for char, child in node.children.items():
            path.append(char)
            self._collect(child, path, result)
            path.pop()

    def keys(self):
        # Збираємо всі слова
        result = []
        self._collect(self.root, [], result)
        return result

    def keys_with_prefix(self, prefix):
        # Перевіряємо коректність префікса
        if not isinstance(prefix, str):
            raise TypeError("Префікс має бути рядком")

        current = self.root

        # Переходимо до кінця префікса
        for char in prefix:
            if char not in current.children:
                return []
            current = current.children[char]

        result = []
        self._collect(current, list(prefix), result)
        return result