

async function loadProducts() {
    const response = await fetch ("http://127.0.0.1:5000/products")
    const productos = await response.json();

    


    const contenedor = document.getElementById ("contenedor-productos")
    productos.forEach(producto =>{
    contenedor.innerHTML += `
         <div class="card">
            <img src="${producto.img}" alt="">
            <h2>${producto.nombre}</h2>
            <p>${producto.precio}</p>
            <button onClick="verDetalle(${producto.id})">comprar</button>
        </div>
        `
})

}
loadProducts()
window.verDetalle = (id)=>{
    window.location.href=`./pages/detalle_producto.html?id=${id}`
}
