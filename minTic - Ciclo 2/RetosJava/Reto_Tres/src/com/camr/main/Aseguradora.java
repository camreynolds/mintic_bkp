package com.camr.main;

public class Aseguradora {
	// ATTRIBUTES.
	final private static double porc_salud 				= 0.085;
	final private static double porc_interes_cesantias	= 0.12;
	final private static double porc_pension 			= 0.12; 
	final private static double porc_riesgos_laborales	= 0.00522;
	final private static double salario_minimo			= 908526;
	final private static double auxilio_transporte		= 106454;
	
	// METHODS.
	public static double liquidarPrestaciones(int salario, int dias_trabajados) {
		
		double prima_servicios, cesantias, intereses_cesantias, vacaciones, liquidacion, respuesta;
		
		if(salario < salario_minimo * 2) {
			System.out.println("*** Cálculo para salario menor a 2 salarios mínimos. ***");
			prima_servicios = ((salario + auxilio_transporte) * dias_trabajados) / 360;
			cesantias = ((salario + auxilio_transporte) * dias_trabajados) / 360;
			intereses_cesantias = cesantias * porc_interes_cesantias;
			vacaciones = (salario * dias_trabajados) / 720;
			liquidacion = prima_servicios + cesantias + intereses_cesantias + vacaciones;
		} else {
			System.out.println("*** Cálculo para salario mayor a 2 salarios mínimos. ***");
			prima_servicios = (salario * dias_trabajados) / 360;
			cesantias = (salario * dias_trabajados) / 360;
			intereses_cesantias = cesantias * porc_interes_cesantias;
			vacaciones = (salario * dias_trabajados) / 720;
			liquidacion = prima_servicios + cesantias + intereses_cesantias + vacaciones;
		};
		
		respuesta = Math.ceil(liquidacion);		
		return respuesta;
	};
	
	public static double liquidarSegSocial(int salario, int dias_trabajados) {
		double salud, pension, riesgos_laborales, respuesta;
		
		salud 				= (((salario / 30) * porc_salud) * dias_trabajados);
		pension 			= (((salario / 30) * porc_pension) * dias_trabajados);
		riesgos_laborales 	= (((salario / 30) * porc_riesgos_laborales) * dias_trabajados);
		respuesta 			= salud + pension + riesgos_laborales;
		
		return respuesta;
	};
	
};


