import socket
import uuid


INSTANCE_ID = (
    f"{socket.gethostname()}-"
    f"{str(uuid.uuid4())[:8]}"
)