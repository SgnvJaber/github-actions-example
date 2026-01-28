def reverse_word(word):
    result = ""
    index = len(word) -1
    while index>=0:
        result +=word[index]
        index-=1
    return result

print(reverse_word("Saed"))
print(reverse_word("1234abcd"))
print(reverse_word("Adi"))
print(reverse_word("Yitshak"))
print(reverse_word("Rita"))
print(reverse_word("Eliana"))