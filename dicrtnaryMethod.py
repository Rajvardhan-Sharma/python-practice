#data banane ke kaam aati h #lsit jashi h h but thodi alag h 
mark={
    "raj":70,
    "roshan":98,
    "nitya":100,
    "shubham":5000
}
print(mark , type(mark))
#item ye item set bata deta h ish ka kon sa item h 1
print(mark.items())
#keys se keys mil jati h 2
print(mark.keys())
#values se value print ho jati h  3
print(mark.values())
#ish ko update bhi kar sakte h update se jashe nitya ke number kam karne h kyuki ye mutable h 
mark.update({"nitya": 99})
print(mark)
#kishiu ko add bhi kar sakte h 
mark.update({"ram": 99})
print(mark)
#kishi ki value nikal ne ke lie get use hota h 
mark.get(("roshan"))
print(mark)