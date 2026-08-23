//pattter
//*
//**
//***
//****

import java.util.Scanner;

public class pattter{
public static void main(String [] args )
{
	
	int i,j;
	for(i=1;i<=4;i++)
	{
	for(j=1;j<=i;j++)	
	{
     System.out.printf("*");
	}
	System.out.printf("\n");
	}

	
	
//****
//***
//**
//*
/*
	int i,j;
	for(i=4;i>=1;i--)
	{
	for(j=1;j<=i;j++)	
	{
     System.out.printf("*");
	}
	System.out.printf("\n");
	}
	
	
	//		*
	//     * *
	//    * * *
	//   * * * *
	int n=1,sp,i;
		Scanner sc = new Scanner(System.in);
		System.out.printf("enter the value of row =");
		int m =sc.nextInt();
		
	for(n=1;n<=m;n++) // no of line 
	{
		for(sp=1;sp<=n;sp++)
			{
				System.out.print(" ");
			}
			for(i=1;i<=m;i++)
			{
				 System.out.printf(" "+i);
			}
	System.out.println(" "); 	//print on next line
	}	
	*/

}
}