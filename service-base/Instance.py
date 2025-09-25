import json
from typing import List, Dict, Any

class ServiceInstance:
    """
    A data class to represent a service instance with all its attributes.
    """
    def __init__(self, version: str, id: str, fqdn: str, protocol: str, ip: str, port: int, 
                 topicName: str = "", partitionList: List[int] = []):
        self.id = id
        self.fqdn = fqdn
        self.protocol = protocol
        self.ip = ip
        self.port = port
        self.topicName = topicName
        self.partitionList = partitionList
        self.version = version

    def to_json(self) -> str:
        """
        Serializes the ServiceInstance object to a JSON string.
        """
        # __dict__ provides a dictionary representation of the object's attributes.
        return json.dumps(self.__dict__, indent=2)

    @staticmethod
    def from_json(json_string: str) -> 'ServiceInstance':
        """
        Deserializes a JSON string back into a ServiceInstance object.
        """
        data = json.loads(json_string)
        return ServiceInstance(**data)