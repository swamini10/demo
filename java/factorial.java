 import java.util.Scanner.*;
 public class factorial{
 public static void main(String[] args)
 {
int no,i,fact=1;
no=6;
for(i=1;i<=no;i++){
fact=fact*i;
}
System.out.print("factorial of "+ no);
System.out.println(" is = "+fact);
 }
 }