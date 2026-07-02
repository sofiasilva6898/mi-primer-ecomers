const params = new URLSearchParams(window.location.search)
const id = Number (params.get("id"))
const contenedor = document.getElementById("detalle")

async function loadProducts() {
  const response = await fetch ("http://127.0.0.1:5000/products")
  const productos = await response.json();
  const producto = productos.find(p=>p.id===id)
  
contenedor.innerHTML = 
`
<div class="detail-conteiner">
  <img class="detail-img" src=${producto.img} alt="">
   <div class="detail-info">
       <h1 class="detail-h1">${producto.nombre}</h1>
       <h2 class="detail-h2">$ ${producto.precio}</h2>
       <p class="detail-p">Stock: ${producto.stock}</p>
       </div>
       
       </div>
       <p class="detail-p">Descripcion: ${producto.descripcion}</p>
`
}
loadProducts()