import re

with open('sellbird/brain.py', 'r') as f:
    content = f.read()

# 1. Add if provider == 'gemini': to think method
think_addition = """        if self.provider == "gemini":
            return await self._think_gemini(
                prompt, timeout=timeout, max_retries=max_retries, agent=agent, task=task
            )

        from sellbird import claude_runtime"""

content = content.replace("        from sellbird import claude_runtime", think_addition)

# 2. Add _think_gemini method at the end of Brain class
# We need to find the end of the Brain class. Wait, it's safer to just insert before `class BrainUnavailable` or just add at the end of Brain.
# I'll just regex replace "async def _record_usage(" and put it before it.
gemini_method = """    async def _think_gemini(
        self,
        prompt: str,
        timeout: float,
        max_retries: int,
        agent: str,
        task: str,
    ) -> str:
        import os
        import httpx
        import asyncio
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            logger.error("GEMINI_API_KEY environment variable not set")
            return ""
        
        model = self.model or "gemini-2.5-flash"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        
        headers = {"Content-Type": "application/json"}
        payload = {
            "contents": [{"parts": [{"text": prompt}]}]
        }
        
        last_error = ""
        for attempt in range(max_retries + 1):
            if attempt > 0:
                delay = RETRY_BASE_DELAY * (2 ** (attempt - 1))
                await asyncio.sleep(delay)
            
            try:
                async with httpx.AsyncClient() as client:
                    response = await client.post(url, headers=headers, json=payload, timeout=timeout)
                    response.raise_for_status()
                    data = response.json()
                    
                    if "candidates" in data and len(data["candidates"]) > 0:
                        await self.state.increment_usage("gemini")
                        return data["candidates"][0]["content"]["parts"][0]["text"]
            except Exception as e:
                last_error = str(e)
                logger.debug(f"Gemini error: {e}")
                
        logger.error(f"Gemini failed after {max_retries} retries: {last_error}")
        return ""

    async def _record_usage("""

content = content.replace("    async def _record_usage(", gemini_method)

with open('sellbird/brain.py', 'w') as f:
    f.write(content)
