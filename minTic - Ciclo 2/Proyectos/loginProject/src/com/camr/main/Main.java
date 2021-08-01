package com.camr.main;

import java.util.Scanner;

import java.io.*;

public class Main {

	public static void main(String[] args) throws Exception{
		// TODO Auto-generated method stub
		
		// Lectura de datos utilizando la clase Scanner.
		Scanner lector_1 = new Scanner(System.in);
		
		// Solicitud de datos de e-mail.
		System.out.print("Ingrese su e-mail: ");
		String email_1 = lector_1.nextLine();
		
		// Solicitud de datos de contraseña.
		System.out.print("Ingrese su contraseña: ");
		String password_1 = lector_1.nextLine();
		
		// Salto de linea.
		System.out.println();
		
		// Lectura de datos utilizando la clase BuferedReader.
		BufferedReader lector_2 = new BufferedReader(new InputStreamReader(System.in));
		
		// Solicitud de datos de e-mail.
		System.out.print("Escriba su e-mail: ");
		String email_2 = lector_2.readLine();
		
		// Solicitud de datos de contraseña.
		System.out.print("Escriba su contraseña: ");
		String password_2 = lector_2.readLine();
	}
}