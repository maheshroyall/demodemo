import numpy as np
std_details=[{"name":'a',"age":20,"marks":80},{"name":'b',"age":21,"marks":81},{"name":'c',"age":22,"marks":82},{"name":'d',"age":23,"marks":83},{"name":'e',"age":24,"marks":84}]


def add_std(n,a,m):
    
    std_details.extend([{"name":n,"age":a,"marks":m}])
    print(std_details)



def display_stds():
    print(std_details)

def findcount():
    a=len(std_details)
    print(a)


# def find_topper():
#     a=np.array(std_details)
#     high=max(std_details[][])
#     print(high)


def write_on_files():
    with open("aaa.txt",'a') as ff:
        for i in std_details:
             ff.write(str(i))



add_std("x",25,90)
# findcount()
write_on_files()
# find_topper()
# print(std_details)