//pattter_1to10
//1
//2 3
//4 5 6
//7 8 9 10

import java.util.Scanner;
public class pattter1to10{
public static void main(String [] args )
{

	int i,j,no=1;
	for(i=1;i<=4;i++)
	{

	for(j=1;j<=i;j++)	
	{
     System.out.printf(" "+no);
	 no++;
	}
	System.out.printf("j\n"+j);
	}
//1 2 3 4 
//5 6 7
//8 9
//10
/*
   int i,j,no=1;
	for(i=4;i>=1;i--)
	{
	for(j=1;j<=i;j++)	
	{
     System.out.printf(""+no);
	 no++;
	}
	System.out.printf("\n");
	}

*/
/*
 //10
 //9 8
 //7 6 5
 //4 3 2 1
 
	int i,j,no=10;
	for(i=1;i<=4;i++)
	{
	for(j=1;j<=i;j++)	
	{
     System.out.printf("\t"+no);
	 no--;
	}
	System.out.printf("\n");
	}
	*/
	
//10 9 8 7 
//6 5 4
//3 2 
//1
/*
	int i,j,no=10;
	for(i=4;i>=1;i--)
	{
	for(j=1;j<=i;j++)	
	{
     System.out.printf("\t"+no);
	 no--;
	}
	System.out.printf("\n");
	}

	int n,sp,i;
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