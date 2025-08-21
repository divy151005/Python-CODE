words_list=["qwerty","apple","anisha","cherry","quick","color"]
new_dict={}
for word in words_list:
    first_letter=word[0]
    if first_letter not in new_dict:
        new_dict[first_letter]=[]
    new_dict[first_letter].append(word)
    print(new_dict)
