# Show the difference between import math and from math import *.
import math  # Import the math module
print("Using math.sqrt:", math.sqrt(25))  
# Access functions with module name prefix (math.sqrt).

from math import *  # Import everything from math into current namespace
print("Using sqrt directly:", sqrt(25))  
# Now we can use sqrt() directly without 'math.' prefix.

"""
📖 Paragraph Explanation:
1. `import math` → requires prefix math. (e.g., math.sqrt()).
2. `from math import *` → all functions are imported directly (e.g., sqrt()).
3. But `from ... import *` may cause conflicts if two modules have same function names.
4. Key learning: Prefer `import math` for clarity, use `from math import ...` selectively.
"""
