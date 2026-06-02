from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf_report(data, output_path):

    doc = SimpleDocTemplate(output_path)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Smart Farming Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1,12))

    content.append(
        Paragraph(
            f"Soil Type: {data['soil_type']}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Farming Score: {data['farming_score']}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Suitability: {data['suitability']}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Recommended Crops: {', '.join(data['recommended_crops'])}",
            styles["Normal"]
        )
    )

    doc.build(content)

    return output_path