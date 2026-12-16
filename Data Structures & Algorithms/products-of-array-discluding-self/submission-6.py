class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Initialize an output array of the same length as nums.
        # Use 1 because it is the multiplicative identity:
        # multiplying any number by 1 does not change its value.
        res = [1] * len(nums)

        # left stores the running product of all elements
        # to the LEFT of the current index.
        # Initially, there are no elements to the left.
        left = 1

        # FIRST PASS: Calculate prefix products.
        # Traverse the array from left to right.
        for i in range(len(nums)):

            # Store the product of all elements BEFORE index i.
            # Do this BEFORE multiplying by nums[i] because
            # the current element must be excluded.
            res[i] = left

            # Include the current element in the running product.
            # This prepares left for the NEXT iteration.
            #
            # IMPORTANT: Multiply by nums[i], not res[i],
            # because nums contains the original numbers.
            left *= nums[i]

        # At this point, res[i] contains the product of
        # every element to the left of index i.

        # right stores the running product of all elements
        # to the RIGHT of the current index.
        # Initially, there are no elements to the right.
        right = 1

        # SECOND PASS: Calculate suffix products.
        # Start at the last index: len(nums) - 1.
        # Stop before -1, so index 0 is included.
        # Step by -1 to traverse backward.
        for i in range(len(nums) - 1, -1, -1):

            # res[i] already contains the prefix product.
            # right contains the suffix product.
            #
            # Multiply them together to get the product
            # of every element EXCEPT the current element.
            res[i] *= right

            # Include the current original element in right.
            # This prepares right for the NEXT iteration
            # as we move toward the left.
            #
            # Again, multiply by nums[i], not res[i].
            right *= nums[i]

        # Every position now contains:
        # product of elements on the left
        # multiplied by product of elements on the right.
        return res

