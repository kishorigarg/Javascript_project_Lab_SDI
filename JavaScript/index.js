var express =require('express')

var app= express();

app.get('/',function(req,res){
    res.send("HElooo");
});

app.get('/time',function(req,res){

    var time =new Date().toLocaleTimeString();
    res.send(`Time is :${time}`);

});
app.get('/date',function(req,res){
    var date=new Date().toLocaleDateString();
    res.send(`Date is :${date}`)
})


app.get('/wishes/:name', function(req,res){
    var name=req.params.name;
    res.send(`NAME :${name}`);
})

app.get('/square/:n', function(req,res){
    var n=req.params.n;
    res.send(` square of :${n*n}`);
})

app.get('/addition/:a/:b', function(req,res){
    var a=Number(req.params.a);
     var b=Number(req.params.b);
     c=a+b;
    res.send(` Addition of :${c}`);
})


app.listen(6000,()=>console.log("app listening"));



