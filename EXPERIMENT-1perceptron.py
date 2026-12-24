class Student {
    static string college = "Mother teresa collegeof Institute";
    static int count = 0;
    int rollNo;
    String Name;
    int age;
    static {
        Sysyem.out.println("static Block Executed");
        System.out.println("college: " + college);
    }
    {
        System.out.println("Instance Block Executed");
        count++;
    }
    Student(int rollNo, String Name, int age) {
        this.rollNo = rollNo;
        this.Name = Name;
        this.age = age;
        System.out.println("Constructor Executed");
    }
    void display() {
        System.out.println("Roll No: " + this.rollNo);
        System.out.println("Name: " + this.Name);
        System.out.println("Age: " + this.age);
    }
    static void showCount() {
        System.out.println("Total Students: " + count);
    }
    public static void ,main(String[] args) {
        System.out.println("\nCreating First student");
        Student s1 = new Student(101, "jyotheesh", 20);
        s1.display();
        System.out.println("\nCreating Second student");
        Student s2 = new Student(102, "pallavi", 21);
        s2.display();
        Student.showCount();
    }
}