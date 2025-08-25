class Test {  // Line 1
  int x;
  Test(int i) { x = i; }
  Test()      { x = 0; }
}
class Main  {  // Line 6
  public static void main(String[] args) {
    Test t = new Test(5);  // Line 8
    change(t);
    System.out.println(t.x);  // Line 10
  }
  public static void change(Test t) {  // Line 12
    t = new Test();  // Line 13
    t.x = 10;
  }
}