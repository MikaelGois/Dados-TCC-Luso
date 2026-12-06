/* T6 - dois contadores independentes */
class Contador {
    int valor;

    Contador(int inicio) {
        this.valor = inicio;
    }

    void incrementar() {
        this.valor = this.valor + 1;
    }

    int obter() {
        return this.valor;
    }
}

public class T6 {
    public static void main(String[] args) {
        Contador c1 = new Contador(0);
        c1.incrementar();
        System.out.println(c1.obter());
        c1.incrementar();
        System.out.println(c1.obter());

        Contador c2 = new Contador(10);
        System.out.println(c2.obter());
    }
}
