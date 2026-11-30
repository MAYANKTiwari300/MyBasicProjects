package loops;

import java.util.Scanner;
public class Pattern7 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
     Scanner scan = new Scanner(System.in);
     
     System.out.print("enter the number: ");
     int n =scan.nextInt();
     scan.close();
     
     for(int i=0;i<n;i++) 
     {
    	 for(int j=0;j<n;j++) {
        	 if(i==0||j==0||i==n-1||j==n-1) {
        		 System.out.print("*");
        	 }
        	 else {
        		 System.out.print(" ");
        	 }
         }
    	 
    	 System.out.print("  ");
    	 for(int j=0;j<n;j++) 
    	 {
        	 if(i==0||j==0||i==n-1||j==n-1) {
        		 System.out.print("*");
        	 }
        	 else {
        		 System.out.print(" ");
        	 }
         } 
    	 System.out.print("  ");
    	 for(int j=0;j<n;j++) 
    	 {
        	 if(i==0||j==0||j==n-1||i==(n-1)/2) {
        		 System.out.print("*");
        	 }
        	 else {
        		 System.out.print(" ");
        	 }
         } 
    	 System.out.println();
     }
//     for(int a=1;a<=5;a++) {
//		   for(int b=1;b<=5;b++)
//		    {
//         System.out.print(b);
//           if(a==b) {
//          	 break;
//           }
//		    }
//		  System.out.println();
//	    }
	}

}
