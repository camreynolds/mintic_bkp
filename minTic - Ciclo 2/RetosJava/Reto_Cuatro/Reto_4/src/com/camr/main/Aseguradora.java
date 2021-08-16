package com.camr.main;

public class Aseguradora {
	// ATTRIBUTES.
	final private static double PORC_SALUD 			= 0.085;
	final private static double PORC_INTERES_CESANTIAS	= 0.12;
	final private static double PORC_PENSION 		= 0.12; 
	final private static double PORC_RIESGOS_LABORALES	= 0.00522;
	final private static double PORC_SALUD_PENSION		= 0.04;
	final private static double PORC_CAJA_COMP_FAMILIAR     = 0.04;
	final private static double PORC_ICBF 			= 0.03;
	final private static double PORC_SENA 			= 0.02;
	final private static double SALARIO_MINIMO		= 908526;
	final private static double AUXILIO_TRANSPORTE		= 106454;
	final private static int DIAS_MES 			= 30;
	
	// METHODS.
	public static double liquidarPrestaciones(Empleado empleado, int dias_trabajados) {
		
		double prima_servicios, cesantias, intereses_cesantias, vacaciones, liquidacion;
		
		if(empleado.getSalario() < SALARIO_MINIMO * 2) {
			System.out.println("*** Cálculo para salario menor a 2 salarios mínimos. ***");
			
			prima_servicios     = ((empleado.getSalario() + AUXILIO_TRANSPORTE) * dias_trabajados) / 360;
			cesantias           = ((empleado.getSalario() + AUXILIO_TRANSPORTE) * dias_trabajados) / 360;
			intereses_cesantias = cesantias * PORC_INTERES_CESANTIAS;
			vacaciones          = (empleado.getSalario() * dias_trabajados) / 720;
			liquidacion         = prima_servicios + cesantias + intereses_cesantias + vacaciones;
		} else {
			System.out.println("*** Cálculo para salario mayor a 2 salarios mínimos. ***");
			
			prima_servicios     = (empleado.getSalario() * dias_trabajados) / 360;
			cesantias           = (empleado.getSalario() * dias_trabajados) / 360;
			intereses_cesantias = cesantias * PORC_INTERES_CESANTIAS;
			vacaciones          = (empleado.getSalario() * dias_trabajados) / 720;
			liquidacion         = prima_servicios + cesantias + intereses_cesantias + vacaciones;
		}
		
		return liquidacion;	
	};
	
	public static double liquidarSegSocial(Empleado empleado, int dias_trabajados) {
		double salud, pension, riesgos_laborales, respuesta;
		
		salud 			= (((empleado.getSalario() / 30) * PORC_SALUD) * dias_trabajados);
		pension 		= (((empleado.getSalario() / 30) * PORC_PENSION) * dias_trabajados);
		riesgos_laborales 	= (((empleado.getSalario() / 30) * PORC_RIESGOS_LABORALES) * dias_trabajados);
		respuesta 		= salud + pension + riesgos_laborales;
		
		return respuesta;
	};
	
	public static double liquidarNomina(Empleado empleado, int dias_trabajados) { 
		
		double total_devengado, aporte_salud, aporte_pension, total_nomina;
		
		if(empleado.getSalario() < SALARIO_MINIMO * 2) {
			total_devengado     = empleado.getSalario() + AUXILIO_TRANSPORTE;
			aporte_salud        = (empleado.getSalario() * (PORC_SALUD_PENSION * 2) ) / DIAS_MES * dias_trabajados;
			aporte_pension      = (empleado.getSalario() * PORC_SALUD_PENSION) / DIAS_MES  * dias_trabajados;
			total_nomina        = total_devengado + aporte_salud + aporte_pension;
		}else {
			total_devengado     = empleado.getSalario();
			aporte_salud        = (empleado.getSalario() * PORC_SALUD_PENSION) / DIAS_MES  * dias_trabajados;
			aporte_pension      = (empleado.getSalario() * PORC_SALUD_PENSION) / DIAS_MES  * dias_trabajados;
			total_nomina        = total_devengado + aporte_salud + aporte_pension;
		}
		
		return total_nomina;
	};

	public static double liquidarParafiscales(Empleado empleado, int dias_trabajados) {
		
		double aporte_caja_comp_familiar, aporte_icbf, aporte_sena, total_parafiscales;
		
		aporte_caja_comp_familiar 	= ( ((empleado.getSalario() * PORC_CAJA_COMP_FAMILIAR) / DIAS_MES) * dias_trabajados );
		aporte_icbf 			= ( ((empleado.getSalario() * PORC_ICBF) / DIAS_MES) * dias_trabajados );
		aporte_sena 			= ( ((empleado.getSalario() * PORC_SENA) / DIAS_MES) * dias_trabajados );
		total_parafiscales              = aporte_caja_comp_familiar + aporte_icbf + aporte_sena;
		
		
		return total_parafiscales;
	};

};