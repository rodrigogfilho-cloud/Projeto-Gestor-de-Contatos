CREATE DATABASE IF NOT EXISTS godoy_contatos;

USE godoy_contatos;

CREATE TABLE IF NOT EXISTS tb_usuarios (
 id_usuario INT NOT NULL PRIMARY KEY auto_increment,
 login VARCHAR(255) unique,
 senha VARCHAR(255) );


CREATE TABLE IF NOT EXISTS tb_contatos (
 id_contato INT NOT NULL auto_increment,
 id_usuario INT NOT NULL,
 nome_contato VARCHAR(255),
 telefone VARCHAR(16),
 email VARCHAR(255),
 morada VARCHAR(255),
 favorito BOOLEAN DEFAULT FALSE,
 
 

 PRIMARY KEY (id_contato,id_usuario),
 FOREIGN KEY (id_usuario) REFERENCES tb_usuarios (id_usuario)
);