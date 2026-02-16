var express =require('express')

var app= express();


app.use(express.json());

let users =[
    {
        id:1,name:"Ali", age:25
    },
     {
        id:2,name:"mali", age:26
    }
];


app.post("/users",(req,res)=>{
    const newUser ={
        id:users.length+1,
        name:req.body.name,
        age:req.body.age
    };
     users.push(newUser);
     res.send(newUser);
});



app.get("/users/:id",(req,res)=>{
    res.send(users);
});
app.get("/users/all",(req,res)=>{
    res.send(users);
});



app.put("/users/:id",(req,res)=>{
    const user =users.find(u=>u.id==req.params.id);
    if(!user) return res.status(404).send("student is not there");
 user.name =req.body.name;
 user.age =req.body.age;
 res.send(user);




});

app.delete("/users/:id", (req, res) => {
  users = users.filter(u => u.id != req.params.id);
  res.send("User deleted");
});





app.listen(6000,()=>console.log("app listening"));