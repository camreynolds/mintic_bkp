package com.camr.main;

import java.util.Scanner;
//import java.util.Date;

public class Main {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner lector = new Scanner(System.in);
		int salida;
		
		System.out.print("Escriba el salario mensual: ");
		int salario = lector.nextInt();
		System.out.print("Escriba cantidad de días trabajados: ");
		int dias_trabajados = lector.nextInt();
		
		//lector.close();
		
		//System.out.println(Aseguradora.liquidarPrestaciones(salario, dias_trabajados));
		salida = (int) Aseguradora.liquidarPrestaciones(salario, dias_trabajados);
		
		System.out.print("Salida: " + salida);
	};
};
