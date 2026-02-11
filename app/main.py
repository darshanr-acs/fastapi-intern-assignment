from fastapi import FastAPI, Request
import socket
import random
import httpx

# Create FastAPI application instance
app = FastAPI(
    title="Intern Assignment API",
    description="FastAPI assignment with 3 endpoints",
    version="1.0.0"
)

# Endpoint 1: Hello World
@app.get("/v1/helloworld")
async def hello_world():
    """
    Returns a simple hello world message
    """
    return {"message": "Hello World"}

# Endpoint 2: Who Am I - Returns server info
@app.get("/v1/whoami")
async def who_am_i(request: Request):
    """
    Returns the IP address and hostname of the server
    """
    # Get hostname (name of the computer/container)
    hostname = socket.gethostname()
    
    # Get IP address of the server
    try:
        ip_address = socket.gethostbyname(hostname)
    except:
        ip_address = "Unable to determine"
    
    # You can also get client IP from request
    client_ip = request.client.host
    
    return {
        "server_hostname": hostname,
        "server_ip": ip_address,
        "client_ip": client_ip
    }

# Endpoint 3: Random GIF (Optional)
@app.get("/v1/gif")
async def random_gif():
    """
    Returns a random GIF URL from Giphy API
    Note: In production, use environment variables for API keys
    """
    # List of sample GIF URLs (fallback method)
    # In production, you'd use Giphy API
    sample_gifs = [
        "https://media.giphy.com/media/3o7abKhOpu0NwenH3O/giphy.gif",
        "https://media.giphy.com/media/l0HlRnAWXxn0MhKLK/giphy.gif",
        "https://media.giphy.com/media/3oriO0OEd9QIDdllqo/giphy.gif",
        "https://media.giphy.com/media/26ufdipQqU2lhNA4g/giphy.gif",
    ]
    
    random_gif_url = random.choice(sample_gifs)
    
    return {
        "gif_url": random_gif_url,
        "message": "Here's a random GIF for you!"
    }

# Root endpoint - API documentation redirect
@app.get("/")
async def root():
    """
    Root endpoint - provides basic info
    """
    return {
        "message": "Welcome to Intern Assignment API",
        "docs": "/docs",
        "endpoints": ["/v1/helloworld", "/v1/whoami", "/v1/gif"]
    }

# Health check endpoint (useful for monitoring)
@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy"}