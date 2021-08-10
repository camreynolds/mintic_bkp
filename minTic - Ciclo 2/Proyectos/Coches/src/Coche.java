public class Coche {
	private String marca;
	private String modelo;
	private String color;
	private String matricula;
	private double precio;
	private Piloto piloto;
	private double DESCUENTO = 2000;
	
	public double getDescuento() {
		return DESCUENTO;
	}
	
	public String getMarca() {
		return marca;
	};
	
	public void setMarca(String marca) {
		this.marca = marca;
	};
	
	public String getModelo() {
		return modelo;
	};
	
	public void setModelo(String modelo) {
		this.modelo = modelo;
	};
	
	public String getColor() {
		return color;
	};
	
	public void setColor(String color) {
		this.color = color;
	};
	
	public String getMatricula() {
		return matricula;
	};
	
	public void setMatricula(String matricula) {
		this.matricula = matricula;
	};
	
	public double getPrecio() {
		return precio;
	};
	
	public void setPrecio(double precio) {
		this.precio = precio;
	};
	
	public Piloto getPiloto() {
		return piloto;
	};
	
	public void setPiloto(Piloto piloto) {
		this.piloto = piloto;
	};
	
	public void arrancar() {};
	public void detenerse() {};
	public void acelerar() {};
	public void frenar() {};
	
};
