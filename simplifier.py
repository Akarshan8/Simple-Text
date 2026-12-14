import re

#  simplify the text
 
def simplify_text(text):

    replacements = {
        "utilization": "use",
        "significantly": "greatly",
        "contemporary": "modern",
        "demonstrate": "show",
        "approximately": "about",
        "purchase": "buy",
        "assist": "help",
        "require" : "need",
        "obtain" : "get",
        "commence" : "start",
        "terminate" : "end",
        "sufficient": "enough",
        "numerous" : "many",
        "individual" : "person",
        "additional" : "extra",
        "attempt" : "try",
        "important" : "needed",
        "difficult" : "hard",
        "complete" : "finish",
        "communicate" : "talk",
        "information" : "details",
        "necessary" : "need",
        "approximately" : "about",
        "select" : "choose",
        "construct" : "build",
        "assist" : "help",
        "discover" : "find",
        "explain" : "describe",
        "purchase" : "buy"

    }

    for difficult, simple in replacements.items():
        text = re.sub (
            r"\b" + difficult +  r"\b",
            simple,
            text,
            flags=re.IGNORECASE
        )

    return text
