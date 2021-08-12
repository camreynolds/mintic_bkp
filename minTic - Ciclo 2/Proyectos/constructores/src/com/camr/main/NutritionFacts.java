package com.camr.main;

public class NutritionFacts {
	private final int servingSize; 		// (mL)required
	private final int servings; 		// (per container) 	required
	private final int calories;			// (per 28 serving)optional
	private final int fat;				// (g/serving)optional
	private final int sodium;			// (mg/serving)optional
	private final int carbohydrate; 	// (g/serving) 	optional

	// CONSTRUCTOR 1.
	public NutritionFacts(int servingSize, int servings) {
		this(servingSize, servings, 0);
	};
	
	// CONSTRUCTOR 2.
	public NutritionFacts(int servingSize, int servings, int calories) {
		this(servingSize, servings, calories, 0);
	};
	
	// CONSTRUCTOR 3.
	public NutritionFacts(int servingSize, int servings, int calories, int fat) {
		this(servingSize, servings, calories, fat, 0);
	};

	// CONSTRUCTOR 4.
	public NutritionFacts(int servingSize, int servings, int calories, int fat, int sodium) {
		this(servingSize, servings, calories, fat, sodium, 0);
	};
	
	// CONSTRUCTOR 5.
	public NutritionFacts(int servingSize, int servings, int calories, int fat, int sodium, int carbohydrate) {
		this.servingSize = servingSize;
		this.servings = servings;
		this.calories = calories;
		this.fat = fat;
		this.sodium = sodium;
		this.carbohydrate = carbohydrate;
	};
};
