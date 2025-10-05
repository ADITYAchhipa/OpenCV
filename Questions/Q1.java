package Questions;
import java.util.*;
public class Q1{
    public static void main(String[] args) {
        
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        sc.nextLine();
      
        while(a-->0){
            boolean flag=true;
            String str=sc.nextLine();
            if(str.length()<2){
                flag=false;
            }
            else if(str.charAt(str.length()-1)=='9'){
                flag=false;
            }
            else if(!(str.charAt(0)=='1')){
                flag=false;
            }
            else{
                for(int i=1;i<str.length()-1;i++){
                    if(str.charAt(i)=='0'){
                        flag=false;
                    }
                }
                
            }

            if(flag){
                System.out.println("YES");
            }
            else{
                System.out.println("NO");
            }
        }
        
    }
}