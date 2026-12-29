class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:

        right1 = len(nums1)
        right2 = len(nums2)
        left1 = 0
        left2 = 0
        result = []

        while left1 < right1 or left2 < right2:

            if left1 < right1 and left2 < right2 and nums1[left1][0] == nums2[left2][0]:
                result.append([nums1[left1][0], nums1[left1][1] + nums2[left2][1]])
                left1 += 1
                left2 += 1
            elif left1 < right1 and left2 < right2 and nums1[left1][0] != nums2[left2][0]:
                if nums1[left1][0] < nums2[left2][0]:
                   result.append(nums1[left1])
                   left1 += 1
                else:
                    result.append(nums2[left2])
                    left2 += 1   

            elif left1 == right1 and left2 < right2:
                    result.append(nums2[left2])
                    left2 += 1
            elif left2 == right2 and left1 < right1:
                    result.append(nums1[left1])  
                    left1 += 1                 
        
        return result            

        
