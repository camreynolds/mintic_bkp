package com.camr.main;

public class Aseguradora {
	// ATTRIBUTES.
	final private static double porc_salud 				= 0.085;
	final private static double porc_interes_cesantias	= 0.12;
	final private static double porc_pension 			= 0.12; 
	final private static double porc_riesgos_laborales	= 0.00522;
	final private static double porc_salud_pension		= 0.04;
	final private static double porc_caja_comp_familiar = 0.04;
	final private static double porc_icbf 				= 0.03;
	final private static double porc_sena 				= 0.02;
	final private static double salario_minimo			= 908526;
	final private static double auxilio_transporte		= 106454;
	final private static int dias_mes 					= 30;
	
	// METHODS.
	public static double liquidarPrestaciones(Empleado empleado, int dias_trabajados) {
		
		double prima_servicios, cesantias, intereses_cesantias, vacaciones, liquidacion; // respuesta;
		
		if(empleado.getSalario() < salario_minimo * 2) {
			System.out.println("*** Cálculo para salario menor a 2 salarios mínimos. ***");
			
			prima_servicios = ((empleado.getSalario() + auxilio_transporte) * dias_trabajados) / 360;
			cesantias = ((empleado.getSalario() + auxilio_transporte) * dias_trabajados) / 360;
			intereses_cesantias = cesantias * porc_interes_cesantias;
			vacaciones = (empleado.getSalario() * dias_trabajados) / 720;
			liquidacion = prima_servicios + cesantias + intereses_cesantias + vacaciones;
		} else {
			System.out.println("*** Cálculo para salario mayor a 2 salarios mínimos. ***");
			
			prima_servicios = (empleado.getSalario() * dias_trabajados) / 360;
			cesantias = (empleado.getSalario() * dias_trabajados) / 360;
			intereses_cesantias = cesantias * porc_interes_cesantias;
			vacaciones = (empleado.getSalario() * dias_trabajados) / 720;
			liquidacion = prima_servicios + cesantias + intereses_cesantias + vacaciones;
		};
		
		//respuesta = Math.ceil(liquidacion);
		return liquidacion;	
		//return respuesta;
	};
	
	public static double liquidarSegSocial(Empleado empleado, int dias_trabajados) {
		double salud, pension, riesgos_laborales, respuesta;
		
		salud 				= (((empleado.getSalario() / 30) * porc_salud) * dias_trabajados);
		pension 			= (((empleado.getSalario() / 30) * porc_pension) * dias_trabajados);
		riesgos_laborales 	= (((empleado.getSalario() / 30) * porc_riesgos_laborales) * dias_trabajados);
		respuesta 			= salud + pension + riesgos_laborales;
		
		return respuesta;
	};
	
	public static double liquidarNomina(Empleado empleado, int dias_trabajados) { 
		
		double total_devengado, aporte_salud, aporte_pension, total_nomina;
		
		if(empleado.getSalario() < salario_minimo * 2) {
			total_devengado 	= empleado.getSalario() + auxilio_transporte;
			aporte_salud 		= ( (empleado.getSalario() * porc_salud_pension) / dias_mes ) * dias_trabajados;
			aporte_pension 		= ( (empleado.getSalario() * porc_salud_pension) / dias_mes ) * dias_trabajados;
			total_nomina 		= total_devengado + aporte_salud + aporte_pension; 
		}else {
			total_devengado 	= empleado.getSalario();
			aporte_salud 		= ( (empleado.getSalario() * porc_salud_pension) / dias_mes ) * dias_trabajados;
			aporte_pension 		= ( (empleado.getSalario() * porc_salud_pension) / dias_mes ) * dias_trabajados;
			total_nomina 		= total_devengado + aporte_salud + aporte_pension;
		};
		
		return total_nomina;
	};

	public static double liquidarParafiscales(Empleado empleado, int dias_trabajados) {
		double aporte_caja_comp_familiar, aporte_icbf, aporte_sena, total_parafiscales;
		
		aporte_caja_comp_familiar 	= ( ((empleado.getSalario() * porc_caja_comp_familiar) / dias_mes) * dias_trabajados );
		aporte_icbf 				= ( ((empleado.getSalario() * porc_icbf) / dias_mes) * dias_trabajados );
		aporte_sena 				= ( ((empleado.getSalario() * porc_sena) / dias_mes) * dias_trabajados );
		total_parafiscales			= aporte_caja_comp_familiar + aporte_icbf + aporte_sena;
		
		return total_parafiscales;
	};

};


