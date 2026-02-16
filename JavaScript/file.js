const add =(a,b)=>a+b;
const square=x=>x*x;

console.log(add(5,3));
console.log(square(4));

const multiply =(a,b)=>{
    let result =a*b;
    console.log("function body");
    return result;

}
console.log(multiply(3,4));
const SayHello=()=>console.log("hello");
SayHello();

let numbers=[1,2,3,4];
let squares =numbers.map(n=>n*n);
console.log(squares);

let fruits =["Apple","Banana","Mango"];
fruits.forEach(fruit=>console.log(fruit));

const createUser=(name,age)=>({
    name:name,
    age:age
});
console.log(createUser("kishori",5));