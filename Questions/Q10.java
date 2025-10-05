package Questions;
import java.util.*;
import java.lang.*;
import java.io.*;

class Q10
{
	public static void main (String[] args) throws java.lang.Exception
	{
		Scanner sc=new Scanner(System.in);
		int z=sc.nextInt();
		while(z-->0){
            HashMap<Integer,Integer> has=new HashMap<>();
		   int a=sc.nextInt();
		   ArrayList<Integer> arr=new ArrayList<>();
		   for(int i=0;i<a;i++){
		       int c=sc.nextInt();
		       if(!arr.contains(c))
		        arr.add(c);
                else{
                    has.put(c,has.getOrDefault(c,0)+1);
                }
		   }
		   
		   Collections.sort(arr);

           int max=arr.get(arr.size()-1);
           boolean flag =true;
           for(int i=0;i<arr.size();i++){

             int diff=max-arr.get(i);

             if(arr.contains(diff)&&arr.indexOf(diff)!=i){

             }
             else if(arr.indexOf(diff)==i){
                if(has.getOrDefault(arr.get(i),0)!=0){

                }
                else{
                    flag=false;
                }
            }
            else{
                 flag=false;

             }

           }
           System.out.println(flag?"yes":"no");

		   
		   
		   
		}
	

	}
}
