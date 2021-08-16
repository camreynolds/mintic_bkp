package com.camr.main;

//import java.util.Scanner;
import java.util.ArrayList;

public class Main {

	public static void main(String[] args) {
		double resp_liq_prestaciones, resp_liq_seg_social, resp_liq_nomina, resp_liq_parafiscales; 
		int dias_trabajados;	
		ArrayList<Empleado> empleados = new ArrayList<Empleado>();
		//Scanner lector = new Scanner(System.in);
		
		Empleado empleado = new Empleado("Sara" , 1810050);
		dias_trabajados = 152;
		
		empleados.add(empleado);
		
		resp_liq_prestaciones 	= Aseguradora.liquidarPrestaciones(empleado, dias_trabajados);
		resp_liq_seg_social		= Aseguradora.liquidarSegSocial(empleado, dias_trabajados);
		resp_liq_nomina			= Aseguradora.liquidarNomina(empleado, dias_trabajados);
		resp_liq_parafiscales	= Aseguradora.liquidarParafiscales(empleado, dias_trabajados);
		
		System.out.println("Nombre del empleado(a): 			" + empleados.get(0).getNombre());
		System.out.println("Liquidación prestaciones sociales: 	" + String.format("%.2f",resp_liq_prestaciones));
		System.out.println("Liquidación seguro social: 			" + String.format("%.2f", resp_liq_seg_social));
		System.out.println("Liquidación nomina: 				" + String.format("%.2f", resp_liq_nomina));
		System.out.println("Liquidación parafiscales: 			" + String.format("%.2f", resp_liq_parafiscales));
		
	};
};
