public class Insertion {
	
   
    
    public static void traverse(int arr[]) {
    	
    	for(int i=0;i<arr.length;i++) {
    		
    		System.out.print(arr[i] +" ");
    	}
    	System.out.println();
    	
    }
    
    public static void insertionSort(int arr[]) {
    	
    	for(int i=1;i< arr.length; i++) {
    		
    		int current = arr[i];
    		int prev = i-1;
    		
    		while(prev >=0 && arr[prev] >current) {
    			// jo tumhara element current se bda hai usko ek 
               //  	   position age push kiya humne
    			arr[prev+1] = arr[prev];
    			prev--;
    		}
    		
    		//insertion kra maine
    		arr[prev+1]= current;
    	}
    }
    
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		
     //int arr[] = {5,4,1,3,2};
		int arr[] = {5,4,1,3,2,2,10};
     traverse(arr);
     
     //bubbleSort(arr);
     
     //selectionSort(arr);
     insertionSort(arr);
     
     traverse(arr);
     
	}

}

