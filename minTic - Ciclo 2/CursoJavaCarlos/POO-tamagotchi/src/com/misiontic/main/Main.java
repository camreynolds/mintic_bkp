package com.misiontic.main;

public class Main {

	public static void main(String[] args) {		

		Animal cat = new Animal(6);
		Animal dog = new Animal(15);
		Bird bird = new Bird(2);
		Veterinary veterinary1 = new Veterinary();		
		Medicine medicine1 = new Medicine(10, "Dolex");
				
		/*
		cat.setWeight(10);
		cat.setHappiness(100); 	// Va de 0 a 100. 0 es triste - 100 es feliz.
		cat.setHealth(100); 	// Va de 0 a 100. 0 es muerto - 100 es muy saludablre.
		cat.setHungry(0); 		// Va de 0 a 100. 0 es sin hambre - 100 es famélico.
		cat.setSleep(0);		// Va de 0 a 100. 0 es muy despierto - 100 dormido.
		*/
		
		System.out.println("Hambre del gato: " + cat.getHungry());
		
		Medicine m = veterinary1.prescibeMedicine(cat);
		//System.out.println("La medicina rescetada es: " + m.getName()); 
		
		
//		System.out.println(Math.floor((100 - 50) / 100));
//		System.out.println(Math.ceil(5.25));
	};
};