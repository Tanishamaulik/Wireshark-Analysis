# 🦈 Network Traffic Analysis: HTTP Cleartext Login Vulnerability

This project demonstrates a critical skill in network forensics and security assessment: the ability to intercept and extract unencrypted data from a network using **Deep Packet Inspection (DPI)**.

## 🔍 Vulnerability Discovered

We simulated a common security failure where a login form transmits credentials over **unencrypted HTTP** instead of secure HTTPS/TLS.

### Key Finding
By monitoring the network, we proved that anyone with a simple network sniffer can steal user passwords instantly.

* **Vulnerability:** Cleartext transmission of credentials.
* **Proof:** The password was successfully extracted from the **HTML Form URL Encoded** layer of the network packet.

## 🛠️ Project Execution & Skills

### Methodology
1.  **Vulnerability Simulation:** Deployed a local, insecure web server using a **Python script** (`insecure_server.py`) to serve an unencrypted login form on the loopback interface (`127.0.0.1`).
2.  **Traffic Capture:** Used **Wireshark** with the **Loopback Adapter** to monitor all internal traffic.
3.  **Data Extraction:** Filtered the trace for the **HTTP POST request** and performed DPI, locating the password string in **plaintext ASCII** within the packet data.

### Skills Demonstrated
* **Tool Proficiency:** Mastery of **Wireshark** for packet capture and analysis.
* **Protocol Analysis:** Understanding of the difference between HTTP and HTTPS and the structure of the **TCP/IP** and **Application Layers**.
* **Forensics:** Ability to locate and extract application data from raw network streams (Hex Dump Analysis).
* **Vulnerability Mitigation:** Ability to identify security failures and recommend the necessary defense (mandatory **TLS/HTTPS** encryption).

## ⚙️ How to Run the Simulation

To reproduce the vulnerability:

1.  **Navigate** to the project folder (`wireshark-analysis`).
2.  **Start the Insecure Server:**
    ```bash
    python insecure_server.py
    ```
3.  **Generate Traffic:** Visit `http://127.0.0.1:8080` in your browser and submit test credentials.
4.  **Analyze:** Use Wireshark to capture the traffic and apply the `http.request` filter to find the plaintext password.
