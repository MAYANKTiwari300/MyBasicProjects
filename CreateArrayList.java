import java.util.ArrayList;

public class CreateArrayList {
	
   public static void traverseArrayList(ArrayList<Integer> list) {
	   
	  for(int i=0;i<list.size();i++) {
		  System.out.print(list.get(i) +" ");
	  }
	  
	  System.out.println();
   }

	public static void main(String[] args) {
		// TODO Auto-generated method stub
          ArrayList<Integer> list = new ArrayList<>();
          
          list.add(1);
          list.add(2);
          list.add(3);
          list.add(4);
          list.add(5);
          
          System.out.println(list);
          
          System.out.println(list.get(3));
          
//          list.remove(3);
//          System.out.println(list);
//          
//          traverseArrayList(list);
          list.set(3,15);
          System.out.println(list);
	}

}
