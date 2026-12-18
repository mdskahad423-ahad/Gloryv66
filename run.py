import asyncio
import builtins
import runpy

builtins.asyncio = asyncio
runpy.run_path("app.py", run_name="__main__")
