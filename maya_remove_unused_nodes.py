import maya.cmds as cmds


def find_unused_nodes():
    """
    Find nodes that are not connected to anything.
    """

    all_nodes = cmds.ls(dag=False) or []
    unused_nodes = []

    for node in all_nodes:
        # Skip important/default Maya nodes
        if cmds.nodeType(node) in ["defaultShaderList", "renderLayer", "renderLayerManager", "displayLayerManager", "displayLayer"]:
            continue

        # Check whether the node has any connections
        connections = cmds.listConnections(node, source=True, destination=True)
        if not connections:
            unused_nodes.append(node)

    return unused_nodes


def remove_unused_nodes():
    """
    Remove unused nodes from the scene.
    """

    unused_nodes = find_unused_nodes()
    if not unused_nodes:
        print("No unused nodes found.")
        return

    print("Unused nodes found:")

    for node in unused_nodes:
        print(" - {}".format(node))

    # Delete unused nodes
    for node in unused_nodes:
        if cmds.objExists(node):
            try:
                cmds.delete(node)
            except RuntimeError:
                print("Could not delete: {}".format(node))

    print("Removed {} unused nodes.".format(len(unused_nodes)))


remove_unused_nodes()