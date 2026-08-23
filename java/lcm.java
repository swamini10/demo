//lcm of two number 


import java.util.Scanner;
public class lcm{
public static void main(String [] args )
{
	int max;
		Scanner sc = new Scanner(System.in);
		System.out.printf("enter the first number =");
		int no1 =sc.nextInt();
		System.out.printf("enter the second number =");
		int no2 =sc.nextInt();
				max=no1>no2?no1:no2;
		while(true)
		{
		if(max%no1==0&&max%no2==0)
		{
		System.out.printf("the lcm of "+no1+" and "+no2+" = "+max);
		break;
		}
		++max;
		}
}
}