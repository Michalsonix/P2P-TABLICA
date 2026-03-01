import threading
import socket
import json
import time
import uuid
from storage import Storage
from config import TCP_PORT, UDP_PORT, BROADCAST_INTERVAL

class P2P:
    def __init__(self, storage, my_ip, computer_name):
        self.storage = storage
        self.peers = set()
        self.my_ip = my_ip
        self.name = computer_name

        self.lock = threading.Lock()
        self.tcp_thread = threading.Thread(target=self.tcp_server, daemon=True)
        self.udp_thread = threading.Thread(target=self.udp_broadcast, daemon=True)

    def start(self):
        self.tcp_thread.start()
        self.udp_thread.start()

    # UDP broadcast discovery
    def udp_broadcast(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.bind(("", UDP_PORT))
        while True:
            try:
                message = json.dumps({"ip": self.my_ip, "name": self.name})
                sock.sendto(message.encode("utf-8"), ('<broadcast>', UDP_PORT))
                sock.settimeout(1)
                try:
                    data, addr = sock.recvfrom(1024)
                    peer = json.loads(data.decode("utf-8"))
                    if peer["ip"] != self.my_ip:
                        if peer["ip"] not in self.peers:
                            self.peers.add(peer["ip"])
                            # poproś nowego peera o historię
                            threading.Thread(target=self.request_history, args=(peer["ip"],), daemon=True).start()
                except socket.timeout:
                    pass
            except Exception as e:
                print("UDP error:", e)
            time.sleep(BROADCAST_INTERVAL)

    # TCP server to receive messages
    def tcp_server(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind(('', TCP_PORT))
        s.listen()
        while True:
            conn, addr = s.accept()
            threading.Thread(target=self.handle_client, args=(conn,), daemon=True).start()

    def handle_client(self, conn):
        try:
            data = conn.recv(4096)
            msg = json.loads(data.decode("utf-8"))
            if isinstance(msg, list):
                # lista wiadomości (history request)
                for m in msg:
                    self.add_and_broadcast(m)
            else:
                self.add_and_broadcast(msg)
        except Exception as e:
            print("TCP handle error:", e)
        finally:
            conn.close()

    def add_and_broadcast(self, msg):
        with self.lock:
            if self.storage.add_message(msg):
                self.broadcast(msg)

    # Send to all peers
    def broadcast(self, msg):
        for peer_ip in list(self.peers):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(2)
                s.connect((peer_ip, TCP_PORT))
                s.send(json.dumps(msg).encode("utf-8"))
                s.close()
            except:
                self.peers.discard(peer_ip)

    # create and send message
    def send_message(self, text):
        import time
        msg = {
            "id": str(uuid.uuid4()),
            "timestamp": int(time.time()*1000),
            "author": f"{self.name}@{self.my_ip}",
            "text": text
        }
        self.add_and_broadcast(msg)

    # request history from a peer
    def request_history(self, peer_ip):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(3)
            s.connect((peer_ip, TCP_PORT))
            s.send(json.dumps(self.storage.get_messages()).encode("utf-8"))
            s.close()
        except:
            self.peers.discard(peer_ip)