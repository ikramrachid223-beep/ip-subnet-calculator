# IP & Subnet Calculator
Simple web app built with Python & Flask to calculate IPv4 network info: network address, broadcast, subnet mask, CIDR, usable IP range, and private/public detection.

## Features

* Calculate Network Address
* Calculate Broadcast Address
* Display Subnet Mask
* Display CIDR Prefix
* Identify Private and Public IP addresses
* Calculate First Usable IP
* Calculate Last Usable IP
* Display Total Addresses
* Calculate Usable Hosts

## Technologies Used

* Python
* Flask
* HTML5
* CSS3
* Python `ipaddress` library

## Project Structure

```text
ip-subnet-calculator/
│
├── app.py
├── calculator.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd ip-subnet-calculator
```

3. Install Flask:

```bash
python -m pip install flask
```

## How to Run

Run the application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Example

Input:

```text
192.168.1.10/24
```

Expected results:

| Information       | Result        |
| ----------------- | ------------- |
| Network Address   | 192.168.1.0   |
| Broadcast Address | 192.168.1.255 |
| Subnet Mask       | 255.255.255.0 |
| First Usable IP   | 192.168.1.1   |
| Last Usable IP    | 192.168.1.254 |
| Usable Hosts      | 254           |

## Author

Developed as a networking learning project.

## License

This project is open source and available for educational purposes.
