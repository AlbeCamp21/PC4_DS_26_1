const express = require('express');
const path = require('path');
const app = express();

app.use(express.static('public'));

app.get('/datos', function(req, res) {
    res.sendFile(path.join(__dirname, 'public', 'datos.html'));
});

// Iniciar el servidor
app.listen(3000, function() {
    // raiz
    console.log("Servidor en: http://localhost:3000");
    // datos
    console.log("Datos en: http://localhost:3000/datos");
});