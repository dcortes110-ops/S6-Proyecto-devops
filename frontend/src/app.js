async function cargar(){
 const r=await fetch('/api/documentos'); const d=await r.json();
 const sel=document.getElementById('filtro');
 const cats=[...new Set(d.documentos.map(x=>x.categoria))];
 sel.innerHTML='<option value="">Todas las categorias</option>'+cats.map(c=>'<option>'+c+'</option>').join('');
 const f=sel.value; const lista=d.documentos.filter(x=>!f||x.categoria===f);
 document.getElementById('resumen').innerHTML='<p><b>Total:</b> '+d.total+' documentos | <b>Fuente:</b> '+d.fuente+'</p>';
 document.getElementById('catalogo').innerHTML=lista.map(x=>'<article class="tarjeta"><h3>'+x.titulo+'</h3><p><b>Categoria:</b> '+x.categoria+' | <b>Version:</b> '+x.version+' | <b>Fecha:</b> '+x.fecha+' | <b>Estado:</b> '+x.estado+'</p><p>'+x.descripcion+'</p></article>').join('');
 try{ const h=await fetch('/api/health'); const hj=await h.json(); document.getElementById('estado').innerHTML='<span class="ok">Servicio OK</span> - '+hj.servicio+' ('+hj.estado+')'; }catch(e){ document.getElementById('estado').textContent='No se pudo consultar el estado.'; }
}
document.getElementById('filtro').addEventListener('change',cargar);
document.getElementById('recargar').addEventListener('click',cargar);
cargar();