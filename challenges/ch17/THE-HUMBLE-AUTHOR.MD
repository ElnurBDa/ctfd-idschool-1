# Title

The Humble Author

# Category and Tag

forensics

## Description

Someone played in my network, check the logs.

## To Prepare

- The Flag: `IDSCTF{thank-you-for-the-getting-the-flag-out}`
- prepare a `pcap` file:

```bash
# Prep
mkdir theshare
echo 'IDSCTF{thank-you-for-the-getting-the-flag-out}' > theshare/flag.txt
docker run -d --name ftp \
  -p 21:21 \
  -p 21100-21110:21100-21110 \
  -e FTP_USER=myuser \
  -e FTP_PASS=mypassword \
  -e PASV_ADDRESS=192.168.181.1 \
  -e PASV_MIN_PORT=21100 \
  -e PASV_MAX_PORT=21110 \
  -v "$(pwd)/theshare:/home/vsftpd/myuser" \
  fauria/vsftpd

# Listen
sudo tcpdump -i eth0 -w capture.pcap

# Action: generate diffirent kind of traffic, especially:
ftp 192.168.181.1
ftp > ls
ftp > get flag.txt

```

## To Solve

Wireshark solves it

## Points

100

## Hint

### 1st Hint (-30 points)

Wireakula
