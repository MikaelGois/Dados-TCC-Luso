import java.util.Scanner;

/* T5 - maximo divisor comum por funcao propria */
public class T5 {
    static int mdc(int a, int b) {
        while (b != 0) {
            int r = a % b;
            a = b;
            b = r;
        }
        return a;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        System.out.println(mdc(a, b));
    }
}
