
    package loops;
import java.util.Scanner;
public class Pattern6 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner scan =new Scanner(System.in);
		   int n;
	       System.out.print("enter the number: ");
	       n=scan.nextInt();
	       char ch='A';
	       for(int i=1;i<=n;i++) { 
	    	 
	         for(int j=1;j<=i;j++) {
	        	
	   		    System.out.print(ch);	
	   	     }
	         ch++;
	        System.out.println(); 
	        
		   }
	}

}