import java.util.Scanner;
public class perscent
{
    public static void main(String[] args) {
		
		 Scanner sc= new Scanner(System.in);
        System.out.printf("enter your sb1 :");
        float sb1 =sc.nextFloat();
        System.out.printf("enter your sb2 :");
        float sb2 =sc.nextFloat();
        System.out.printf("enter your sb3 :");
        float sb3 =sc.nextFloat();
		System.out.printf("enter your sb4 :");
        float sb4 =sc.nextFloat();
        System.out.printf("enter your sb5 :");
        float sb5 =sc.nextFloat();
		
		float sum=sb1+sb2+sb3+sb4+sb5;
		   System.out.println( sum);
		float avg=sum/5;
		   System.out.println( avg);
        float percentage =(sum/500)*100;
        System.out.println( percentage);
    }
}