terraform { required_providers { docker = { source = "kreuzwerker/docker", version = "~> 3.0" } } }
provider "docker" {}

# Network (optional, use default bridge)
resource "docker_image" "web-frontend" {
  name = "nginx:stable-alpine"
  keep_locally = true
}
resource "docker_container" "web-frontend" {
  name  = "web-frontend"
  image = docker_image.web-frontend.latest
  ports {
    internal = 80
    external = 8088
  }
  mounts {
    target = "/usr/share/nginx/html/index.html"
    source = "${path.module}/generated/web-frontend_index.html"
    type   = "bind"
    read_only = false
  }
}
