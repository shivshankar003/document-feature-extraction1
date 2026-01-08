def llama_style_parse(text):
    summary = text[:500] + "..." if len(text) > 500 else text

    parsed_output = {
        "summary": summary,
        "length": len(text),
        "sections_detected": text.count("\n\n")
    }

    return parsed_output
