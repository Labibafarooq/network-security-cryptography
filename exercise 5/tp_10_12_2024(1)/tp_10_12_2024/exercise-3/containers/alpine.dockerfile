FROM alpine
RUN apk add --no-cache iptables bash tcpdump strongswan
RUN wget https://github.com/stunnel/static-curl/releases/download/8.10.1/curl-linux-x86_64-8.10.1.tar.xz
RUN tar -xvf curl-linux-x86_64-8.10.1.tar.xz
RUN mv curl /usr/bin/
