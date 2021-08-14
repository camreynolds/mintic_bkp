package com.camr.main;

public abstract class Figura {
	
	// ATTIRBUTES.
	private String nombre;
	
	//GETTERS.
	public String getNombre() { return nombre; };
	
	// SETTERS.
	public void setNombre(String nombre) { this.nombre = nombre; };
	
	// MANDATORY METHODS.
	public abstract double calcularArea();
	
	// HERITABLE METHODS.
	public void imprimir() {
		System.out.println("Hi, I'm a geometric figure.");
	};
};