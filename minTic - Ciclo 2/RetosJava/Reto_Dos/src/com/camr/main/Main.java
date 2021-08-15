package com.camr.main;

import java.util.Scanner;
import java.util.Date;

public class Main {

	public static void main(String[] args) {
		int resp_liq_prestaciones, resp_liq_seg_social;	
		Scanner lector = new Scanner(System.in);
	
		System.out.print("Escriba el salario mensual: ");
		int salario = lector.nextInt();
		System.out.print("Escriba cantidad de días trabajados: ");
		int dias_trabajados = lector.nextInt();
		
		//lector.close();

		resp_liq_prestaciones = (int) Aseguradora.liquidarPrestaciones(salario, dias_trabajados);
		System.out.println("Liquidación Prestaciones: " + resp_liq_prestaciones);
		
		resp_liq_seg_social = (int) Aseguradora.liquidarSegSocial(salario, dias_trabajados);
		System.out.println("Liquidación Seguradad Social: " + resp_liq_seg_social);
		
	};
};
