from urllib.parse import urlparse
import ipaddress
import socket
from langchain_community.document_loaders import WebBaseLoader

## This function gets the Url as a input and validates it to check if it is a public URL or not. It also checks if the URL is valid and does not contain any credentials or non-standard ports. If the URL is valid, it returns the stripped URL; otherwise, it raises a ValueError with an appropriate message.
def validate_public_http_url(url: str) -> str:
    """Basic public-URL validation; production also needs network egress controls."""
    ## url.strip() is used to remove any leading or trailing whitespace from the URL string. 
    ## urlparse(url.strip()) is used to parse the URL into its components (scheme, hostname, port, etc.) for further validation.
    parsed = urlparse(url.strip())

    ## only allow http and https schemes, and ensure the hostname is present. If not, raise a ValueError.
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError("Enter a valid http:// or https:// URL.")
    ## Check if the URL contains credentials (username or password) and raise a ValueError if it does. This is to prevent potential security risks associated with URLs that include sensitive information.
    if parsed.username or parsed.password:
        raise ValueError("URLs containing credentials are not allowed.")
    ## Check if the URL uses a non-standard port (not 80 for HTTP or 443 for HTTPS) and raise a ValueError if it does. This is to ensure that only standard web ports are used, which are more likely to be publicly accessible.
    if parsed.port and parsed.port not in {80, 443}:
        raise ValueError("Only standard HTTP/HTTPS ports are allowed.")
    hostname = parsed.hostname.lower()
    ## Check if the hostname is a local network address (e.g., localhost or .local) and raise a ValueError if it is. This is to prevent access to internal network resources that should not be exposed publicly.
    if hostname == "localhost" or hostname.endswith(".local"):
        raise ValueError("Local network addresses are not allowed.")
    try:
        ## Use socket.getaddrinfo to resolve the hostname to its corresponding IP addresses. This is done to check if the URL resolves to a public IP address. If the hostname cannot be resolved, a socket.gaierror is raised, and a ValueError is raised with an appropriate message.
        addresses = socket.getaddrinfo(hostname, None)
    
    except socket.gaierror as exc:
        raise ValueError(f"Could not resolve hostname: {hostname}") from exc
    ## Iterate through the resolved addresses and check if each address is a global (public) IP address 
    # using ipaddress.ip_address(address[4][0]).is_global. 
    # If any address is not public, raise a ValueError indicating that the URL resolves to a non-public IP address.
    for address in addresses:
        
        if not ipaddress.ip_address(address[4][0]).is_global:
             # Debugging line to show non-public IP addresses
            raise ValueError("The URL resolves to a non-public IP address.")

    print(url.strip())  # Debugging line to show the final validated URL
    return url.strip()

## this is used to load the website content using the WebBaseLoader from langchain_community.document_loaders.

# If no documents are returned, it raises a ValueError.
def load_website(url: str):
    safe_url = validate_public_http_url(url)
    loader = WebBaseLoader(
        web_paths=[safe_url],
        requests_kwargs={"timeout": 20},
        raise_for_status=True,
    )
    documents = loader.load()
    ##print(f"documents: {documents}")  # Debugging line to show the loaded documents
    if not documents:
        raise ValueError("No documents were returned for this URL.")
    ## Add the source URL to the metadata of each document for reference. 
    # This is useful for tracking where the content came from when processing or displaying the documents later.
    for document in documents:
        document.metadata["source"] = safe_url
    return documents
