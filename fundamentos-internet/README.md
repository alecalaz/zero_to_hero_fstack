# Fundamentos de Internet 

## 1. Del Cliente al Servidor

1. Todos nuestros dispositivos tienen, en su tarjeta madre, una tarjeta de red. Esta tarjeta de red nos permite obtener direcciones IP. Esto es importante porque, en redes locales y públicas, los dispositivos saben a dónde dirigirse gracias a las direcciones IP.

2. Nuestro proveedor de servicios es el encargado de otorgarle una dirección IP pública a nuestro router cuando nos realiza la instalación. De manera local (la red de nuestra casa), cada dispositivo que se conecte al router va a tener una IP privada/local. Esto permite que el router sepa cuáles dispositivos tiene conectados y pueda enrutarlos.

3. Nosotros necesitamos IP públicas para comunicarnos con los servicios públicos, en este ejemplo, youtube.com, ya que youtube.com no existe en nuestra red local: existe en internet para que la mayoría de las personas puedan acceder a él.

4. Cuando escribimos www.youtube.com en nuestro navegador, nuestro computador hace un request a un servidor DNS (que también define nuestro proveedor de servicios) para que revise en su tabla y nos indique la dirección IP pública de youtube.com.

5. El servidor DNS nos envía un response que, en español para un usuario, sería: "la dirección IP pública de youtube.com es 4.4.4.4" (ejemplo ficticio).

6. Nuestro computador recibe ese response y seguidamente realiza un request a 4.4.4.4, que sería el servidor de YouTube. YouTube revisa en su base de datos nuestro request con la información (el video, el idioma, etc.).

7. Luego nos devuelve un response con el contenido que deseamos ver y un código de estado: si todo fue exitoso, un 200 OK. El navegador interpreta el HTML, CSS y JS y comienza a descargar el contenido.

8. El servidor de YouTube también nos envía un contenido (HTML, CSS, JS) que luego nuestro navegador descarga para reproducir el video y el contenido.

9. Cuando se realizan los requests desde nuestro navegador hacia youtube.com, se utilizan protocolos como HTTP/HTTPS. Estos protocolos son los que nos indican qué formato debe tener nuestro request (URL, headers, métodos como GET) y también el response (con su código de estado, contenido y headers).

10. HTTPS es la forma segura de utilizar HTTP, ya que funciona con certificados en las páginas públicas que garantizan su legitimidad, y además cifra la información.


## 2. Frontend y Backend en acción

La parte correspondiente al frontend es lo que ve el usuario, el diseño y lo que toca. En el caso de una aplicación de citas médicas, serían el formulario para sacar la cita, los botones para agendar una cita (que envían un request HTTP al backend, y el backend lo procesa) y el diseño de nuestra aplicación.

El backend, en su mayoría, se encarga de ofrecer APIs para facilitar la comunicación con el frontend. Aquí es donde se conectan las acciones de los botones y las validaciones para agendar y confirmar esas citas (que no sean duplicadas, viejas o sin valores).

**Tecnologías de frontend:**
- HTML
- CSS
- JavaScript (el lenguaje universal y estándar para el frontend, ya que es el que entienden los navegadores web)
- React

**Tecnologías de backend:**
- Python
- SQL (MySQL)
- Django

Para comunicarse con el backend, ya que en su mayoría no se encuentran en el mismo lugar sino en máquinas diferentes, el frontend utiliza las APIs que ofrece el backend como medio o contrato para pedirle cosas.

El frontend envía un request HTTP con un método, y el backend devuelve un response con un código de estado, normalmente en formato JSON.

Un ejemplo sería un paciente que llena un formulario para agendar una cita y lo envía: se genera un request HTTP hacia un endpoint de la API, con el contenido del formulario en el body, para comunicarse con el backend. El backend revisa su base de datos y su lógica para confirmar la información, guarda la información en la base de datos y retorna el response con un código de estado 200 OK o 201 Created si fue exitoso. Si el paciente hizo algo erróneo, se devolvería un código 400 Bad Request.
## 3. REST vs SOAP vs GraphQL

| Tipo de API | Formato de datos usado | Nivel de flexibilidad | Dificultad de implementación | Uso actual (Alta / Media / Baja) |
|-------------|------------------------|------------------------|-------------------------------|-----------------------------------|
| REST        | JSON                   | Media (el servidor define cada respuesta) | Baja | Alta |
| SOAP        | XML                    | Baja (contrato y estructura rígidos) | Alta | Baja |
| GraphQL     | JSON                   | Alta (el cliente pide lo que necesita) | Alta | Media |

**¿Cuál es más apropiada para una startup moderna? ¿Por qué?**

