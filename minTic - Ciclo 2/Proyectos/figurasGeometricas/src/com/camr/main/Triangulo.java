package com.camr.main;

public class Triangulo extends Figura{
	// ATTRIBUTES.
	private int base;
	private int altura;
	
	// INHERITED MANDATORY METHODS.
	@Override
	public double calcularArea() {
		return base * altura / 2;
	};
	
	// METHODS.
	@Override
	public void imprimir() {
		//super.imprimir(); // ESTE MÉTODO PROVIENE DEL PADRE.
		System.out.println("Hi, I'm a triangle.");
	};
	/*
	 *** VERIFICAR SI LOS MÉTODOS HEREDADOS SE PUEDEN SOBREESCRIBIR DE OTRA MANERA ***
	 */
};
