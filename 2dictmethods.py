a={
    "key":"value",

 "marks": "100",
    "list":[1,2,9],
    0:"harry"
}
print(a.items())
print(a.keys())
print(a.values())
a.update({"key":99,"Renuka":87})  
print(a)
print(a.get("marks"))#his will give none
print(a["marks"]) # this will give erorr
a.pop("marks", 100)
a.popitem()


