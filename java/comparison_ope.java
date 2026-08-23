//comparison operators 
//a==b
//a!=b
//a<b
//a>b
//a<=b
//a>=b
import java.util.Scanner;
public class comparison_ope{
	public static void main (String []args)
	{
	
  boolean isSunUp =true;
 
	if(isSunUp=true)
		System.out.println("day");
	else 
	System.out.println("night");



 Scanner sc = new Scanner(System.in);
 System.out.println("enter the age =");
 int age =sc.nextInt();
  if (age>18)
	System.out.println("can vote");
	else 
	System.out.println("can't vote");
}
}