/* package codechef; // don't place package name! */

import java.util.*;


/* Name of the class has to be "Main" only if the class is public. */
class Q1
{
	public static void main (String[] args) throws java.lang.Exception
	{
		Scanner sc = new Scanner(System.in);
        int z=sc.nextInt();
       ArrayList<Integer> primeNumbers = new ArrayList<>(Arrays.asList(
            2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
            31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
            73, 79, 83, 89, 97, 101, 103, 107, 109, 113,
            127, 131, 137, 139, 149, 151, 157, 163, 167, 173,
            179, 181, 191, 193, 197, 199
        ));
        while(z-->0){
         int a=sc.nextInt();
        //  int arr[]=new int[a];
        ArrayList<Integer> arr=new ArrayList<>();
         for(int i=0;i<a;i++){
             arr.add(sc.nextInt());
         }
         boolean flag=false;
            for(int i=0;i<arr.size();i++){
                for(int j=i+1;j<arr.size();j++){
                    if(!primeNumbers.contains(arr.get(i)+arr.get(j))){
                        flag=true;
                        System.out.println((i+1)+" "+(j+1));
                        break;
                    }
                }
                if(flag){
                    break;
                }
            }
         System.out.println(arr);
         if(!flag){
             System.out.println(-1);
         }
         

         
        }
        sc.close();
	}
}
