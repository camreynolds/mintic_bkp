package com.misiontic.main;

public class Medicine {
	// ATTRIBUTES.
	private int		healing;
	private String	name;
	
	// CONSTRUCTOR.	
	public Medicine(int healing, String name) {
		super();
		this.healing = healing;
		this.name = name;
	};
	
	// GETTERS.
	public int getHealing() {return healing;};
	public String getName() {return name;};
	
	// SETTERS.
	public void setHealing(int healing) {this.healing = healing;};
	public void setName(String name) {this.name = name;};
};