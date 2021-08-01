package com.camr.main;

import java.util.Scanner;

public class Main {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner lector = new Scanner(System.in);
		
		System.out.println("Multiplicación");
		System.out.print("Ingrese el primer número a multiplicar: ");
		int a = lector.nextInt();
		System.out.print("Ingrese el segundo número a multiplicar: ");
		int b = lector.nextInt();
		
		System.out.println("El resultado es: " +Calculadora.multiplicar(a, b));
		
		// Salto de línea.
		System.out.println();
		
		System.out.println("Exponente");
		
		System.out.print("Ingrese el número a calcular: ");
		int c = lector.nextInt();
		lector.close();
		System.out.print("El resultado es: " + Calculadora.exponencial(c));
	}

}
