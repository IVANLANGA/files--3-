"""
UDP Receiver Implementation
For text and video communication system
Author: Eduvos Lecturer Interview Candidate
"""

import socket

def create_udp_receiver(host='0.0.0.0', port=5000, buffer_size=65535):
    """
    Create and bind UDP socket for receiving data.
    
    Args:
        host (str): IP address to bind to (default: 0.0.0.0 for all interfaces)
        port (int): Port number to listen on (default: 5000)
        buffer_size (int): Maximum packet size in bytes (default: 65535)
    
    Returns:
        socket.socket: Bound UDP socket ready to receive
    
    Justification: bind() associates the socket with a specific network
    interface and port. Using 0.0.0.0 allows receiving on all network
    interfaces. Buffer size of 65535 bytes accommodates maximum UDP packet size.
    """
    # Create UDP socket (SOCK_DGRAM = datagram/UDP)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    # Bind socket to address and port to start listening
    # bind() is REQUIRED for receivers - without it, the OS doesn't know
    # which application should receive packets sent to this port
    sock.bind((host, port))
    
    print(f"UDP Receiver bound to {host}:{port}")
    print(f"Buffer size: {buffer_size} bytes")
    print("Listening for incoming packets...\n")
    
    return sock


def receive_data(sock, buffer_size=65535):
    """
    Receive UDP packet and sender information.
    
    Args:
        sock (socket.socket): Bound UDP socket
        buffer_size (int): Maximum bytes to receive
    
    Returns:
        tuple: (data, sender_address) where data is bytes and 
               sender_address is (host, port) tuple
    
    Justification: recvfrom() blocks until data arrives, then returns both
    the data and the sender's address. This is crucial for UDP since there's
    no persistent connection - we need to know who sent each packet.
    """
    # recvfrom() blocks until packet arrives
    # Returns: (data_bytes, (sender_ip, sender_port))
    data, address = sock.recvfrom(buffer_size)
    return data, address


def process_text_message(data, address):
    """
    Process received text message.
    
    Args:
        data (bytes): Raw packet data
        address (tuple): Sender's (host, port)
    
    Justification: Decode UTF-8 bytes to string and strip the TEXT:
    prefix we added in the transmitter.
    """
    # Remove "TEXT:" prefix and decode from bytes to string
    message = data[5:].decode('utf-8')
    print(f"[TEXT] From {address[0]}:{address[1]}")
    print(f"       Message: {message}\n")


def process_video_frame(data, address):
    """
    Process received video frame.
    
    Args:
        data (bytes): Raw video frame data
        address (tuple): Sender's (host, port)
    
    Justification: In production, this would decode and display the frame.
    For demo purposes, we just log receipt.
    """
    print(f"[VIDEO] From {address[0]}:{address[1]}")
    print(f"        Frame size: {len(data)} bytes\n")


def listen_continuously(sock):
    """
    Main receiver loop - continuously processes incoming packets.
    
    Args:
        sock (socket.socket): Bound UDP socket
    
    Justification: UDP receivers run in an infinite loop since packets can
    arrive at any time. Each packet is processed independently - this is
    the stateless nature of UDP.
    """
    packet_count = 0
    
    try:
        while True:
            # Receive packet (blocks until data arrives)
            data, address = receive_data(sock)
            packet_count += 1
            
            # Distinguish between text and video based on prefix
            if data.startswith(b"TEXT:"):
                process_text_message(data, address)
            else:
                # Assume all other data is video
                process_video_frame(data, address)
            
            print(f"Total packets received: {packet_count}")
            print("-" * 50)
            
    except KeyboardInterrupt:
        print("\n\nReceiver stopped by user (Ctrl+C)")
    except Exception as e:
        print(f"\nError during reception: {e}")
    finally:
        print(f"\nTotal packets processed: {packet_count}")


def main():
    """
    Main demonstration function.
    Creates receiver and starts listening loop.
    """
    # Configuration
    LISTEN_HOST = '0.0.0.0'  # Listen on all network interfaces
    LISTEN_PORT = 5000
    BUFFER_SIZE = 65535  # Max UDP packet size
    
    print("=" * 60)
    print("UDP RECEIVER - Text and Video Communication System")
    print("=" * 60)
    
    # Create and bind socket
    sock = create_udp_receiver(LISTEN_HOST, LISTEN_PORT, BUFFER_SIZE)
    
    # Start listening
    listen_continuously(sock)
    
    # Cleanup (reached only after KeyboardInterrupt)
    sock.close()
    print("Socket closed")


if __name__ == "__main__":
    main()
