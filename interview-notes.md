## Lists

**Q: range(len(refs)) vs zip(refs, land_acres): which reads better, and why?**

The second one reads better, cause I can easily understand that we are getting a pair of these values from both the lists. In the first one tho i have to first read from inside to outside to truly understand what the command is.

Although zip stops silently at the shorter list without giving any error, this is called as silent bug; strict=True raises ValueError and gives error when the list have uneven number of values.