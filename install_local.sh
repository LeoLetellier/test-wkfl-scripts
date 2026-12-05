PREFIX=$1/0.1
UV_TOOL_DIR=$PREFIX/venvs \
UV_TOOL_BIN_DIR=$PREFIX/bin \
UV_PYTHON_INSTALL_DIR=$PREFIX/python \
UV_PYTHON_BIN_DIR=$PREFIX/python-bin \
uv tool install --force .

echo DONE.