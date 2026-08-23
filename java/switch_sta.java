
//switch statement 

import java.util.Scanner;
public class switch_sta{
	public static void main (String []args)
	{
		Scanner sc = new Scanner(System.in);
		System.out.printf("enter the choice =");
		int choice =sc.nextInt();
		
		switch(choice)
		{
			case 1:
		       System.out.println("monday");
		        break;
		case 2:
		       System.out.println("tuesday");
		        break;
		case 3:
		       System.out.println("wensday");
		        break;
		case 4:
		       System.out.println("thu");
		        break;
				
		case 5:
		       System.out.println("fri");
		        break;
		case 6:
		       System.out.println("sat");
		        break;
		case 7:
		       System.out.println("sunday");
		        break;
		
		default :
		       System.out.println("wrong ch");
		        break;
}}}