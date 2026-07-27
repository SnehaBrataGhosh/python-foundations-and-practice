# This programme shows how to replace any string

letter ='''
Dear <Name>, 
You are selected! 
<| Date |>'''

b = letter.replace("<Name>"," Jeet").replace("<| Date |>","12 June")
print(b)