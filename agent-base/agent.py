import sys
import time
import logging
import uuid
import random

from kazoo.client import KazooClient
from AgentInstance import AgentInstance

# Configure logging for kazoo to see what it's doing
logging.basicConfig(level=logging.INFO)

# Set the ZooKeeper server address
ZOOKEEPER_HOSTS = '127.0.0.1:2181'


num = random.randint(1, 100)
BASE_PATH = "/dhauli/agents/my-agent"

def create_ephemeral_node():
    """
    Connects to ZooKeeper and creates an ephemeral node.
    The node will be automatically deleted when the script exits or crashes.
    """
    client = None
    try:
        # Create a KazooClient instance
        client = KazooClient(hosts=ZOOKEEPER_HOSTS)

        # Start the client. This will block until a connection is established.
        client.start()
        print(f"Successfully connected to ZooKeeper at {ZOOKEEPER_HOSTS}")


        unique_id = uuid.uuid4()

        service_data = AgentInstance(
            id = str(unique_id),
            version="1.0.0",
            fqdn="agent-a.mypods.gb.com",
            protocol="http",
            ip="127.0.0.1",
            port=8080,
            topicName="my-agent-topic"
        )

        parent_path = BASE_PATH + "/instances"
        client.ensure_path(parent_path)
        print(f"Ensured parent path exists: {parent_path}")

        node_path = f"{parent_path}" + f"/{unique_id}"
        node_data = service_data.to_json().encode('utf-8')
        client.create(node_path, node_data, ephemeral=True)
        

        print(f"Ephemeral node created at: {node_path}")
        print("This node will be automatically deleted when this script exits.")

        # Keep the client running until you press Ctrl+C to stop the script.
        print("\nPress Ctrl+C to exit the script and see the node disappear from ZooKeeper.")
        while True:
            time.sleep(10)

    except KeyboardInterrupt:
        print("\nKeyboard interrupt received. Stopping client and exiting.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if client:
            client.stop()
            client.close()
            print("Client stopped and connection closed.")

if __name__ == "__main__":
    create_ephemeral_node()
