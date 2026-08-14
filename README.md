# Maya_Remove_Unused_Nodes
Maya Python tool for identifying and removing unused or orphaned nodes for scene cleanup.

# Remove Unused Nodes

## Overview

A Maya Python utility that identifies and removes nodes with no incoming or outgoing connections.

## Workflow

1. Get all non-DAG nodes from the Maya scene.
2. Skip selected default Maya nodes.
3. Check each node for incoming and outgoing connections.
4. Identify nodes with no connections.
5. Delete the identified unused nodes.
6. Print the cleanup result in the Script Editor.

## Features

* Automatic unused node detection
* Connection-based checking
* Skips selected default Maya nodes
* Automatic node removal
* Cleanup result in Script Editor

## Technologies

* Python
* Autodesk Maya
* `maya.cmds`

## Usage

Run the script in Maya's Python Script Editor:

```python
import remove_unused_nodes
```

## Note

The tool considers nodes with no connections as unused. Production pipelines may require additional checks before deletion.
