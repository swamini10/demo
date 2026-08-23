import java.util.Scanner.*;
	public class switchcase
{
	public static void main (String [] args)
	{
		int a,b,c,ch;
		a=10;
		b=20;
		ch=2;
		
		switch(ch)
		{
		case 1:c=a+b;
		       System.out.println("addition ="+c);
		        break;
		case 2:c=a-b;
		       System.out.println("substraction ="+c);
		        break;
		case 3:c=a/b;
		       System.out.println("division ="+c);
		        break;
		case 4:c=a*b;
		       System.out.println("multipication ="+c);
		        break;
		default :
		       System.out.println("wrong ch");
		        break;
		}
	}
}