import re #-used for pattern matching-regular expression

stopwords= { "the", "is", "and", "of", "for", "a", "an", "to", "in", "with", "also", "that"}

def clean_txt(text):
    text= text.lower() #convert to lowecase
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text) #remove anything not inside brackets: only letters and spaces and numbers allowed here
    text = " ".join(text.split()) #will split all where spaces are present, then join with a single space
    return text



def remove_stopwords(tokens):
    return [word for word in tokens if word not in stopwords] #iterate through each token, if found in stopwords do not add in returning list

def preprocess(text):
    text = clean_txt(text)
    tokens= text.split()
    remove_stopwords(tokens)
    return " ".join(tokens)


