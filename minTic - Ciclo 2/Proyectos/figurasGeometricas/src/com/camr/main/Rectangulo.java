package com.camr.main;

public class Rectangulo extends Figura{
	// ATRIBUTTES.
	private int ancho;
	private int alto;
	
	// INHERITED MANDATORY METHODS.
	@Override
	public double calcularArea() {
		return alto * ancho;
	};
};
