package Questions;
import java.util.*;
public class Q3{
    public static void main(String[] args) {
        
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        sc.nextLine();
        // boolean flag=true;
        while(a-->0){
            int n =sc.nextInt();
            long c=0;
            for(int i=0;i<n;i++){
                int d=sc.nextInt();
                c=Math.abs(c+d);
            }
            System.out.println(c);
           
        }
        
    }
}