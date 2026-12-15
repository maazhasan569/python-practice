
sentence = "Wait... what?!   Really!  Wait what?"
sentence = sentence.lower()
str_dic = {}
str_count = -1

new_str = ""

word_freq = 0 
while str_count < len(sentence) -1 : 
    str_count += 1
    if sentence[str_count] in ".?!, ":

        if not new_str.strip() : continue
        if new_str in str_dic :
            str_dic[new_str] += 1
        else:
            str_dic[new_str] = 1
        new_str = ""
        continue

    new_str += sentence[str_count]


print(str_dic)
unique_elem = []
largest_freq = 1
for key , val in str_dic.items() :
    if str_dic[key] == 1 :
        unique_elem.append(key)

    if str_dic[key] > largest_freq :
        largest_freq = str_dic[key]



for key in str_dic :
    if str_dic[key] == largest_freq:
        print(f"{key} is the most repeated word")


print(unique_elem)    
    



