'''variable scope = where a variable is visible and accessible.
scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in
                    preference given by (LEGB) order.
         means python check 1st localscope if it's not there then enclosed ,then global then built-in '''

'''                      >> Local Scope <<              '''

''' Here variable 'a' is local to fun1()  and  variable 'b' is local to fun2(),
 means functions only see and access only inside them'''

# def fun1():
#     a = 1
#     print(a)
#
# def fun2():
#     b = 2
#     print(b)

# def fun1():
#     x = 1
#     print(x)
#
# def fun2():
#     x = 2
#     print(x)
#
# fun1()
# fun2()

# -----------------------------------------------

'''                     >> Enclosed scope <<                             '''
''' Here "x" taking a value from fun2(), since "x" is not there it will take from fun1(),
just like lexical scoping in js '''

# def fun1():
#     x = 1
#     def fun2():
#         x = 2
#         print(x)
#     fun2()
# fun1()
'''👆🏻 here "x" value is there so it take from local scope'''

# def fun1():
#     x = 1
#     def fun2():
#         print(x)
#     fun2()
# fun1()
'''👆🏻 here "x" value is not in local scope so take from fun1()'''

'''                       >>  Global scope <<                                                             '''
''' value is given outside commonly , both function access that value '''

# def fun3():
#     print(x)
#
# def fun4():
#     print(x)
#
# x = 3
# fun3()
# fun4


'''                     >> Built- in scope <<                   '''


from math import e
'''e value is 2.718281828459045, if i give global scope it take that bcaz preference take by (LEGB) order'''

def fun():
    print(e)

e = 10
fun()