import java.util.Scanner;
public class input{
 public static void main (String [] args)
 {
	 //int input 
 Scanner sc = new Scanner(System.in);
 System.out.println("enter the age =");
 int age =sc.nextInt();
  System.out.println( "age of person ="+age );
  
  //String input
  Scanner s = new Scanner(System.in);
 System.out.println("enter the name =");
 String name =s.next();
  System.out.println( "name of person ="+name );
  
  //full sentence 
   Scanner se = new Scanner(System.in);
 System.out.println("enter the sentence  =");
 String sentence =se.nextLine();
  System.out.println( "name of sentence ="+sentence );
 } 
}