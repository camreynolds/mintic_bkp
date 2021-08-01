package com.misiontic.main;

public class Main {

	public static void main(String[] args) {
			
		Animal gatico = new Animal();
		
		gatico.hambre = 5;
		gatico.felicidad = 70;
		
		System.out.println(gatico.hambre);
		gatico.comer();
		

	}

}
