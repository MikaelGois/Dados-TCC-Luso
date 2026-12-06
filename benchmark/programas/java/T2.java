import java.util.Locale;
import java.util.Scanner;

/* T2 - media de tres notas, aprovado / recuperacao / reprovado
   Locale.US porque, na localidade pt-BR, o Scanner espera virgula decimal. */
public class T2 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in).useLocale(Locale.US);
        double n1 = sc.nextDouble();
        double n2 = sc.nextDouble();
        double n3 = sc.nextDouble();
        double media = (n1 + n2 + n3) / 3;

        if (media >= 6) {
            System.out.println("aprovado");
        } else if (media >= 4) {
            System.out.println("recuperacao");
        } else {
            System.out.println("reprovado");
        }
    }
}
