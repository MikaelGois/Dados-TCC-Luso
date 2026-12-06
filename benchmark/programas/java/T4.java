import java.util.Scanner;

/* T4 - maior e menor de uma sequencia */
public class T4 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] valores = new int[n];
        for (int i = 0; i < n; i++) {
            valores[i] = sc.nextInt();
        }

        int maior = valores[0];
        int menor = valores[0];
        for (int i = 1; i < n; i++) {
            if (valores[i] > maior) {
                maior = valores[i];
            }
            if (valores[i] < menor) {
                menor = valores[i];
            }
        }
        System.out.println(maior);
        System.out.println(menor);
    }
}
