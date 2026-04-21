def count_vowel(n):
    count =0

    for i in n:
        if i.isalpha():
         if i.lower() in 'aeiou':
            count+=1
    return count
        
n = "hello world"
print(count_vowel(n))


def count_vol_con(n):
   vowel =0
   con = 0
   v=[]
   c =[]
   for i in n:
      if i.isalpha():
         if i.lower() in "aeiou":
            vowel+=1
            v.append(i)
            
         else:
             con+=1
             c.append(i)
            
   print("count of vowels and consonants are",vowel,con)
   print("vowel are",v)
   print("consonants are",c)
             
   return vowel , con


n = "hello Programming "

print(count_vol_con(n) )

