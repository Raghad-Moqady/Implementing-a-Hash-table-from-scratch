from hash import HashTable

ht = HashTable()

print("Insert :")
ht.insert("name", "Raghad")
ht.insert("age", 23)
ht.insert("major", "Computer Engineering")
# للتأكد انه فنكشن الهاش بنفس البرنامج دائما بعطي نفس الرقم الانتجر 
# print(hash("raghad"))
# print(hash("raghad"))
print (ht)
print("Table size:", ht.size)  
print("_"*20)

print("Search:")
print("Search 'name':", ht.search("name"))  
print("Search 'age':", ht.search("age"))     
print("Search 'major':", ht.search("major")) 
print("Search 'city':", ht.search("city"))      
print("_"*20)    

print("Delete:")
print("Deleted 'age':", ht.delete("age")) 
print("Deleted 'city':", ht.delete("city")) 
print (ht)
print("_"*20)

print("Search After Delete:")
print("Search 'age':", ht.search("age")) 
print("_"*20)

print("To see Table after Rehash step by step ,by insert 20 elements :") 
for i in range(20):
    print(f"insert key{i},{i}")
    ht.insert(f"key{i}", i)
    print(ht)
    print("Active Slots in Table:" , ht.count)
    print("Table size:", ht.size)  
    print("load_factor: ", ht.load_factor())
    print("_"*50)
 


