class Solution:
    def merge(self, nums1, m, nums2, n):

        i = m - 1      # nums1 ka last actual element
        j = n - 1      # nums2 ka last element
        k = m + n - 1  # Answer store karne ka last index

        # Jab tak nums2 mein elements bache hain
        while j >= 0:

            # Agar nums1 mein element bacha hai aur woh bada hai
            if i >= 0 and nums1[i] > nums2[j]:

                nums1[k] = nums1[i]  # Bada element end mein daalo
                i -= 1               # nums1 mein ek step peeche jao

            else:

                nums1[k] = nums2[j]  # nums2 ka element daalo
                j -= 1               # nums2 mein ek step peeche jao

            k -= 1  # Agli position fill karne ke liye peeche jao