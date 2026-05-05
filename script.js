const API = "http://127.0.0.1:9000/final_output";

async function loadData(){

    const res = await fetch(API);
    const json = await res.json();
    const data = json.DATA;

    document.getElementById("totalAlerts").innerText = data.length;

    let high = data.filter(d => d.risk_level==="HIGH").length;
    document.getElementById("highRisk").innerText = high;

    let clients = [...new Set(data.map(d=>d.client))];
    document.getElementById("clientsActive").innerText = clients.length;

    renderClients(data);
    renderAlerts(data);
}

function renderClients(data){

    let container = document.getElementById("clients");
    container.innerHTML = "";

    let grouped = {};

    data.forEach(d=>{
        if(!grouped[d.client]) grouped[d.client]=[];
        grouped[d.client].push(d);
    });

    Object.keys(grouped).forEach(client=>{

        let items = grouped[client];
        let avgRisk = (items.reduce((a,b)=>a+b.risk,0)/items.length).toFixed(2);

        let modalityCount = {};
        items.forEach(i=>{
            modalityCount[i.modality]=(modalityCount[i.modality]||0)+1;
        });

        let dominant = Object.keys(modalityCount).sort((a,b)=>modalityCount[b]-modalityCount[a])[0];

        let action="Monitoring";

        if(dominant==="sms") action="🚫 SMS Sender Blocked";
        if(dominant==="email") action="📧 Email Quarantined";
        if(dominant==="url") action="🌐 URL Access Blocked";
        if(dominant==="voice") action="📞 Voice Scam Flagged";
        if(dominant==="qr") action="🔳 QR Access Denied";

        container.innerHTML += `
            <div class="clientBox">
                <h3>${client.toUpperCase()}</h3>
                Avg Risk: ${avgRisk}<br>
                Dominant Threat: ${dominant.toUpperCase()}<br>
                Action: ${action}
            </div>
        `;
    });
}

function renderAlerts(data){

    let container = document.getElementById("alerts");
    container.innerHTML="";

    data.slice(-10).reverse().forEach(a=>{
        container.innerHTML+=`
            <div class="alert">
                Client: ${a.client} |
                Modality: ${a.modality} |
                Risk: ${a.risk}
            </div>
        `;
    });
}

setInterval(loadData,3000);
loadData();
