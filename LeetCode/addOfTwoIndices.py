num=[35,64,25,74,46,63,46]
target=109

class Solution():
    def add(self,num,target):
        for i in range(len(num)):
            for j in range(i+1,len(num)):
                if num[i]+num[j]==target:
                    return [i,j]
                
obj=Solution()
result=[]
result.append(obj.add(num,target))
print(result)