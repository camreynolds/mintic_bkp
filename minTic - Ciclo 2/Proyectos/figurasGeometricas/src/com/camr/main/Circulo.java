package com.camr.main;

public class Circulo extends Figura{
	// ATTROBUTES.
	private int radio;
	
	// INHERITED MANDATORY METHODS.
	@Override
	public double calcularArea() {
		return 3.141592 * radio * radio;
	};
};
