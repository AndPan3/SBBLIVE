const { execSync } = require("child_process");

function request(){
    execSync("python3 request.py", {stdio: "inherit"});
}

function update(){
    execSync("python3 update.py", {stdio: "inherit"});
}
request();
update();
setInterval(
    request,30000
)
setInterval(
    update,1000
)