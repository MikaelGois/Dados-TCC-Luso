import java.util.Scanner;

/* T3 - soma de 1 ate n */
public class T3 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int soma = 0;
        for (int i = 1; i <= n; i++) {
            soma = soma + i;
        }
        System.out.println(soma);
    }
}
