Siempre que tenemos o trabajamos con aplicaciones web, simepre necesitamos guardar distintos datos en manera persistente.

Tipos de bases de datos
Relacionales(SQL): guardan los datos en formatos de bajo nivel como bytes y abstraen su acceso por medio del lenguaje SQL

No Relacionales(NoSQL): guardan los datos en archivos, normalment en json, no utilizan lenguaje SQL.

Lo mejor, en la mayoria de los casos, es utilizar bases de datos relacionales
-> mas rapidas
-> mejor estructura y consistencia
-> estandar de la industria.

Bases de datos relacionales, se relacionan en tablas con distintos tipos de informacion relacionada.

Se almacenan en tablas que se relacionan entre si

Las tablas, son filas y columnas.
Columnas -> representan un tipo de dato individual
Filas -> representna un registro
Por ejemplo:

- Podemos tener una `tabla` de Persons con `columnas` de First Name, Last Name y Social Security Number.
    

- Todas los `filas` de esa `tabla` tendrán First Names, Last Names y Social Security Numbers específicos.
    

Persons

|First Name|Last Name|Social Security Number|
|---|---|---|
|Daenerys|Targaryen|101230456|
|John|Snow|201230456|

Primary Keys
Todas las tablas deben tener una columna con valores únicos que identifiquen cada registro
Estas columnas las categorizamos Primary Key

la mejor practica es usar una columna con el nombre de ID que se llene con integers

Persons

|ID|First Name|Last Name|Social Security Number|
|---|---|---|---|
|1|Daenerys|Targaryen|101230456|
|2|John|Snow|201230456|

- Generalmente las `PKs` no solo son únicas, sino que los motores de bases de datos se encargan de asignarlas automáticamente.

No pueden haber primary keys iguales.


Foreign Keys.
la parte mas importantes de bases de datos relacionales son las relaciones.
Cuando tenemos dos tablas que se relacionan, necesitamos foreign keys para referenciar otras tablas.

Foreing key hace referencia al PK
Standard -> id
Owner ID

Una tabla puede tener n cantidad que relacionen a otras tablas.
en las filas de la columna del FK puede hacer referencia a los mismo PK de otra tabla, no tienen que ser unicos. (one to many)

Por ejemplo, podemos agregar otra tabla de clínicas veterinarias y hacer que la de mascotas la referencie también:

Owners

|ID|First Name|Last Name|Social Security Number|
|---|---|---|---|
|1|Daenerys|Targaryen|101230456|
|2|John|Snow|201230456|

Vet Clinics

|ID|Name|Creation Year|
|---|---|---|
|1|Dr Blaz|1972|
|2|El Granero|2010|

Pets

|ID|Name|Species|Owner ID|Vet Clinic ID|
|---|---|---|---|---|
|1|Eros|Perro|1|1|
|2|Oreo|Perro|2|1|
|3|Luna|Gato|2|2|

Tipos de relaciones
One to One
One to many
Many to many-> necesitamos crear una tabla extra para las relaciones, una intermediaria para manejar las combinaciones de foreign keys hacia los primary keys que pueda haber
