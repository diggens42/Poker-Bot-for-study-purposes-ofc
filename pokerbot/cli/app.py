from __future__ import annotations

import typer

app = typer.Typer(add_completion=False, no_args_is_help=True)
train_app = typer.Typer(add_completion=False, no_args_is_help=True)
app.add_typer(train_app, name="train")


@app.command()
def play(config: str = typer.Option("configs/default.yaml", help="Config path")) -> None:
    """Run a sandbox match simulation (stub)."""
    typer.echo(f"play called with config={config}")


@app.command()
def eval(
    suite: str = typer.Option("baseline", help="Evaluation suite name"),
    hands: int = typer.Option(1000, help="Number of hands"),
    seed: int = typer.Option(12345, help="Deterministic seed"),
) -> None:
    """Run evaluation (stub)."""
    typer.echo(f"eval called with suite={suite}, hands={hands}, seed={seed}")


@train_app.command("pretrain")
def train_pretrain(
    data: str = typer.Option("", help="PHH data path or download spec"),
    steps: int = typer.Option(1000, help="Training steps"),
) -> None:
    """Run imitation pretraining (stub)."""
    typer.echo(f"train pretrain called with data={data}, steps={steps}")


@train_app.command("selfplay")
def train_selfplay(
    config: str = typer.Option("configs/default.yaml", help="Config path"),
) -> None:
    """Run league self-play (stub)."""
    typer.echo(f"train selfplay called with config={config}")


@app.command()
def replay(hand_id: str = typer.Option("", help="Hand id")) -> None:
    """Replay a hand transcript (stub)."""
    typer.echo(f"replay called with hand_id={hand_id}")
