import re

def regex(text):
    
    return re.findall(r'https?://[^\s]+|www.[^\s]+', text.lower())