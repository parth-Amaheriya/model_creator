d={
    'name':"parth",
    'age':29,
    'interest':['cricket','game','movie',],

    'addr':{
          'city':'ahmedabad',
          'road':'pirana',
          'state':'gujarat',
    }
}

def checkTypes(d):
    ans={}
    if isinstance(d,dict):
        for k,v in d.items():
            if isinstance(v,dict) or isinstance(v,list):
               x=checkTypes(v)
               ans[k]=x
            else:
                ans[k]=type(v).__name__
        return ans
    elif isinstance(d,list):
        ans=[]
        for k in d:
            if isinstance(k,dict) or isinstance(k,list):
               x=checkTypes(k) 
               ans.append(x) 
            else:
                ans.append(type(k).__name__)   
            
        return ans                 

print(checkTypes(d))


# def checkTypes(d,ans):
#     for k,v in d.items():
#         if isinstance(v,dict):
#            ans[k]=type(v)
#            checkTypes(v,ans) 
#         else:
#             ans[k]=type(v)
#     return ans

# print(checkTypes(d,{}))