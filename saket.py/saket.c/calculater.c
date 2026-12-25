#include <stdio.h>

int main() {
  int a, b;
  printf("Enter A:");
  scanf("%d",&a);
  
  printf("Enter B:");
  scanf("%d",&b);
  
   int addition = a + b;
   int subtraction = a - b;
   int multiplication = a * b;
   int divi = a/b;
   int mod = a%b;
   
   printf("Addition is: %d\n", addition);
   printf("Subtraction is: %d\n", subtraction);
   printf("Multiplication is: %d\n", multiplication);
   printf("Division is: %d\n", divi);
   printf("Addition is: %d\n", addition);
   
  return 0;
}