# 106. Construct Binary Tree from Inorder and Postorder Traversal
# in pyhton
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        if not inorder or not postorder:
            return None

        root = TreeNode(postorder[-1])

        mid = inorder.index(postorder[-1])

        root.left = self.buildTree(inorder[:mid], postorder[:mid])
        root.right = self.buildTree(inorder[mid + 1 :], postorder[mid:-1])

        return root

# in java
class Solution {
    public TreeNode buildTree(int[] inorder, int[] postorder) {

        if (inorder.length == 0 || postorder.length == 0)
            return null;

        TreeNode root = new TreeNode(postorder[postorder.length - 1]);

        int mid = 0;

        for (int i = 0; i < inorder.length; i++) {
            if (inorder[i] == postorder[postorder.length - 1]) {
                mid = i;
                break;
            }
        }

        root.left = buildTree(
            Arrays.copyOfRange(inorder, 0, mid),
            Arrays.copyOfRange(postorder, 0, mid)
        );

        root.right = buildTree(
            Arrays.copyOfRange(inorder, mid + 1, inorder.length),
            Arrays.copyOfRange(postorder, mid, postorder.length - 1)
        );

        return root;
    }
}
