"""Core synthesis engine using Claude API."""

import os
from pathlib import Path
from typing import List, Dict, Optional
from anthropic import Anthropic


class SynthesisEngine:
    """Synthesize multiple sources into coherent content."""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize with Claude API."""
        self.client = Anthropic(api_key=api_key or os.getenv("ANTHROPIC_API_KEY"))
        self.model = "claude-sonnet-4-5"
    
    def synthesize(
        self,
        sources: List[str],
        content_type: str,
        style: str = "professional",
        length: Optional[int] = None,
        audience: str = "general",
        tone: str = "balanced",
        custom_instructions: Optional[str] = None
    ) -> Dict[str, str]:
        """
        Synthesize content from multiple sources.
        
        Args:
            sources: List of source texts
            content_type: blog, protocol, marketing, social, summary
            style: conversational, professional, academic, casual
            length: Target word count (optional)
            audience: general, experts, clinicians, consumers
            tone: balanced, premium, accessible, authoritative
            custom_instructions: Additional synthesis guidelines
            
        Returns:
            Dict with 'content', 'metadata', 'quality_score'
        """
        
        # Build synthesis prompt
        prompt = self._build_prompt(
            sources=sources,
            content_type=content_type,
            style=style,
            length=length,
            audience=audience,
            tone=tone,
            custom_instructions=custom_instructions
        )
        
        # Synthesize with Claude
        response = self.client.messages.create(
            model=self.model,
            max_tokens=8192,
            temperature=0.7,
            messages=[{
                "role": "user",
                "content": prompt
            }]
        )
        
        content = response.content[0].text
        
        # Extract metadata if present
        metadata = self._extract_metadata(content)
        
        # Quality check
        quality_score = self._assess_quality(content, content_type)
        
        return {
            "content": content,
            "metadata": metadata,
            "quality_score": quality_score,
            "model": self.model,
            "tokens": response.usage.input_tokens + response.usage.output_tokens
        }
    
    def _build_prompt(
        self,
        sources: List[str],
        content_type: str,
        style: str,
        length: Optional[int],
        audience: str,
        tone: str,
        custom_instructions: Optional[str]
    ) -> str:
        """Build synthesis prompt for Claude."""
        
        # Content type instructions
        type_instructions = {
            "blog": "Create an engaging blog post that educates and entertains. Include hook, body with clear sections, and strong conclusion.",
            "protocol": "Create a detailed, actionable protocol with clear steps, dosing/timing/methods, and safety considerations.",
            "marketing": "Create compelling marketing copy that highlights benefits, addresses objections, and drives action. Include headline options.",
            "social": "Create concise, engaging social media content. Include hook, value, and CTA. Format for platform (Twitter/LinkedIn/Instagram).",
            "summary": "Create a comprehensive summary capturing key themes, insights, and takeaways. Organize by topic."
        }
        
        # Style guidelines
        style_guides = {
            "conversational": "Write like talking to a smart friend. Natural, warm, accessible but not dumbed down.",
            "professional": "Clear, authoritative, evidence-based. Appropriate for business/clinical contexts.",
            "academic": "Scholarly tone with citations and technical precision. Appropriate for research audiences.",
            "casual": "Relaxed, friendly, approachable. Like explaining to someone over coffee."
        }
        
        # Combine sources
        source_text = "\n\n---\n\n".join([f"SOURCE {i+1}:\n{s}" for i, s in enumerate(sources)])
        
        prompt = f"""Synthesize the following sources into a {content_type}.

{type_instructions.get(content_type, 'Create coherent, valuable content.')}

**Style:** {style_guides.get(style, style)}
**Audience:** {audience}
**Tone:** {tone}
"""
        
        if length:
            prompt += f"**Target length:** ~{length} words\n"
        
        if custom_instructions:
            prompt += f"\n**Additional guidelines:**\n{custom_instructions}\n"
        
        prompt += f"""
**Sources to synthesize:**

{source_text}

**Instructions:**
1. Extract key themes, insights, facts, and quotes from all sources
2. Identify what's most valuable for the audience
3. Organize into a clear, logical structure
4. Synthesize into original content (don't just summarize sources)
5. Maintain factual accuracy while being engaging
6. Apply the specified style and tone consistently
7. Include relevant examples and concrete details

Produce the final {content_type} below:
"""
        
        return prompt
    
    def _extract_metadata(self, content: str) -> Dict[str, any]:
        """Extract metadata from synthesized content."""
        # Simple word count + structure analysis
        words = len(content.split())
        lines = len(content.split('\n'))
        
        return {
            "word_count": words,
            "line_count": lines,
            "has_sections": '##' in content or '**' in content
        }
    
    def _assess_quality(self, content: str, content_type: str) -> float:
        """Simple quality assessment (0.0-1.0)."""
        score = 0.0
        
        # Length check
        words = len(content.split())
        if content_type == "blog" and 800 <= words <= 2000:
            score += 0.3
        elif content_type == "protocol" and words >= 500:
            score += 0.3
        elif content_type == "marketing" and 200 <= words <= 800:
            score += 0.3
        elif content_type == "social" and 50 <= words <= 300:
            score += 0.3
        else:
            score += 0.15  # Partial credit
        
        # Structure check
        if '##' in content or '**' in content:  # Has sections/emphasis
            score += 0.2
        
        # Substance check (basic - no "I can't" or "I apologize")
        if "I can't" not in content and "I apologize" not in content:
            score += 0.3
        
        # Coherence check (very basic - has paragraphs)
        paragraphs = content.split('\n\n')
        if len(paragraphs) >= 3:
            score += 0.2
        
        return min(score, 1.0)


class SourceLoader:
    """Load content from various sources."""
    
    @staticmethod
    def load(source: str) -> str:
        """
        Load content from file path, URL, or direct text.
        
        Args:
            source: File path, URL, or text content
            
        Returns:
            Source text content
        """
        # Check if it's a file
        path = Path(source)
        if path.exists():
            if path.suffix == '.md':
                return path.read_text()
            elif path.suffix == '.txt':
                return path.read_text()
            elif path.suffix == '.pdf':
                return SourceLoader._load_pdf(path)
            else:
                return path.read_text()  # Try anyway
        
        # Check if it's a URL
        if source.startswith('http://') or source.startswith('https://'):
            return SourceLoader._load_url(source)
        
        # Otherwise treat as direct text
        return source
    
    @staticmethod
    def _load_pdf(path: Path) -> str:
        """Extract text from PDF."""
        try:
            from pypdf import PdfReader
            reader = PdfReader(str(path))
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            return f"Error loading PDF: {e}"
    
    @staticmethod
    def _load_url(url: str) -> str:
        """Fetch and extract text from URL."""
        try:
            import requests
            from bs4 import BeautifulSoup
            
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text
            text = soup.get_text()
            
            # Clean up whitespace
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            return text
        except Exception as e:
            return f"Error loading URL: {e}"
