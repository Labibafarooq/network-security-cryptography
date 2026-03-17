FROM nginx 
RUN apt update && apt install iproute2 -y 
ENTRYPOINT nginx
