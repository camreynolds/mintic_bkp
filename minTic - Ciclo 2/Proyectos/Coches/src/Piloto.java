public class Piloto {
	// ATTRIBUTES.
	private String name;
	private int age;
	
	// CONSTRUCTOR.
	public Piloto(String name, int age) {
		super();
		this.name = name;
		this.age = age;
	};
	
	// SETTERS.
	public void setName(String name)	{ this.name = name;};
	public void setAge(int age)			{this.age = age;};
	
	// GETTERS.
	public String getName()		{return name;};
	public int getAge()			{return age;};
	
};