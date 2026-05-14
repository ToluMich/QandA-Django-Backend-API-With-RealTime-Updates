First get the Redis Server running on your PC.
Using the WSL Ubuntu will be fine for a windows Machine.

these are the commandds that you can run to execute these feature in the Redis server. Note that Redis is not a Windows Package, it is for Linux.

sudo apt update

sudo apt install redis-server  [Installs the  Redis]

sudo service redis-server start   [to Start the service]

redis-cli ping  [Testing it. If it responds with PONG, you're good to go.]
if peradventure you need to see the configuration of Redis, go to 

sudo cat /etc/redis/redis.conf

Install these first: pip install channels channels-redis daphne
