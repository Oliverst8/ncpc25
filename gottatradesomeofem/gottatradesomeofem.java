import java.util.HashSet;
import java.util.Scanner;

public class gottatradesomeofem {
	public static void main(String[] args) {
		Scanner scanner = new Scanner(System.in);
		var n = scanner.nextInt() + 1;
		var m = scanner.nextInt();
		var k = scanner.nextInt();

		WeightedQuickUnionUF uf = new WeightedQuickUnionUF(n);
		for (int i = 0; i < m; i++) {
			var a = scanner.nextInt();
			var b = scanner.nextInt();
			uf.union(a, b);
		}
		int[] color = new int[n];
		HashSet<Integer> visited = new HashSet<>();
		for (int i = 1; i < n; i++) {
			var j = uf.find(i);
			if (visited.contains(j))
				continue;

			visited.add(j);
			int count = 1;
			var list = uf.friends.get(j);
			color[j] = count > k ? 1 : count++;
			for (int f : list) {
				visited.add(f);
				color[f] = count > k ? 1 : count++;
			}
			if (count <= k) {
				System.out.println("impossible");
				scanner.close();
				return;
			}
		}
		for (int i = 1; i < n; i++) {
			System.out.print(color[i] + " ");

		}
		scanner.close();

	}
}
