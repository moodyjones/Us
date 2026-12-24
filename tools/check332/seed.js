var K="us-tasks-rewards-v1", s=JSON.parse(localStorage.getItem(K)||"{}"), now=Date.now(), d=new Date();
function iso(x){ return x.getFullYear()+"-"+String(x.getMonth()+1).padStart(2,"0")+"-"+String(x.getDate()).padStart(2,"0"); }
function plus(n){ var x=new Date(d); x.setDate(x.getDate()+n); return iso(x); }
var t0=iso(d), mk=t0.slice(0,7);
function T(id,title,who,diff,list,o){ var t={id:id,title:title,assignedTo:who,difficulty:diff,status:"open",createdMonth:mk,completedBy:null,completedAt:null,repeat:"none",lastCompletedAt:null,listId:list,link:null,unitPrice:0,currency:"USD",quantity:1,alternatives:[],addedBy:"p1",createdAt:now-864e5*10}; for(var k in (o||{})) t[k]=o[k]; return t; }
s.people=[{id:"p1",name:"Moody"},{id:"p2",name:"Rae"}]; s.currentUser="p1";
var first = STATE==="day3" ? -2 : (STATE==="day2y"||STATE==="day2half") ? -1 : 0;
s.tasks=[ T("t1","Submit claim for subwoofer","both","medium","list-todo",{dueDate:plus(-8)}),
  T("t2","Send the lease renewal","p1","medium","list-todo",{dueDate:plus(-1)}),
  T("t3","Book the vet","p1","easy","list-todo",{dueDate:t0}),
  T("t4","Pick up dry cleaning","p2","easy","list-todo",{dueDate:t0}),
  T("t5","Call the plumber about the sink","both","hard","list-todo"),
  T("t9","Omakase at the counter","both","medium","list-exp") ];
if(STATE==="long"){ s.tasks[0].title="Call the insurance company about the subwoofer claim and send them the receipts and photos from the move"; s.tasks[0].dueDate=plus(-1); }
if(STATE==="short"){ s.tasks[0].title="Book the vet"; s.tasks[0].dueDate=t0; s.tasks[0].assignedTo="p1"; }
if(["normal","empty","half"].indexOf(STATE)<0) s.tasks.push(T("trip1","Puerto Vallarta","both","hard","list-trips",{tripStart:plus(first),tripEnd:plus(first+4),tripLive:{v:true,day:plus(first),by:"p1",at:new Date(now-6e7).toISOString()}}));
s.tripPhotos={};
function at(h,m){ var x=new Date(d); x.setHours(h,m,0,0); return x.toISOString(); }
if(STATE==="day1"||STATE==="day3"||STATE==="long"||STATE==="short"){ s.tripPhotos[t0]={photo:P.am,by:"p1",at:at(10,42),tripId:"trip1"}; s.tripPhotos[t0+"~pm"]={photo:P.pm,by:"p2",at:at(21,15),tripId:"trip1"}; }
if(STATE==="day1am"){ s.tripPhotos[t0]={photo:P.am,by:"p1",at:at(10,42),tripId:"trip1"}; }
if(STATE==="day3"){ s.tripPhotos[plus(-2)]={photo:P.d0a,by:"p1",at:at(9,0),tripId:"trip1"}; s.tripPhotos[plus(-2)+"~pm"]={photo:P.d0p,by:"p2",at:at(20,0),tripId:"trip1"}; s.tripPhotos[plus(-1)+"~pm"]={photo:P.d0p,by:"p1",at:at(20,0),tripId:"trip1"}; }
if(STATE==="day2y"||STATE==="day2half"){ s.tripPhotos[plus(-1)]={photo:P.am,by:"p1",at:at(10,42),tripId:"trip1"}; s.tripPhotos[plus(-1)+"~pm"]={photo:P.pm,by:"p2",at:at(21,15),tripId:"trip1"}; }
if(STATE==="day2half"){ s.tripPhotos[t0]={photo:P.d0a,by:"p2",at:at(9,5),tripId:"trip1"}; }
if(STATE==="empty"){ s.dailyPhotos={}; }
if(STATE==="half"){ s.dailyPhotos={p1:{date:t0,photo:P.pm,at:at(10,42)}}; }
if(STATE==="normal"){ s.dailyPhotos={p1:{date:t0,photo:P.am,at:at(10,42)},p2:{date:t0,photo:P.pm,at:at(21,15)}}; }
s.points=s.points||{}; s.points.p1={personal:340,thoughtful:120,totalCompleted:41,spinsAvailable:0,spinsUsedTowardNext:0}; s.points.p2={personal:410,thoughtful:90,totalCompleted:47,spinsAvailable:0,spinsUsedTowardNext:0};
localStorage.setItem(K,JSON.stringify(s));
localStorage.setItem("us-o5-v1","done"); localStorage.setItem("us-tour-done-v1","1"); localStorage.setItem("us-device-owner-v1","p1");
localStorage.setItem("us-w2-wn-v1","999"); localStorage.setItem("us-mode-v1",mode); localStorage.setItem("us-w2-open-v1","0"); localStorage.setItem("us-b325-seen","1");
return {today:t0, keys:Object.keys(localStorage).length};
