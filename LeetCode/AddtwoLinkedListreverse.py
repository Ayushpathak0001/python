class ListNode:
    def __init__(self,val=0,next=None):
        self.next=next
        self.val=val
        
l1=ListNode(2)
l1.next=ListNode(4)
l1.next.next=ListNode(3)

l2=ListNode(5)
l2.next=ListNode(6)
l2.next.next=ListNode(4)


class Solution:
    def add(self,l1,l2):
        dummy=ListNode(0)
        current=dummy
        carry=0
        
        while(l1 or l2 or carry):
            x=l1.val if l1 else 0
            y=l2.val if l2 else 0
            
            total=x+y+carry
            digit=total%10
            carry=total//10
            
            current.next=ListNode(digit)
            current=current.next
            
            if l1:
                l1=l1.next
                
            if l2:
                l2=l2.next
                
        return dummy.next
    
    
obj=Solution()
result=obj.add(l1,l2)

while result:
    print(result.val,end="->")
    result=result.next
    
print("None")