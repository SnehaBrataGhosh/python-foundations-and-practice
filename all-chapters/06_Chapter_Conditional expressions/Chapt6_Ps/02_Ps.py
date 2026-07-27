# This program shows whether if you are passed in three subjects with 40% overall minimum of 33% in each subject or failed

sub1 = 35
sub2 = 42
sub3 = 50

total = sub1 + sub2 + sub3
percentage = total / 3

if percentage >= 40 and sub1 >= 33 and sub2 >= 33 and sub3 >= 33:
    print("Passed")
else:
    print("Failed")
