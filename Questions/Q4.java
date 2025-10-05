package Questions;
/* package codechef; // don't place package name! */

import java.util.*;


/* Name of the class has to be "Main" only if the class is public. */
class Q4
{
	public static void main (String[] args) throws java.lang.Exception
	{
		Scanner sc = new Scanner(System.in);
        int z=sc.nextInt();
        while(z-->0){
         int a=sc.nextInt();
        //  HashMap<Integer, Integer> map = new HashMap<>();
        ArrayList<Integer> arrl=new ArrayList<>();
         
         int arr[]=new int[a];
         for(int i=0;i<a;i++){
            arr[i]=sc.nextInt();

         }
         for(int i=0;i<a;i++){
            for(int j=i+1;j<a;j++){
                if(i==j){
                    continue;
                }
                if(!(arrl.contains(Math.abs(arr[i]-arr[j])))){
                       arrl.add(Math.abs(arr[i]-arr[j]));
                }
                
            }
         }

         System.out.println(arrl.size());


         
        }
        sc.close();
	}
}
