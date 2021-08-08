package com.misiontic.main;

public class Main {

	public static void main(String[] args) {		
		Animal cat = new Animal();
		Veterinary veterinary = new Veterinary();
		
		
		cat.weight = 10;
		cat.happiness = 100; 	// Va de 0 a 100. 0 es triste - 100 es feliz.
		cat.health = 100; 		// Va de 0 a 100. 0 es muerto - 100 es muy saludablre.
		cat.hungry = 0; 		// Va de 0 a 100. 0 es sin hambre - 100 es famélico.
		cat.sleep = 0;			// Va de 0 a 100. 0 es muy despierto - 100 dormido.
		
		System.out.println("Hambre del gato: " + cat.hungry);
		
		Medicine m = veterinary.prescibeMedicine(cat);
		System.out.println("La medicina rescetada es: " + m.name); 
		
		
//		System.out.println(Math.floor((100 - 50) / 100));
//		System.out.println(Math.ceil(5.25));
	};
};