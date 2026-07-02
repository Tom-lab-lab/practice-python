def count_ch(text):             
    counts={}
    for ch in text:
        counts[ch]=counts.get(ch, 0)+1
    return counts
print(count_ch("aruna"))



def is_anagram(text1,text2):                      
    if len(text1)!=len(text2):
        return False
    else:
        return count_ch(text1)==count_ch(text2)
print(is_anagram("anagram","nagaram"))
print(is_anagram("malayalam","malayalam"))



def longest_word(text):                           #time complexity:O(n^2)
    words=text.split()
    longest=''
    for w in words:
        if len(w)>len(longest):
            longest=w
    return longest
print(longest_word("you look handsome"))



def count_vowel_consonants(text):                   #time complexity:O(n^2)
    vowels=set('aeiouAEIOU')
    v=c=0
    for ch in text:
        if ch.isalpha():
            if ch in vowels: v+=1
            else: c+=1
    return (v,c)
print(count_vowel_consonants("animal"))


def remove_spaces(text):
    result=''
    for ch in text:
        if ch!=' ':
            result+=ch
    return result
print(remove_spaces("put up yourself first"))

def first_non_repeating(text):
    char_counts = count_ch(text)
    for ch in text:
        if char_counts[ch] == 1:
            return ch
    return None
print(first_non_repeating("swiss"))


# pangram
def is_pangram(s):
    s = s.lower()
    for ch in "abcdefghijklmnopqrstuvwxyz":
        if ch not in s:
            return False
    return True
text = input("Enter a sentence: ")
if is_pangram(text):
    print("Pangram")
else:
    print("Not a Pangram")