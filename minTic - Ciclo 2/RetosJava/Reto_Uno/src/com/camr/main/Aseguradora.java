package com.camr.main;

public class Aseguradora {
	
	public static double liquidarPrestaciones(int salario, int diasTrabajados) {
		
		double prima_servicios, cesantias, intereses_cesantias, vacaciones, resultado;
		int respuesta;
		
		prima_servicios = salario * diasTrabajados / 360;
		cesantias = salario * diasTrabajados / 360;
		intereses_cesantias = cesantias * 0.12;
		vacaciones = salario * diasTrabajados / 720;
		
		resultado = prima_servicios + cesantias + intereses_cesantias + vacaciones;
		respuesta = (int) Math.ceil(resultado);		
		
		return respuesta;
	}
}
