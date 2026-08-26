FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim

ENV UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1 \
    UV_PROJECT_ENVIRONMENT=/workspaces/.venv

RUN apt-get update && apt-get install -y \
    git \
    sudo \
    curl \
    vim \
    build-essential \
    zsh \
    && rm -rf /var/lib/apt/lists/*

RUN sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended

# You do sudo chsh -s $(which zsh) ${USERNAME} to change the default shell later.

WORKDIR /workspaces
