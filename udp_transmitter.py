"""
UDP Transmitter Implementation
For text and video communication system
Author: Eduvos Lecturer Interview Candidate
"""

import socket
import time

def create_udp_transmitter(host='127.0.0.1', port=5000):
    """
    Create UDP socket for transmitting data.
    
    Args:
        host (str): Target host IP address (default: localhost)
        port (int): Target port number (default: 5000)
    
    Returns:
        socket.socket: Configured UDP socket object
    
    Justification: socket.SOCK_DGRAM specifies UDP protocol (datagram sockets).
    Unlike SOCK_STREAM (TCP), DGRAM sockets are connectionless and faster.
    """
    # AF_INET = IPv4 addressing, SOCK_DGRAM = UDP protocol
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    print(f"UDP Transmitter created, targeting {host}:{port}")
    return sock


def send_text_message(sock, message, receiver_address):
    """
    Send text message via UDP with protocol prefix.
    
    Args:
        sock (socket.socket): UDP socket object
        message (str): Text string to send
        receiver_address (tuple): Tuple of (host, port)
    
    Returns:
        int: Number of bytes sent
    
    Justification: sendto() sends data to a specific destination without
    establishing a connection. We prefix with "TEXT:" for message type
    identification at the receiver side.
    """
    # Encode message with type prefix for receiver to distinguish
    data = f"TEXT:{message}".encode('utf-8')
    
    # sendto() sends datagram to specified address (no connection needed)
    bytes_sent = sock.sendto(data, receiver_address)
    print(f"Sent text ({bytes_sent} bytes): {message}")
    return bytes_sent


def send_video_frame(sock, frame_data, receiver_address):
    """
    Send video frame data via UDP.
    
    Args:
        sock (socket.socket): UDP socket object
        frame_data (bytes): Bytes representing video frame
        receiver_address (tuple): Tuple of (host, port)
    
    Returns:
        int: Number of bytes sent
    
    Justification: Video frames are sent as raw bytes. UDP's low latency
    is critical for real-time video - we can tolerate some packet loss
    but cannot afford TCP's retransmission delays which cause jitter.
    """
    bytes_sent = sock.sendto(frame_data, receiver_address)
    print(f"Sent video frame: {bytes_sent} bytes")
    return bytes_sent


def main():
    """
    Main demonstration function.
    Tests both text and simulated video transmission.
    """
    # Configuration
    RECEIVER_HOST = '127.0.0.1'  # localhost for testing
    RECEIVER_PORT = 5000
    
    # Create transmitter socket
    sock = create_udp_transmitter()
    receiver_addr = (RECEIVER_HOST, RECEIVER_PORT)
    
    try:
        # Send sample text messages
        print("\n=== Sending Text Messages ===")
        send_text_message(sock, "Hello, this is a test message!", receiver_addr)
        time.sleep(0.5)
        send_text_message(sock, "UDP is fast and efficient!", receiver_addr)
        time.sleep(0.5)
        
        # Simulate video frame transmission (random bytes as example)
        print("\n=== Sending Video Frames ===")
        import os
        for i in range(3):
            # Generate random bytes to simulate video frame data
            video_frame = os.urandom(1024)  # 1KB frame
            send_video_frame(sock, video_frame, receiver_addr)
            time.sleep(0.1)  # Simulate frame rate
        
        print("\n=== Transmission Complete ===")
        
    except Exception as e:
        print(f"Error during transmission: {e}")
    finally:
        # Clean up
        sock.close()
        print("Socket closed")


if __name__ == "__main__":
    main()
