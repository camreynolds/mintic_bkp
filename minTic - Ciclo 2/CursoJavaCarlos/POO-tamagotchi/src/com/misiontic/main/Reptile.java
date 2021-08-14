package com.misiontic.main;

public class Reptile extends Animal {
	
	// ATTRIBUTES.
	private float temperature;
	
	// INHERITED CONSTRUCTOR.
	public Reptile(float weight) {
		super(weight, 100); // this(weight, 100); -> También es válido.
		temperature = 35;
	};
	
	public Reptile(float weight, int happiness) {
		super(weight, happiness);
		temperature = 35;
	};
	// INHERITED METHODS	 TO OVERRIDE
	@Override
	protected void eat(Food food) {
		if(isAwake()) {
			super.eat(food);
			temperature--;
		};
	};

	@Override
	protected void sleep() {
		super.sleep();
		temperature = 35;
	};

	@Override
	protected void workout() {
		if(isAwake()) {
			super.workout();
			temperature++;
		};
	};

	@Override
	protected void play() {
		if(isAwake()) {
			super.play();
			temperature++;
		};
	};
	
	// METHODS.
	private void takeSun() {
		temperature+=2;
	};

	private void getCold() {
		temperature-=2;
	};	
};
