# Week 6 – Docker, SearXNG and Nginx Virtual Hosts
## Live Website

[Open Week 6 Website](http://128.214.252.10/viikko6/)
## 1. Docker and SearXNG

Docker was installed on the Ubuntu server.

SearXNG was deployed using the official Docker image:

- Image: `searxng/searxng:latest`
- Container name: `searxng`
- Local port: `8080`
- Restart policy: `unless-stopped`

The container was configured to listen on localhost only.

The application was tested and confirmed to work.

Public URL:

http://128.214.252.10/salainenhakukone/

## 2. Nginx Reverse Proxy

Nginx was configured as a reverse proxy for SearXNG.

The URL `/salainenhakukone/` forwards requests to:

`http://127.0.0.1:8080/`

The configuration was tested using `nginx -t` and a local HTTP request.

## 3. Dynamic DNS

The assigned hostname was configured:

`srv064.dyn.oulu.net`

The hostname resolves to the server's public IP address:

`128.214.252.10`

The DNS record was verified using a public DNS resolver.

## 4. SSL Certificate and HTTPS

A wildcard certificate for `*.dyn.oulu.net` was installed.

Certificate files were stored in:

`/etc/nginx/ssl/dyn-oulu/`

Nginx was configured to use the certificate for HTTPS connections on TCP port 443.

The HTTPS connection was tested successfully and returned HTTP 200 OK.

## 5. Nginx Virtual Hosts

Two separate websites were configured with different document roots.

### HTTPS website

Hostname:

https://srv064.dyn.oulu.net

Document root:

`/var/www/srv064-site`

### HTTP website

Hostname:

http://fip-128-214-252-10.kaj.poutavm.fi

Document root:

`/var/www/fip-site`

Both websites were tested successfully and returned HTTP 200 OK.

The websites display different HTML content.

The HTTP version of `srv064.dyn.oulu.net` also serves the same page as its HTTPS version.

## 6. Screenshots

The following screenshots document the Docker deployment:

- `screenshots/docker-ps.png` – Running Docker containers.
- `screenshots/docker-stats.png` – Docker container resource usage.

## 7. Verification

The following tests were completed:

- Docker container running.
- SearXNG accessible through the Nginx reverse proxy.
- Dynamic DNS resolving to the server.
- Wildcard SSL certificate installed.
- HTTPS working on port 443.
- Both Nginx virtual hosts serving separate websites.
- Nginx configuration test successful.
