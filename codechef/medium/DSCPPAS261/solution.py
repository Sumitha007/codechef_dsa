class Solution:
    def intersect(self, nums1, nums2):
        # write your code here 
        result = []
        for i in nums1:
            if i in nums2:
                result.append(i)
                nums2.remove(i)
        result.sort()
        return result




            
        