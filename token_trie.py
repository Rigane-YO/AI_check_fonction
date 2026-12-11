class TRieNode:
    """Represent a node in a token prefix tree."""

    def __init__(self) -> None:
        self.children: dict[int, TRieNode] = {}
        self.is_end: bool = False

    class Tokentrie:
        """Store token sequences in a prefix tree."""
        def __init__(self) -> None:
            self.root = TRieNode()
        
        def insert(self, tokens: list[int]) -> None:
            """Insert a token sequence into the trie."""
            current = self.root

            for token in tokens:
                if token not in current.children:
                    current.children[token] = TRieNode()

                current = current.children[token]
            current.is_end = True