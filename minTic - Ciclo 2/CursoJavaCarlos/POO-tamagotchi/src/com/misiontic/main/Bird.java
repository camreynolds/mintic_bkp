package com.misiontic.main;

public class Bird extends Animal {
	
	// CONSTRUCTORS.
	public Bird(float weight) {
		super(weight);
		// TODO Auto-generated constructor stub
	};
	
	public Bird(float weight, int happiness) {
		super(weight, happiness);
	};
	
	// METHODS.
	private void fly() {
		setSleep(getSleep() + 2);
		setHungry(getHungry() + 4);
		setWeight(getWeight() - 0.5F);	// 0.5 F -> la "F" al final realiza el parse a float.
	};
};
