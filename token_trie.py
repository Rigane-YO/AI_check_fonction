
class TrieNode:
    """Represent a node in a token prefix tree."""

    def __init__(self) -> None:
        self.children: dict[int, TrieNode] = {}
        self.is_end: bool = False


class TokenTrie:
    """Store token sequences in a prefix tree."""

    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, tokens: list[int]) -> None:
        """Insert a token sequence into the trie."""

        current = self.root

        for token in tokens:
            if token not in current.children:
                current.children[token] = TrieNode()

            current = current.children[token]

        current.is_end = True

    def get_next_tokens(self, prefix: list[int]) -> set[int]:
        """Return valid next tokens for a given prefix."""

        current = self.root

        for token in prefix:
            if token not in current.children:
                return set()

            current = current.children[token]

        return set(current.children.keys())
