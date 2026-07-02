from urllib.parse import urlparse


def get_slug(url):
    path = urlparse(url).path

    return path.split("/")[-1]