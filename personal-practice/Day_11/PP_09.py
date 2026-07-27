# Explain the use of __name__ == "__main__" in modules with an example.
import demo  # Importing demo
# greet() will not run automatically because __name__ == "__main__" is False when imported.

"""
📖 Paragraph Explanation:
1. __name__ is a special variable set to "__main__" when file runs directly.
2. If module is imported, __name__ = module name.
3. This prevents code from executing on import, only when run directly.
4. Key learning: __name__ == "__main__" is best practice for reusable modules.
"""
