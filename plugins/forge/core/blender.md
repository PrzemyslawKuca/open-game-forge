# Blender

Needed only to make models or read 3D files. Never block other work on it.

## Check

Call the Blender MCP tool `get_blendfile_summary_path_info`: it is small and changes nothing.
It succeeds only when Blender is running with its MCP add-on connected.

## Reading a supplied 3D file

Do not change the user's open scene: never open or import a file into it. Use the
tools that read a file from disk without touching the session (their names end in
`_for_cli`). If that is not possible, ask for screenshots of the model.

## Set up

Point the user to the official page, <https://www.blender.org/lab/mcp-server/>, and
follow its current instructions with them. Forge has not verified those steps, so
do not fill gaps from memory. Run the check again afterwards.
