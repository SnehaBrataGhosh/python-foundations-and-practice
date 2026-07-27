# Function that returns multiple values.
def arithmetic_ops(a, b):
    # Step 1: Compute sum, difference, product, quotient
    sum_val = a + b
    diff_val = a - b
    prod_val = a * b
    quot_val = a / b if b != 0 else None
    print(f"sum={sum_val}, diff={diff_val}, prod={prod_val}, quot={quot_val}")

    # Step 2: Return all values
    return sum_val, diff_val, prod_val, quot_val

# Example run
s,d,p,q = arithmetic_ops(10, 2)
print(f"Returned values: sum={s}, diff={d}, prod={p}, quot={q}")

"""
📖 Paragraph Explanation:
1. Function calculates multiple arithmetic results.
2. Python functions can return multiple values as a tuple.
3. Caller can unpack tuple into separate variables.
"""
