FROM python:latest

# Install the project into `/app`
RUN wget https://github.com/astral-sh/uv/releases/download/0.5.14/uv-installer.sh
RUN chmod u+x ./uv-installer.sh
RUN ./uv-installer.sh

ENV PATH="$PATH:/root/.local/bin"

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1

# Copy from the cache instead of linking since it's a mounted volume
ENV UV_LINK_MODE=copy

WORKDIR /app
ADD intersect-sdl /app/intersect-sdl
ADD repository-service /app/repository-service

WORKDIR /app/repository-service
RUN uv venv
# Install the project's dependencies using the lockfile and settings
#RUN --mount=type=cache,target=/root/.cache/uv \
#    --mount=type=bind,source=repository-service/uv.lock,target=uv.lock \
#    --mount=type=bind,source=repository-service/pyproject.toml,target=pyproject.toml \
#    uv sync --frozen --no-install-project --no-dev

# Then, add the rest of the project source code and install it
# Installing separately from its dependencies allows optimal layer caching
#RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev

#RUN ls -la /app/repository-service/.venv/lib/python3.13/site-packages

# Place executables in the environment at the front of the path
#ENV PATH="/app/repository-service/.venv/bin:$PATH"

ENTRYPOINT []
CMD ["uv","run","fastapi", "dev", "--host", "0.0.0.0", "src/main.py"]