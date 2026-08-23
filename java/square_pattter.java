//square_pattter

import java.util.Scanner;
public class square_pattter{
public static void main(String [] args )
{
	/*
	//	* * * * *
	//	*		*
	//	*		*
	//	*		*
	//	* * * * *
	
	
 int i,j;
        Scanner sc = new Scanner(System.in);
		System.out.printf("enter the value of row =");
		int n =sc.nextInt();
		
		for(i=1;i<=n;i++)
		{
			for(j=1;j<=n;j++)
			{
				if(j==1||j==n||i==1||i==n)
				System.out.printf("* ");
				else
				System.out.printf("  ");
			}
		System.out.println(" ");	
		}
	*/	
		
	//	* * * * *
	//	* # # # *
	//	* # # # *
	//	* # # # *
	//	* * * * *
	
	
 int i,j;
        Scanner sc = new Scanner(System.in);
		System.out.printf("enter the value of row =");
		int n =sc.nextInt();
		
		for(i=1;i<=n;i++)
		{
			for(j=1;j<=n;j++)
			{
				if(j==1||j==n||i==1||i==n)
				System.out.printf("* ");
				else
				System.out.printf("# ");
			}
		System.out.println(" ");	
		}
	}
}