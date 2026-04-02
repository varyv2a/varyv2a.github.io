from PIL import Image
import fitz

doc = fitz.open("diff.pdf")
for i, page in enumerate(doc):
    pix = page.get_pixmap(dpi=300, alpha=True)
    pix.save("temp.png")

    img = Image.open("temp.png").convert("RGBA")
    datas = img.getdata()
    new_data = []
    for item in datas:
        if item[0] > 250 and item[1] > 250 and item[2] > 250:
            new_data.append((255, 255, 255, 0))  # 白色变透明
        else:
            new_data.append(item)
    img.putdata(new_data)
    img.save(f"diff_{i+1}.png", "PNG")
