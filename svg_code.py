import svgwrite

import svgwrite

def draw_code(dwg, x, y, width, height, content):
    font_family = "Courier New, monospace"
    font_size = 14

    line_height = font_size * 1.3

    def preserve_whitespace(line):
        return (
            line.replace("\t", "\u00A0" * 4)   
                .replace(" ", "\u00A0")       
        )

    lines = content.splitlines()

    for i, line in enumerate(lines):
        line_y = y + font_size + i * line_height

        if line_y > y + height:
            break

        dwg.add(
            dwg.text(
                preserve_whitespace(line),
                insert=(x, line_y),
                font_family=font_family,
                font_size=font_size,
            )
        )

def draw_code_fo(dwg,x,y,width,height,content):
    class ForeignObject(svgwrite.base.BaseElement, svgwrite.mixins.Transform, svgwrite.container.Presentation):
        elementname = 'foreignObject'
        def __init__(self, obj, **extra):
            super().__init__(**extra)
            self.obj = obj

        def get_xml(self):
            xml = super().get_xml()
            xml.append(svgwrite.etree.etree.fromstring(self.obj))
            return xml

    svgwrite.elementfactory.factoryelements['foreignObject'] = ForeignObject

  
    fo = ForeignObject(x=x,y=y,width=width,height=height, obj=f'<div xmlns="http://www.w3.org/1999/xhtml" style="font-family: courier; font-size: 14px">{content.replace("\n", "<br/>").replace("\t", "&#160;&#160;&#160;&#160;")}</div>')
    dwg.add(fo)
