import asyncio
import builtins
builtins.asyncio = asyncio
import app
print("FUNCTIONS:", [x for x in dir(app) if not x.startswith("__")])
