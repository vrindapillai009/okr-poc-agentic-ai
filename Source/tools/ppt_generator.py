from pptx import Presentation

def create_ppt(slides_content: list, output_path: str):
    prs = Presentation()

    for slide in slides_content:
        slide_layout = prs.slide_layouts[1]
        s = prs.slides.add_slide(slide_layout)

        s.shapes.title.text = slide["title"]
        s.placeholders[1].text = slide["content"]

    prs.save(output_path)