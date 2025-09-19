#include <iostream>

using namespace std;

struct Pessoa {
    string nome;
    int idade;
};

Pessoa *novaPessoa() {
    Pessoa *nvp;

    nvp = new Pessoa;

    cout << endl << "Idade: "; cin >> nvp->idade; cin.ignore();
    cout << endl << "Nome: "; getline(cin,nvp->nome);

    return nvp;
}

void muda(Pessoa *p) {

   p->idade = 20;
   p->nome = "fulano";

}

void imprimePessoa(Pessoa *pess[], int n){
    cout << "-----------------------------" << endl;
    cout << "----Relatorio de Pessoas-----" << endl;
    cout << "-----------------------------" << endl;
    for(int i=0;i<n;i++)
        cout << pess[i]->nome << " - " << pess[i]->idade << endl;
}

int main()
{
    cout << "Struct Pessoa" << endl;

    Pessoa p;

    p.idade = 10;
    p.nome = "ricardo";

    muda(&p);

    cout << p.idade << " " << p.nome << endl;

    int nPessoas,i;

    cout << "Quantas Pessoas? "; cin >> nPessoas;

    Pessoa *pessoas[nPessoas];

    for(i=0;i<nPessoas;i++)
        pessoas[i] = novaPessoa();


    imprimePessoa(pessoas,nPessoas);

    delete[] pessoas;

    return 0;
}
