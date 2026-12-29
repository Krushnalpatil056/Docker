var express = require('express');
var app = express();

app.set('view engine', 'ejs');

const port = "localhost:3000";

const fetch = (...args) => 
    import('node-fetch').then(({default: fetch}) => fetch(...args));

app.get('/', async function(params) {
    const options = {
        method: 'GET'
    };

    fetch(url, options)
        .then(res => res.json())
        .then(json => console.log(json))
        .catch(err => console.error('error:' + err));
    try {
        let response = await fetch(url, options);
        response = await response.json();
        res.render('index', response)
    } catch (err) {
        console.log(err);
        res.status(500).json({msg: "Internal Server Error"});
    }
});

app.listen(3000, function() {
    console.log(`Server is running on ${port}`);
});