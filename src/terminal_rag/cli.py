import typer

app=typer.Typer()

#@app.command() → Registers the function below it as a terminal command.
@app.command()
def init(message: str):
    print(f"Intitializing.... {message}")


@app.command()
def index():
    print("index called...........")