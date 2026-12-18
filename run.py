import os
import sys
import asyncio
import builtins

builtins.asyncio = asyncio
port = int(os.environ.get("PORT", 8080))
os.environ["WEB_HOST"] = "0.0.0.0"
os.environ["WEB_PORT"] = str(port)

import app
app.ADMIN_PASSWORD = "ahad1234"
for name in dir(app):
    obj = getattr(app, name)
    if type(obj).__name__ == "Flask":
        sys.stderr.write(f"Starting Flask ({name}) on port {port}...\n")
        obj.run(host="0.0.0.0", port=port)
        sys.exit(0)
    elif type(obj).__name__ == "FastAPI":
        import uvicorn
        sys.stderr.write(f"Starting FastAPI ({name}) on port {port}...\n")
        uvicorn.run(obj, host="0.0.0.0", port=port)
        sys.exit(0)

for fn_name in ["main", "run", "start", "start_web", "run_web", "start_server", "run_server"]:
    fn = getattr(app, fn_name, None)
    if callable(fn):
        sys.stderr.write(f"Calling function {fn_name}()...\n")
        if asyncio.iscoroutinefunction(fn):
            asyncio.run(fn())
        else:
            fn()
        sys.exit(0)

sys.stderr.write("LOWERCASE_DEBUG: " + str([x for x in dir(app) if x[0].islower()]) + "\n")
