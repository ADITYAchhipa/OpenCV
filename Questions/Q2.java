package Questions;
import java.util.*;
public class Q2{
    public static void main(String[] args) {
        
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        sc.nextLine();
        // boolean flag=true;
        while(a-->0){
            int n =sc.nextInt();
            StringBuilder str=new StringBuilder();
            int r=sc.nextInt();
            int m=r;
            // int p=0;
            for(int i=1;i<n;i++){
              
                m=sc.nextInt();
            }

            if(r==m){
                System.out.println("NO");
            }
            else{
                str.append('R');
                str.append('B');
                for(int i=0;i<n-2;i++){
                    str.append('R');
                }
                System.out.println("YES");
                System.out.println(str);
            }

           
        }
        
    }
}

// RB