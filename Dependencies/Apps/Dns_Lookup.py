import socket
import time
import webbrowser


def dns(Main_Inp, Done_Msg2):
    if Main_Inp != "dns":
        return False

    hostname = "Netron.com"
    port = 443

    try:
        addrinfos = socket.getaddrinfo(
            hostname,
            port,
            type=socket.SOCK_STREAM,
        )
    except socket.gaierror as exc:
        print("DNS lookup failed:", exc)
        return False

    addresses = sorted({info[4][0] for info in addrinfos})
    if not addresses:
        print("DNS lookup returned no addresses.")
        return False

    print("DNS results for", hostname)
    for address in addresses:
        print(address)

    print(Done_Msg2)
    time.sleep(0.3)
    return True