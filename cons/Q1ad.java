import java.lang.reflect.Array;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Scanner;

public class Q1ad {
    public static void main(String[] args) {
         ArrayList<Integer> nonPrimeList = new ArrayList<>(Arrays.asList(
            4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24, 25, 26, 27, 28, 30, 
            32, 33, 34, 35, 36, 38, 39, 40, 42, 44, 45, 46, 48, 49, 50, 51, 52, 54, 55, 
            56, 57, 58, 60, 62, 63, 64, 65, 66, 68, 69, 70, 72, 74, 75, 76, 77, 78, 80, 
            81, 82, 84, 85, 86, 87, 88, 90, 91, 92, 93, 94, 95, 96, 98, 99, 100, 102, 
            103, 104, 105, 106, 108, 110, 111, 112, 114, 115, 116, 117, 118, 119, 120, 
            122, 123, 124, 125, 126, 128, 130, 132, 133, 134, 135, 136, 138, 139, 140, 
            142, 143, 144, 145, 146, 148, 150, 152, 153, 154, 155, 156, 158, 159, 160, 
            162, 164, 165, 166, 168, 169, 170, 172, 174, 175, 176, 177, 178, 180, 182, 
            183, 184, 186, 187, 188, 189, 190, 192, 193, 194, 195, 196, 198, 199, 200
        ));


        Scanner sc=new Scanner(System.in);
        int z=sc.nextInt();
        while(z-->0){
            int a=sc.nextInt();
            ArrayList<Integer> arr= new ArrayList<>();
            for(int i=0;i<a;i++)
            arr.
            boolean flag=false;
            for(int i=0;i<a;i++){
                int x=arr.get(i);
                for(int j=0;j<nonPrimeList.size();j++){
                    if(arr.contains(nonPrimeList.get(j)-x)){
                        if(arr.indexOf(nonPrimeList.get(j)-x)!=i){
                            System.out.println(i+" "+arr.indexOf(nonPrimeList.get(j)-x));
                            flag=true;
                            break;
                        }
                    }
                }
                
                if(flag){
                    break;
                }
            }
            if(!flag){
                System.out.println(-1);
            }
        }
    }
}
