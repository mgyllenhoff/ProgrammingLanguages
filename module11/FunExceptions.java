public class FunExceptions {
    public int fun1(String arg) {
        try {
            int num = 121/Integer.parseInt(arg); 
            System.out.println(num);
            return num; // line 6
        }
        catch(ArithmeticException e){
            System.out.println("Number should not be divided by zero");
            // return -1; // line 10
        }
        finally {
            System.out.println("Finally, clear created buffers, close file handles, etc.");
            // return -2; // line 14
        }
        System.out.println("Completed tricky math operation."); 
        return 0; // line 17
    }
    public static void main(String args[]) {
        FunExceptions fe = new FunExceptions();
        System.out.println("Result: " + fe.fun1(args[0]));
    }
}