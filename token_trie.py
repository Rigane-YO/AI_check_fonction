
class TrieNode:
    """Represent a node in a token prefix tree."""

    def __init__(self) -> None:
        self.children: dict[int, TrieNode] = {}
        self.is_end: bool = False


class TokenTrie:
    """Store token sequences and inspect their prefixes."""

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

    def _find_node(self, prefix: list[int]) -> TrieNode | None:
        """Find the node corresponding to a token prefix."""

        current = self.root

        for token in prefix:
            if token not in current.children:
                return None

            current = current.children[token]

        return current

    def is_valid_prefix(self, prefix: list[int]) -> bool:
        """Check whether a sequence is a valid prefix."""

        return self._find_node(prefix) is not None

    def is_complete(self, prefix: list[int]) -> bool:
        """Check whether a sequence is a complete entry."""

        node = self._find_node(prefix)

        return node is not None and node.is_end

    def can_continue(self, prefix: list[int]) -> bool:
        """Check whether a prefix can be extended."""

        node = self._find_node(prefix)

        return node is not None and bool(node.children)

    def get_next_tokens(self, prefix: list[int]) -> set[int]:
        """Return valid next tokens for a given prefix."""

        node = self._find_node(prefix)

        if node is None:
            return set()

        return set(node.children.keys())
