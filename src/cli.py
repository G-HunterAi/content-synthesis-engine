"""CLI interface for Content Synthesis Engine."""

import click
from pathlib import Path
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.markdown import Markdown
from .engine import SynthesisEngine, SourceLoader

console = Console()


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Content Synthesis Engine - Transform sources into coherent content."""
    pass


@cli.command()
@click.option('--inputs', '-i', multiple=True, required=True, help='Input sources (files, URLs, or text)')
@click.option('--output', '-o', required=True, help='Output file path')
@click.option('--style', '-s', default='conversational', help='Writing style (conversational, professional, academic, casual)')
@click.option('--length', '-l', type=int, help='Target word count')
@click.option('--audience', '-a', default='general', help='Target audience')
@click.option('--tone', '-t', default='balanced', help='Tone (balanced, premium, accessible, authoritative)')
@click.option('--instructions', help='Additional synthesis guidelines')
@click.option('--preview', is_flag=True, help='Preview in terminal instead of saving')
def blog(inputs, output, style, length, audience, tone, instructions, preview):
    """Create a blog post from multiple sources."""
    _synthesize(
        inputs=inputs,
        output=output,
        content_type='blog',
        style=style,
        length=length or 1200,
        audience=audience,
        tone=tone,
        instructions=instructions,
        preview=preview
    )


@cli.command()
@click.option('--inputs', '-i', multiple=True, required=True, help='Input sources')
@click.option('--output', '-o', required=True, help='Output file path')
@click.option('--style', '-s', default='professional', help='Writing style')
@click.option('--audience', '-a', default='clinicians', help='Target audience')
@click.option('--instructions', help='Additional guidelines')
@click.option('--preview', is_flag=True, help='Preview in terminal')
def protocol(inputs, output, style, audience, instructions, preview):
    """Create a protocol from research and clinical notes."""
    _synthesize(
        inputs=inputs,
        output=output,
        content_type='protocol',
        style=style,
        length=None,
        audience=audience,
        tone='authoritative',
        instructions=instructions,
        preview=preview
    )


@cli.command()
@click.option('--inputs', '-i', multiple=True, required=True, help='Input sources')
@click.option('--output', '-o', required=True, help='Output file path')
@click.option('--tone', '-t', default='premium', help='Tone')
@click.option('--length', '-l', type=int, default=500, help='Target word count')
@click.option('--instructions', help='Additional guidelines')
@click.option('--preview', is_flag=True, help='Preview in terminal')
def marketing(inputs, output, tone, length, instructions, preview):
    """Create marketing copy from product specs and insights."""
    _synthesize(
        inputs=inputs,
        output=output,
        content_type='marketing',
        style='professional',
        length=length,
        audience='consumers',
        tone=tone,
        instructions=instructions,
        preview=preview
    )


@cli.command()
@click.option('--inputs', '-i', multiple=True, required=True, help='Input sources')
@click.option('--output', '-o', required=True, help='Output file path')
@click.option('--platform', '-p', default='twitter', help='Platform (twitter, linkedin, instagram)')
@click.option('--style', '-s', default='conversational', help='Writing style')
@click.option('--instructions', help='Additional guidelines')
@click.option('--preview', is_flag=True, help='Preview in terminal')
def social(inputs, output, platform, style, instructions, preview):
    """Create social media content from long-form sources."""
    platform_instructions = {
        'twitter': 'Create concise tweet thread (2-5 tweets). Each tweet <280 chars. Hook in first tweet.',
        'linkedin': 'Create LinkedIn post (1300-1500 chars). Professional tone, value-driven, clear CTA.',
        'instagram': 'Create Instagram caption (150-200 words). Engaging hook, storytelling, relevant hashtags.'
    }
    
    custom = platform_instructions.get(platform, '')
    if instructions:
        custom = f"{custom}\n{instructions}"
    
    _synthesize(
        inputs=inputs,
        output=output,
        content_type='social',
        style=style,
        length=200,
        audience='social media users',
        tone='conversational',
        instructions=custom,
        preview=preview
    )


@cli.command()
@click.option('--inputs', '-i', multiple=True, required=True, help='Input sources')
@click.option('--output', '-o', required=True, help='Output file path')
@click.option('--style', '-s', default='professional', help='Writing style')
@click.option('--length', '-l', type=int, help='Target word count')
@click.option('--instructions', help='Additional guidelines')
@click.option('--preview', is_flag=True, help='Preview in terminal')
def summary(inputs, output, style, length, instructions, preview):
    """Create a comprehensive summary from multiple sources."""
    _synthesize(
        inputs=inputs,
        output=output,
        content_type='summary',
        style=style,
        length=length,
        audience='general',
        tone='balanced',
        instructions=instructions,
        preview=preview
    )


def _synthesize(inputs, output, content_type, style, length, audience, tone, instructions, preview):
    """Core synthesis logic used by all commands."""
    
    # Load sources
    console.print(f"\n[bold cyan]Loading {len(inputs)} source(s)...[/bold cyan]")
    sources = []
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("Loading sources...", total=len(inputs))
        
        for inp in inputs:
            try:
                source_text = SourceLoader.load(inp)
                sources.append(source_text)
                progress.update(task, advance=1)
            except Exception as e:
                console.print(f"[red]Error loading {inp}: {e}[/red]")
                return
    
    # Synthesize
    console.print(f"\n[bold green]Synthesizing {content_type}...[/bold green]")
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task(f"Generating {content_type}...", total=None)
        
        try:
            engine = SynthesisEngine()
            result = engine.synthesize(
                sources=sources,
                content_type=content_type,
                style=style,
                length=length,
                audience=audience,
                tone=tone,
                custom_instructions=instructions
            )
            progress.update(task, completed=1, total=1)
        except Exception as e:
            console.print(f"\n[red]Synthesis error: {e}[/red]")
            return
    
    # Display metadata
    metadata = result['metadata']
    quality = result['quality_score']
    
    console.print(f"\n[bold]Results:[/bold]")
    console.print(f"  Words: {metadata['word_count']}")
    console.print(f"  Quality: {quality:.1%}")
    console.print(f"  Tokens: {result['tokens']:,}")
    
    # Preview or save
    if preview:
        console.print("\n" + "="*80 + "\n")
        md = Markdown(result['content'])
        console.print(md)
        console.print("\n" + "="*80)
    else:
        output_path = Path(output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(result['content'])
        console.print(f"\n[bold green]✓[/bold green] Saved to: {output}")


if __name__ == '__main__':
    cli()
