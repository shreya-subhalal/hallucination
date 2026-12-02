import time
from .translation import translate_text

samples = [
    "കൃത്രിമ ബുദ്ധി ലോകത്തെ മാറ്റുന്നു.",
    "செயற்கை நுண்ணறிவு உலகை மாற்றுகிறது."
]

for text in samples:
    print("\nOriginal:", text)

    result = translate_text(text, "en")

    print("Translated:", result)

    time.sleep(5)
