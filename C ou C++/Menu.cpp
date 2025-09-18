//Includes:
#include <stdio.h>
#include <locale.h>
#include <conio.h>
#include <windows.h>
//-------------------------------------------------------------
// Personalizacao de Cores:
/*             0     1    2     3   4      5     6       7         8      */
typedef enum{BLACK,BLUE,GREEN,CYAN,RED,MAGENTA,BROWN,LIGHTGRAY,DARKGRAY,
LIGHTBLUE,LIGHTGREEN,LIGHTCYAN,LIGHTRED,LIGHTMAGENTA,YELLOW,WHITE} COLORS;
/* 9         10        11        12        13          14    15          */
//-------------------------------------------------------------
//Cores padrao terminal:
static int __FOREGROUND = BLACK; //Cor da letra
static int __BACKGROUND = BLACK; //Cor do fundo
//-------------------------------------------------------------
//Funcao alteracao das letras no terminal:
void textcolor (int letra, int fundo){
    __FOREGROUND = letra;
    __BACKGROUND = fundo;
    SetConsoleTextAttribute (GetStdHandle (STD_OUTPUT_HANDLE),
    letra + (__BACKGROUND << 4));
}
//-------------------------------------------------------------
//Funcao para posicionar o cursor no terminal:
void gotoxy(int x,int y){
    COORD c;
    c.X = x;
    c.Y = y;
    SetConsoleCursorPosition(GetStdHandle(STD_OUTPUT_HANDLE),c);
}
//-------------------------------------------------------------
//Funcoes exemplo do menu, cada uma cria uma tela diferente.
    //Como é apenas exemplo, cada funcao apenas imprime uma mensagem
        //e volta ao menu ao apertar uma tecla.
void adicionar_series(){
    textcolor(GREEN,BLACK);/* primeiro cor letra segundo cor fundo */
    printf("Adicionando series . . . !    tecle");
    getch();
}
void editar_series(){
    textcolor(GREEN,BLACK);
    printf("Editando series . . . !    tecle");
    getch();
}
void remover_series(){
    textcolor(GREEN,BLACK);
    printf("Removendo Series . . . !    tecle");
    getch();
}
void listar_series(){
    textcolor(GREEN,BLACK);
    printf("Listando Series . . . !    tecle");
    getch();
}
void pesquisar_series(){
    textcolor(GREEN,BLACK);
    printf("Pesquisando Series . . . !   tecle");
    getch();
}
void sair(){
    textcolor(GREEN,BLACK);
    gotoxy(0,20);
    printf("Saindo . . . !    tecle\n\n");
    getch();
    textcolor(RED,BLACK);
    exit(0);
}
int main(){
    int li=1,tecla;
    setlocale(LC_ALL,"");
    while(li != 6)
    {
        //Menu principal (fique atento aos indices do gotoxy)
        textcolor(CYAN,BLACK);
        system("cls");
        printf("\t\tMENU\n");
        printf("\t1 - ADICIONAR SeRIES\n");
        printf("\t2 - EDITAR    SeRIES\n");
        printf("\t3 - REMOVER   SeRIES\n");
        printf("\t4 - lISTAR    SeRIES\n");
        printf("\t5 - PESQUISAR SeRIES\n");
        printf("\t6 - SAIR\n");
        printf("\t   OPCAO: ");
        gotoxy(4,li);
        printf("->"); // Mostra em qual linha o cursor esta
        gotoxy(119,29);
        do
        {
            tecla=0;

            if(kbhit()) //Configura o menu para navegar com as setas:
            {
                tecla = getch();
                gotoxy(4,li);
                printf("  ");

                if(tecla==224)
                    tecla = getch();

                if(tecla == 72)
                    li--;

                else
                    if(tecla == 80)
                        li++;
                if(li > 6)
                    li=1;
                else
                    if(li < 1)
                        li=6;

                gotoxy(4,li);
                printf("->");
                gotoxy(119,29);// se nao quiser que o "input" fique piscando ali (nao ha como remover)
            }
        }
        while(tecla != 13); //enquanto nao apertar ENTER
        system("cls");
        switch(li){
        case 1:
            adicionar_series();
            break;
        case 2:
            editar_series();
            break;
        case 3:
            remover_series();
            break;
        case 4:
            listar_series();
            break;
        case 5:
            pesquisar_series();
            break;
        case 6:
            sair();
        }
    }
    return 0;
}
