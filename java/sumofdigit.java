import java.util.Scanner;
public class sumofdigit 
{
public static void main(String []args) {
	int n,mod,sum=0;
	//System.out.println("enter the number");
	//Scanner sc = new Scanner(System.in);  
	//n=sc.nextInt();
	n=45;
	while(n>0);
	{
		mod=n%10;
		sum+=mod;
		n=n/10;
	}
	System.out.println("sum of digits is "+sum);
}
}
//not get output