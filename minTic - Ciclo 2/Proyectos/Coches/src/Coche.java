public class Coche {
	// ATTRIBUTES.
	private String marca;
	private String modelo;
	private String color;
	private String matricula;
	private double precio;
	private Piloto piloto;
	private double DESCUENTO = 2000;

	// COSNTRUCTOR.
	public Coche(Piloto piloto) {
		super();
		this.piloto = piloto;
	};
	
	// GETTERS.
	public double getDescuento()	{return DESCUENTO;};
	public String getMarca() 		{return marca;};
	public String getModelo() 		{return modelo;};
	public String getColor() 		{return color;};
	public String getMatricula() 	{return matricula;};
	public double getPrecio() 		{return precio;};
	public Piloto getPiloto() 		{return piloto;};
	
	// SETTERS.
	public void setMarca(String marca)			{this.marca = marca;};
	public void setModelo(String modelo) 		{this.modelo = modelo;};
	public void setColor(String color) 			{this.color = color;};
	public void setMatricula(String matricula)	{this.matricula = matricula;};
	public void setPrecio(double precio) 		{this.precio = precio;};
	public void setPiloto(Piloto piloto) 		{this.piloto = piloto;};
	
	// METHODS.
	public void arrancar() {};
	public void detenerse() {};
	public void acelerar() {};
	public void frenar() {};
	
};
