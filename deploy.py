
from pyinfra.operations import apt, files, server

# 1. Update package repositories
apt.update(
    name="Update Ubuntu packages",
    _sudo=True,
)

# 2. Install Nginx
apt.packages(
    name="Install Nginx",
    packages=["nginx"],
    _sudo=True,
)

# 3. Deploy website
files.put(
    name="Deploy website",
    src="website/index.html",
    dest="/var/www/html/index.html",
    user="root",
    group="root",
    mode="644",
    _sudo=True,
)

# 4. Start and enable Nginx
server.service(
    name="Start Nginx",
    service="nginx",
    running=True,
    enabled=True,
    _sudo=True,
)
