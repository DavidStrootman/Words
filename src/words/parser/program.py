from words.token_types.parser_token import ParserToken


class Program:
    """
    A collection of parser tokens that can be interpreted or compiled.
    """
    def __init__(self, tokens: list[ParserToken]):
        self.tokens = tokens
