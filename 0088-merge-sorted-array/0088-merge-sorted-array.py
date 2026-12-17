class Solution(object):
    def merge(self, nums1, m, nums2, n):
        # Step 1: Set pointers at the end of valid elements
        i = m - 1          # nums1 ke last real element ka index
        j = n - 1          # nums2 ke last element ka index
        k = m + n - 1      # nums1 ke total last index (placement pointer)

        # Step 2: Jab tak nums2 ke saare elements place na ho jayein
        while j >= 0:
            # Agar nums1 mein elements bache hain aur nums1[i] bada hai
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                # Warna nums2[j] ko place karo
                nums1[k] = nums2[j]
                j -= 1
            k -= 1         # Placement pointer ek step peeche lao
