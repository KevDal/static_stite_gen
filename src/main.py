from textnode import TextNode, TextType


def main():
    text_node = TextNode(
        "This is text",
        TextType.PLAIN_TEXT,
        "http://localhost/blah"
    )
    print(text_node)


main()
