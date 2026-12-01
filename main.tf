terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.2"
    }
  }
}

provider "docker" {
  host = "npipe:////./pipe/docker_engine"
}

resource "docker_image" "fibonacci_img" {
  name         = "makseeman/exam:latest"
  keep_locally = true
}

resource "docker_container" "fibonacci_tf" {
  name  = "fibonacci-terraform"
  image = docker_image.fibonacci_img.image_id
  ports {
    internal = 5000
    external = 5001
  }
  restart = "unless-stopped"
}