import java.util.ArrayList;
public class ListContains {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
         ArrayList<Integer> list =new ArrayList<>();
         list.add(2);
         list.add(4);
         list.add(6);
         list.add(8);
         list.add(10);
         System.out.println(list);
         System.out.println(list.contains(1));
         System.out.println(list.contains(4));
         System.out.println(list.contains(10));
	}

}
