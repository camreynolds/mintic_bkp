package com.camr.main;

import java.util.concurrent.atomic.AtomicInteger;

public class Empleado {
	// ATTRIBUTES.
	private static final AtomicInteger conteo = new AtomicInteger();
	private int id, dias_trabajados, salario;
	private String nombre;
	
	// CONSTRUCTOR.
	public Empleado(String nombre, int salario) {
		this.id 		= conteo.incrementAndGet();
		this.nombre 	= nombre;
		this.salario 	= salario;
	};
	// SETTERS.
	public void setDiasTrabajados(int dias_trabajados) { this.dias_trabajados = dias_trabajados; }; 
	
	// GETTERS.
	public int getId()				{ return id;};
	public int getDiasTrabajados() 	{ return dias_trabajados;};
	public int getSalario() 		{ return salario; };
	public String getNombre() 		{ return nombre; };
	
};
