def text_blocks(response):
    return [
        block["text"]
        for block in response.get("content", [])
        if block.get("type") == "text"
    ]


def text_of(response):
    return "\n".join(text_blocks(response)).strip()


def tool_uses(response):
    return [block for block in response.get("content", []) if block.get("type") == "tool_use"]


def wants_tool(response):
    return response.get("stop_reason") == "tool_use"


def assistant_message(response):
    return {"role": "assistant", "content": response.get("content", [])}
