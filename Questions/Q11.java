package Questions;
import java.util.*;

class Q11 {
    public static String removeKdigits(String num, int k) {
        if(num.length()==k){
            return "0";
        }
    int arr[]=new int[k];
    for(int i=0;i<num.length()-1&&k>0;i++){
        if(num.charAt(i)-'0'>num.charAt(i+1)-'0'){

          k--;
        arr[k]=i;
        int start=i-1;
        while(start>=0&&k>0&&num.charAt(start)-'0'>num.charAt(i+1)-'0'){
           if(!Arrays.asList(arr).contains(start)){
                k--;
                arr[k]=start;
                
           }
           
            start--;
          
        }
        }
      
        

    }
        int end=num.length()-1;
        while (k!=0){

        if(!Arrays.asList(arr).contains(end)){
                k--;
                arr[k]=end;
            }
            end--;
        
        }
        System.out.println(Arrays.toString(arr));
        
        StringBuilder str=new StringBuilder();
        Arrays.sort(arr);
        int  start=0;
        
        for(int i=0;i<num.length();i++){
            
             if(start>=arr.length||i!=arr[start]){
               if(!(str.length()==0&&num.charAt(i)=='0')){
                   str.append(num.charAt(i));
               }  
               
           }
            else{

            start++;
            }
            
            
        
        }
        
        if(str.length()==0){

        return "0";
        }
        return str.toString();
        
        
        
    }
    public static void main(String[] args) {
        System.out.println(removeKdigits("1234567890",9));
    }
}