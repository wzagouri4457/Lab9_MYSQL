import subprocess
import datetime

ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"dump_universite_{ts}.sql"
subprocess.run([
    "mysqldump", "-u", "root", "-pwijdanzagouri2007",
    "--routines", "--triggers", "universite_python",
    "-r", filename
], check=True)
print("Backup saved to", filename)