from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
from marker.output import text_from_rendered

converter = PdfConverter(
    artifact_dict=create_model_dict(),
)
rendered = converter("File.pdf")
text, _, images = text_from_rendered(rendered)

# Save extracted text to a file
with open("extracted_text.txt", "w", encoding="utf-8") as f:
    f.write(text)

# Save each image from the images list
# for i, img_dict in enumerate(images, start=1):
#     image = img_dict["image"]  # Extract actual PIL Image
#     image.save(f"image_{i}.png")
