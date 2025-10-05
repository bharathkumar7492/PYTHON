from dataclasses import replace

name = "bharath kumar"
# print(name)

# 1.upper()

uname = name.upper()
print(uname)

# 2.lower
lname = name.lower()
print(lname)

# 3.swapcase
name2 = "Bharath KUmar"
swname = name2.swapcase()
print(swname)

# 4.captalize
cname = name2.capitalize()
print(cname)

# 5.title
tname = name2.title()
print(tname)

# 6.index(ele,si,ei)
# iname = name.index("r")
iname = name.index("r",6,13)
print(iname)

# 7.rindex(ele,si,ei)

rname = name.rindex("a")
print(rname)

# 8.find(ele,si,ei)

fname = name.find("t",1)
print(fname)

# 9.rfind(ele,si,ei)

rfname = name.rfind("a")
print(rfname)

# 10.count(ele,si,ei)

cname = name.count("a")
print(cname)

# 11.replace(old substring,new substring,count)

str = "appa appa"
rstr = str.replace("p","m",2)
print(rstr)

# 12.join()

jstr = "-".join(str)
print(jstr)

# 13.split(seperator,maximumsplite)

sstr = str.split()
print(sstr)

# 14.rsplit(s,ms)

# rsstr = str.rsplit("p")
rsstr = str.rsplit()
print(rsstr)

# 15.strip()
a= "@@bharath@@%$@@"
stripstr = a.strip("@")
print(stripstr)

#16.lstrip()
lstripstr = a.lstrip("@")
print(lstripstr)

# 17.rstrip()
rstripstr = a.rstrip("@")
print(rstripstr)

# ==============================================     indexing        =============================
# [si,ei,step]
number = "1234-4565-6879-56658"

# 1st 4num
print(number[2])
print((number[2:4]))
print(number[4:9])
print(number[-1:])
print(number[::2])

creditnum = number[-5:]
print(f"xxxx-xxx-x{creditnum}")