import socket               # Used to create network connections
import threading            # Allows multiple threads to run at once
from queue import Queue     # Thread-safe queue for managing ports
import time                 # Used to track runtime


# If no response in 0.6s it moves on
socket.setdefaulttimeout(0.6)

# Lock to prevent multiple threads from printing at the same time
print_lock = threading.Lock()

# Queue to store ports that need to be scanned
q = Queue()

# Function to scan a single port
def portscan(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try: 
        # Try to connect to host
        s.connect((host, port))

        #If connection succeeds, port is open
        # Use a lock so output does not get mixed between threads
        with print_lock:
            print('{} port is open'.format(port))

    except socket.error:
        # If connection fails then the port is closed so ignore it
        pass

    finally:
        # Always close the socket after attempting connection
        s.close()

# Worker thread function
def thread(host):
    # Keep running until program ends
    while True:
        # Get port number
        port_to_scan = q.get()

        # Scan that port
        portscan(host, port_to_scan)

        # Tell queue that the task is done
        q.task_done()

# Main Function
def main():
    target = input('Enter the website or ip:')                                                          # Get target IP
    host = socket.gethostbyname(target)                                                                 # Convert domain name to IP
    amount_of_threads = input('Enter the amount of threads you would like (Recommend 200): ')           # Get number of threads to use
    num_ports = input('Enter the max number of the port range:')                                        # Get range of ports to scan
    starttime = time.time()                                                                             # Start Timer

    # Create and start threads
    for i in range(int(amount_of_threads)):
        t = threading.Thread(target=thread, args=(host,))
        t.daemon = True
        t.start()

    # Add ports to queue
    for ports in range(1, int(num_ports ) + 1):
        q.put(ports)
    #Wait until all ports have been scanned
    q.join()

    #Print runtime
    totalrun = float('%0.2f' %(time.time() - starttime))
    print('Total run time is {}'.format(totalrun))

# Run the program
if __name__ == "__main__":
    main()


