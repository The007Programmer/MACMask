problem statement: internet usage is limited, runs out very fast
solution: reset mac address and reattempt login

edit 1/15/26: idea to use byobu

solution steps:
1. determine currently connected network
    - `nmcli connection show` --> from list; if line has `wlp0s20f3`, save as "current"
2. detect if limit reached (connectivity 0; cron job of specified time)
    - `ping 1.1.1.1`, quit after length of time before next cron job run :wthink:
3. reset mac:
    -  `nmcli connection modify "{current}" 802-11-wireless.cloned-mac-address random` --> resets mac for that adress
4. `nmcli connection up "{current}"` --> reconnects it
5. follow browser steps manually

bit more info on what the 802-11 really meant:

- 802.11 is the wifi network standard; 802.xx is for that stuff (layer 8 is the data link layer)
    
    - wtf is a layer:
        - Layer 1 – Physical
        - Radio waves (Wi-Fi)
        - Voltages, frequencies
        - No addresses, just signals

        Layer 2 – Data Link
        - MAC addresses
        - Frames
        - Switching
        - Ethernet / Wi-Fi (802.3 / 802.11)

        Layer 3 – Network
        - IP addresses
        - Routing
        - Subnets

        Layer 4 – Transport
        - TCP / UDP
        - Ports

        Layer 5 – Session
        - keep-alives, resumes
        - reconnect/restart session
        - transport gone == break

        Layer 6 – Presentation
        - TLS encryption and encoding work
        - session key stores
        - connection drop == reset

        Layer 7 – Application
        - HTTP, HTTPS, SSH logic
        - retries, auth, userstate
        - shows disconnect to user

    - changing something on layer previous changes how the stack in front of it is affected