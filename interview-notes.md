## Lists

**Q: range(len(refs)) vs zip(refs, land_acres): which reads better, and why?**

The second one reads better, cause I can easily understand that we are getting a pair of these values from both the lists. In the first one tho i have to first read from inside to outside to truly understand what the command is.

Although zip stops silently at the shorter list without giving any error, this is called a silent bug; strict=True raises ValueError and gives error when the list have uneven number of values.

**Q: What happens in memory when you write b = a for a list? How do you get an independent copy?**

When you write b = a then it makes and alias which has same identity. While we use .copy() which creates a new independent copy.

Right now b = a is 1 object. b = a makes a second reference to the same list object. 
Append on b makes append on a too as they are alias and share the same identity.

**Q: How many items does Python check, in the worst case, for x in my_list?**

Python checks every item one by one by using linear search until it finds the match. In lists such as the refs we used has only 8 items thus the work is very little. For refs the worst case would be 8,  as python has to either check every item until the last if last is the matching item, or else if there is no match it has to check all 8. But in cases where the items are in millions the work is huge. It means O(n), Order n, linear one, it simply means that the number of items increases the search load linearly in direct proportion to the list size.

**Q: What does a negative index do?**

A negative index runs from the end in a list. For example refs[-1] indexes the last item in a list. The formula for it is len(refs) - k.
the valid range is -len(refs) to -1. For 8 items that's -8 to -1, and refs[-9] raises IndexError, the same error as refs[8].
