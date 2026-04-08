def encrypt(word):
    # Step1 : reverse the word
    reverse_word = word[::-1]
    
    # Step2 : replace vowels
    replace_word = ""
    for char in reverse_word:
        if char ==  "a": 
            replace_word += "0"
        elif char ==  "e": 
            replace_word += "1"
        elif char ==  "o": 
            replace_word += "2"
        elif char ==  "u": 
            replace_word += "3"
        else:
            replace_word += char
        # if this character isn't a vowel(母音), just keep is as-is
    
    # Step3 : add "aca" at the end
    add_aca_word = replace_word + "aca"
    
    return add_aca_word
 
try:   
    word = input()
    print(encrypt(word))
except EOFError:
    pass
except UnicodeEncodeError:
    print("Invalid input")