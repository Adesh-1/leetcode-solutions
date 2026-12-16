# 144. Binary Tree Preorder Traversal
# in python
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:

        def preOrder(root, ans):
            if root == None:
                return

            ans.append(root.val)
            preOrder(root.left, ans)
            preOrder(root.right, ans)

        ans = []
        preOrder(root, ans)
        return ans

# in java
class Solution {
    private static void preOrder(TreeNode root, List<Integer> ans) {
        if (root == null)
            return;

        ans.add(root.val);
        preOrder(root.left, ans);
        preOrder(root.right, ans);
    }

    public List<Integer> preorderTraversal(TreeNode root) {
        List<Integer> ans = new ArrayList<>();
        preOrder(root, ans);
        return ans;
    }
}