La más apropiada es REST. Es el estándar de la industria y lo más fácil para familiarizarse e implementar. Además, usa HTTP, que es lo más utilizado hoy en día, mientras que SOAP y GraphQL agregan complejidad que una startup no necesita al inicio. También existen herramientas muy conocidas en la industria, con mucha documentación, como Postman para trabajar con REST.



## 4. Explorando APIs con Postman

### 4.1 Selección de la API
- **Nombre de la API:** JSONPlaceholder
- **Descripción:** API REST gratuita que permite simular operaciones con los métodos GET, POST, PUT, PATCH y DELETE. Se pueden crear posts y comentarios falsos con el fin de practicar, enseñar o probar.

### 4.2 Configuración en Postman
- **Nombre de la colección:** JSONPlaceholder
- **Solicitudes agregadas:**
  - GET
  - POST
  - PUT

### 4.3 Ejecución y análisis

| Solicitud | Método | Endpoint | Código de estado | Notas |
|-----------|--------|----------|------------------|-------|
| GET comentarios de posts | GET | https://jsonplaceholder.typicode.com/posts/1/comments | 200 OK | Devolvió una lista de comentarios del post 1. |
| Crear post 1 | POST | https://jsonplaceholder.typicode.com/posts | 201 Created | Devolvió el objeto creado con id: 101 y el header Location apuntando a /posts/101. |
| PUT reemplazo atributos | PUT | https://jsonplaceholder.typicode.com/posts/1 | 200 OK | Devolvió el post 1 con los valores reemplazados, pero el cambio no se guarda (simulado). |

Ninguna respuesta incluye el header Authorization ya que la API no utiliza autenticación.

### 4.4 Explicación técnica

#### GET comentarios de posts
- **Método HTTP:** GET
- **Endpoint:** `https://jsonplaceholder.typicode.com/posts/1/comments`
- **Parámetros / body:** El parámetro está en la ruta (/posts/1/comments: el 1 es el id del post). No lleva body.
- **Descripción de la respuesta:** Retorna en formato JSON una lista con los 5 comentarios de ese post en específico. Se muestra el primero como ejemplo:

```json
{
    "postId": 1,
    "id": 1,
    "name": "id labore ex et quam laborum",
    "email": "Eliseo@gardner.biz",
    "body": "laudantium enim quasi est quidem magnam voluptate ipsam eos\ntempora quo necessitatibus\ndolor quam autem quasi\nreiciendis et nam sapiente accusantium"
}
```

#### Crear post 1
- **Método HTTP:** POST
- **Endpoint:** https://jsonplaceholder.typicode.com/posts
- **Parámetros / body:**

```json
{
    "title": "Prueba 1",
    "body": "bar",
    "userId": 1999
}
```

- **Descripción de la respuesta:** Estado 201 Created.

```json
{
    "title": "Prueba 1",
    "body": "bar",
    "userId": 1999,
    "id": 101
}
```

#### PUT reemplazo atributos
- **Método HTTP:** PUT
- **Endpoint:** https://jsonplaceholder.typicode.com/posts/1
- **Parámetros / body:**

```json
{
    "title": "Reemplazando titulo y user id",
    "body": "bar",
    "userId": 2027
}
```

- **Descripción de la respuesta:** Se reemplaza todo por el nuevo body. Respuesta 200 OK.

```json
{
    "title": "Reemplazando titulo y user id",
    "body": "bar",
    "userId": 2027,
    "id": 1
}
```

**¿Qué aprendiste del proceso?**

Durante el proceso logré tener un mejor entendimiento de qué es una API REST. Al inicio solo pensaba que una API comunicaba aplicaciones, sin pensar siquiera en la comunicación entre frontend y backend. Entender los métodos, qué hace un GET o un POST y la diferencia entre PUT y PATCH me da una mejor comprensión de situaciones que veo en el día a día. Ver en la práctica cómo se genera un request, los códigos de estado de la respuesta con los JSON y los resultados fue de gran ayuda para captar cómo puedo utilizar una API REST para hacer pruebas en mis futuras creaciones web.

### 4.5 Reflexión final

Logré entender cómo puedo utilizar APIs gratuitas o, en algunos casos, con autenticación por API key, con el propósito de realizar pruebas con los métodos más utilizados. Asimismo, entendí la importancia de una API en la comunicación entre aplicaciones y cómo esta tecnología es vital en el mundo moderno para conectar todos los servicios que utilizamos.

Postman fue una gran ayuda visual para entender un request y un response de un servidor. Me permitió explorar y probar métodos y ver diferentes errores, tanto del cliente como del servidor. En la coleccion tengo resultados exitosos unicamente, sin embargo, durante las pruebas pude reproducir error 400 como bad request y 404 not found.