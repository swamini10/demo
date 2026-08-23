import java.util.Scanner;
	public class posneg
{
	public static void main (String [] args)
	{
		int no;
		System.out.println(" enter the term = ");
		Scanner r= new Scanner(System.in);
		no=r.nextInt();
		if (no>0)
			{
			System.out.println("no is positive");
			}
			else if(no<0)
			{
			System.out.println("no is negative");
			}
		else
		{
			System.out.println("no is zero");
		}	
	}
}