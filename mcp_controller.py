from tools import web_search

def handle_tool_calling(query):
    # This acts as your mini-MCP controller 
    # for researching market trends if Gemini asks
    return web_search(query)