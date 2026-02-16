var express =require('express')

var app= express();


app.use(express.json());

let students=[
    {id:1,name:"A",mobileno:8978735498,address:'ABC',age:20},
    {id:2,name:"B",mobileno:7873547890,address:"BCD",age:25}

];

app.post("/students",(req,res)=>{
    const newUser ={
        id:students.length+1,
        name:req.body.name,
        mobileno:req.body.mobileno,
        address:req.body.address,
        age:req.body.age
    };
     students.push(newUser);
     res.send(newUser);
});



app.get("/students/:id",(req,res)=>{
    res.send(students);
});
app.get("/students/all",(req,res)=>{
    res.send(students);
});



app.put("/students/:id",(req,res)=>{
    const user =students.find(u=>u.id==req.params.id);
    if(!user) return res.status(404).send("student is not there");
 user.name =req.body.name;
 user.mobileno=req.body.mobileno;
 user.address=req.body.address;
 user.age =req.body.age;

 res.send(user);




});

app.delete("/students/:id", (req, res) => {
  students= students.filter(u => u.id != req.params.id);
  res.send("User deleted");
});





app.listen(6000,()=>console.log("app listening"));
