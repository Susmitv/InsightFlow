import pytesseract
from PIL import Image
def imagetotext(image_path):
    try:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
        FinalText = "\n".join(
            line.strip()
            for line in text.splitlines()
            if line.strip()
        )

        confdata = pytesseract.image_to_data(
            image,
            output_type=pytesseract.Output.DICT
        )
        confscores = []

        for conf in confdata["conf"]:
            try:
                conf_value = int(conf)

                if conf_value > 0:
                    confscores.append(conf_value)

            except ValueError:
                continue

        avg_confi = (
            sum(confscores) / len(confscores)
            if confscores
            else 0
        )
        warning = None
        if len(FinalText)<5:
            warning="Small Text Detected"

        response= {
            "ExtractedText": FinalText,
            "confidence": round(avg_confi / 100, 2)
        }
        if warning:
            response["warning"]=warning
        return response
    
    except Exception as error:
        return {
            "text": "",
            "confidence": 0,
            "error": str(error)
        }