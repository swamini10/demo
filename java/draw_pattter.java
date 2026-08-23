//draw_pattter

import java.util.Scanner;
public class draw_pattter{
public static void main(String [] args )
{
 int i,j;
 
 
		//1 2 3
		//2 3
		//3
		
			Scanner sc = new Scanner(System.in);
		System.out.printf("enter the value of row =");
		int n =sc.nextInt();
		
		for(i=1;i<=n;i++)
		{
			for(j=1;j<=i;j++)
			{
				System.out.printf("");
			}
			for(j=i;j<=n;j++)
			{
				 System.out.print(" "+j+" ");
			}
			System.out.println(" ");
		}
		
	/*	
		// 	  1
		//	 1 2
		//	1 2 3
		// 1 2 3 4
		int n,sp;
		Scanner sc = new Scanner(System.in);
		System.out.printf("enter the value of row =");
		int m =sc.nextInt();
		
	for(n=1;n<=m;n++)
	{
		for(sp=1;sp<=m-n;sp++)
			{
				System.out.print(" ");
			}
			for(i=1;i<=n;i++)
			{
				 System.out.printf(" "+i);
			}
	System.out.println(" ");
	}	
*/
}
}