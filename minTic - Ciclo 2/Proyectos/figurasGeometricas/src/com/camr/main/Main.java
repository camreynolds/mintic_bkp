package com.camr.main;

public class Main {

	public static void main(String[] args) {

		Triangulo 	triangulo 	= new Triangulo();
		Circulo 	circulo 	= new Circulo();
		Rectangulo 	rectangulo 	= new Rectangulo();
		
		triangulo.setNombre("isosceles");
		triangulo.	imprimir();
		circulo.	imprimir();
		rectangulo.	imprimir();
		System.out.println();

		System.out.println("I'm a " + triangulo.getNombre() + " triangle.");
	};

};
