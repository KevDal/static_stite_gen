from htmlnode import HTMLNode


class ParentNode(HTMLNode):

    def __init__(
        self, 
        tag: str, 
        children, 
        props,
    ) -> None:
        super().__init__(
            tag=tag, children=children,
            props=props, value=None
        )
    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("invalid HTML: no tag")
        if self.children is None:
            raise ValueError("invalid HTML: no children")
        children_html = ""
        for child in self.children:
            children_html += child.to_html()
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"

    def __repr__(self) -> str:
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"
