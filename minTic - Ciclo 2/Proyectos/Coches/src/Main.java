public class Main {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		
		Coche coche1 = new Coche();
		coche1.setMarca("Seat");
		coche1.setModelo("Leon");
		coche1.setColor("Rojo");
		coche1.setMatricula("123456790");
		coche1.setPrecio(10000);
		
		Coche coche2 = new Coche();
		coche1.setMarca("Ferrari");
		coche1.setModelo("Enzo");
		coche1.setColor("Rojo");
		coche1.setMatricula("555HJKL");
		coche1.setPrecio(55000);
			
		Piloto piloto1 = new Piloto();
		piloto1.name = "Montoya";
		piloto1.age = 35;
		
		coche1.setPiloto(piloto1);
		
		System.out.println(coche1.getPiloto());
		System.out.println(coche1.getDescuento());
		
		double precioRespuesta = digameCualEsElPrecio(coche1);
		System.out.println(precioRespuesta);
		
		Piloto pilotoResultado = digameCualEsElPiloto(coche1);
		System.out.println(pilotoResultado.name);
	};
	
	public static double digameCualEsElPrecio(Coche coche) {
		return coche.getPrecio();
	};
	
	public static Piloto digameCualEsElPiloto(Coche coche) {
		return coche.getPiloto();
	};
	
};
