package com.misiontic.main;

//import java.util.HashSet;

public class Veterinary {
	// ATTRIBUTES.
		// AQUÍ VAN LOS ATRIBUTOS/PROPIEDADES DE LA CLASE.

	// CONSTRUCTOR.
	public void Veterinary() {
		// AQUÍ VAN LAS SENTENCIAS PARA DEFINIR EL CONSTRUCTOR.
	};
	
	// GETTERS.
		// AQUÍ VAN LOS GETTERS.
	
	// SETTERS.
		// AQUÍ VAN LOS SETTERS.	
	
	// METHODS.
	protected Medicine prescibeMedicine (Animal pet) {
		return null;		
		
		/*
		// CPODIGO SIN COMPLETAR DEL PROFESOR. (ANALIZAR).
		 
		int triage =	100 - pet.getHealth()
						+ (100 - pet.getSleep()) / 10
						+ (100 - pet.getHungry()) / 10;
		
		return medicines.stream()
				.filter(x -> x.healing > triege)
				.sorted()
				.findFirst()
				.get();
		*/
	};
	
	//	ListMedicine = Medicine;
	
//	static HashSet<Medicine> medicines = new HashSet<Medicine>();
//	
//	public Veterinary () {
//		
//	};
//	
//	protected Medicine prescribeMedicine (Animal pet) {
//		int triage	=	( 100 - pet.health )
//						+ ( 100 - pet.sleep) / 10
//						+ ( 100 - pet.hungry) / 10;
//		
//		return medicines.stream()
//				.filter( x -> x.healing > triage)
//				.sorted()
//				.findFirst()
//				.get();
//	} ;
};	
