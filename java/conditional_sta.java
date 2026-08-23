//conditional statement 
//notbook pen
import java.util.Scanner;
public class conditional_sta
 {
       public static void main (String []args)
	{
		Scanner sc = new Scanner(System.in);
		System.out.printf("enter the cash =");
		int cash =sc.nextInt();
		
		if(cash < 10){
		   System.out.println("Cannot by anything");
		   System.out.println("get more cash");	
		   }
	  else if(cash > 10 && cash < 50){
		   System.out.println("Can get 1 thing");	
		    }
		else 
		    {
		   System.out.println("Can get both");
			}
	    }
	} 