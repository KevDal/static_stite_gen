from enum import Enum
from leafnode import LeafNode


class TextType(Enum):
    TEXT        = "text"
    BOLD        = "bold"
    ITALIC      = "italic"
    CODE        = "code"
    LINK        = "link"
    IMAGE       = "image"


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TextNode):
            return False
        return (
            self.text_type == other.text_type
            and self.text == other.text
            and self.url == other.url
        )


    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"







def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(None, text_node.text)
        case TextType.BOLD:
            return LeafNode("b", text_node.text)
        case TextType.ITALIC:
            return LeafNode("i", text_node.text)
        case TextType.CODE:
            return LeafNode("code", text_node.text)
        case TextType.LINK:
            if text_node.url is None:
                raise ValueError("invalid URL")
            return LeafNode("a", text_node.text, {"href": text_node.url})
        case TextType.IMAGE:
            return LeafNode("img", text_node.text)
        case _:
            raise Exception("invalid TextType") 


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_node_strings = old_nodes[0].text.split(delimiter)
    return [ 
            TextNode(new_node_strings[0], TextType.TEXT),
            TextNode(new_node_strings[1], text_type),
            TextNode(new_node_strings[2], TextType.TEXT),
           ]

    
def printArrays(a1: list, a2: list):
    print(f"a1: {a1}\na2: {a2}")

def split_nodes_delimiter_walk(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    delimiter_array = []
    print(f"\nStart of new_nodes:{new_nodes}\nStart of delimiter_array:{delimiter_array}\n")
    for n in old_nodes:
        for d in ['`', '**', '__']:
            match d:
               case '`':
                   delimiter_array = split_nodes_delimiter(old_nodes, "`", TextType.CODE)        
               case '**':
                   delimiter_array = split_nodes_delimiter(old_nodes, "`", TextType.BOLD)        
               case '__':
                   delimiter_array = split_nodes_delimiter(old_nodes, "`", TextType.ITALIC)        
               case _:
                    raise Exception("split_nodes_delimiter_walk error")

        new_nodes.extend(delimiter_array)
        printArrays(new_nodes, delimiter_array)
    return new_nodes
