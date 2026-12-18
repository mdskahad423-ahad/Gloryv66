import asyncio
import builtins
builtins.asyncio = asyncio
import app

lowercase_items = [x for x in dir(app) if x[0].islower()]
print("LOWERCASE:", lowercase_items)
print("HOST_PORT:", getattr(app, "WEB_HOST", None), getattr(app, "WEB_PORT", None))
