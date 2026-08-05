from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.pii.anonymizer import FastPIIAnonymizer
from loguru import logger

app = FastAPI(title="LLM Guardrails Inline Proxy Gateway")
anonymizer = FastPIIAnonymizer()

class PromptRequest(BaseModel):
    prompt: str

class PromptResponse(BaseModel):
    status: str
    sanitized_prompt: str
    latency_ms: float

@app.post("/v1/chat/completions", response_model=PromptResponse)
def proxy_completion(request: PromptRequest):
    sanitized, latency, is_blocked = anonymizer.sanitize_prompt(request.prompt)

    if is_blocked:
        logger.warning(f"Blocked malicious jailbreak attempt in {latency:.2f}ms")
        raise HTTPException(
            status_code=403, 
            detail={"rejection_code": "SECURITY_GUARDRAIL_VIOLATION", "latency_ms": latency}
        )

    if latency > 15.0:
        logger.warning(f"Proxy latency SLA exceeded: {latency:.2f}ms > 15.0ms target")

    return PromptResponse(
        status="ALLOWED",
        sanitized_prompt=sanitized,
        latency_ms=latency
    )
