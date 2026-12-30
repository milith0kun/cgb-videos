// Fondos tecnológicos deterministas: circuito, hexágonos, red, HUD y rejilla. Uso: tec(tl,"#id",{tipos,linea,luz,semilla},desde,hasta)
function tec(tl,sel,o,t0,t1){
  var el=document.querySelector(sel),NS="http://www.w3.org/2000/svg",sem=o.semilla||7,d=t1-t0;
  function r(){sem=(sem*16807)%2147483647;return sem/2147483647}
  function n(tag,a,p){var e=document.createElementNS(NS,tag);for(var k in a)e.setAttribute(k,a[k]);(p||svg).appendChild(e);return e}
  var svg=document.createElementNS(NS,"svg");svg.setAttribute("viewBox","0 0 1080 1920");svg.style.cssText="position:absolute;inset:0;width:1080px;height:1920px";el.appendChild(svg);
  var L=o.linea,Z=o.luz,op=o.op||.5;
  o.tipos.forEach(function(tp){
    var g=n("g",{fill:"none","stroke-linecap":"round","stroke-linejoin":"round"});
    if(tp==="circuito"){
      for(var i=0;i<22;i++){
        var izq=i%2===0,x=izq?-10:1090,s=izq?1:-1,y=40+i*86+r()*30,a=60+r()*130,b=40+r()*90,c=30+r()*110,v=r()>.5?1:-1,ko=y<1400?.42:1;a*=ko;b*=ko;c*=ko;
        var X=x+s*(a+b+c),Y=y+v*b,p="M"+x+" "+y+"h"+s*a+"l"+s*b+" "+v*b+"h"+s*c;
        n("path",{d:p,stroke:L,"stroke-width":4,opacity:op},g);n("circle",{cx:X+s*11,cy:Y,r:10,stroke:L,"stroke-width":4,opacity:op},g);
        var len=a+b*1.4142+c,q=n("path",{d:p,stroke:Z,"stroke-width":7,"stroke-dasharray":"46 "+(len+60),"stroke-dashoffset":46},g),vel=1.1+r()*.9,ini=t0+r()*1.2;
        tl.fromTo(q,{strokeDashoffset:46},{strokeDashoffset:-len-10,duration:vel,ease:"none",repeat:Math.max(0,Math.floor((t1-ini)/vel)-1),immediateRender:false},ini);
      }
    }
    if(tp==="hex"){
      var R=74,w=R*1.732;
      for(var f=0;f<19;f++)for(var k=-1;k<10;k++){
        var cx=k*w+(f%2?w/2:0),cy=f*R*1.5,borde=Math.abs(cx-540)/540,pie=cy>1380?1:0;if(r()>.18+borde*.62+pie*.35)continue;
        var pts=[];for(var j=0;j<6;j++){var an=Math.PI/180*(60*j-30);pts.push((cx+(R-6)*Math.cos(an)).toFixed(1)+","+(cy+(R-6)*Math.sin(an)).toFixed(1))}
        n("polygon",{points:pts.join(" "),stroke:L,"stroke-width":3,opacity:op*.8},g);
        if(r()>.72){var h=n("polygon",{points:pts.join(" "),fill:Z,opacity:0},g),dur=.7+r()*.7,ti=t0+r()*1.5;tl.fromTo(h,{opacity:0},{opacity:.34,duration:dur,yoyo:true,ease:"sine.inOut",repeat:Math.max(1,Math.floor((t1-ti)/dur)-1),immediateRender:false},ti)}
      }
    }
    if(tp==="red"){
      var P=[];for(var u=0;u<46;u++){var px=r()*1080,py=r()*1920;if(px>210&&px<870&&py>140&&py<1360)px=px<540?px*.3:1080-(1080-px)*.3;P.push([px,py])}
      P.forEach(function(A,i1){P.forEach(function(B,i2){var D=Math.hypot(A[0]-B[0],A[1]-B[1]);if(i2>i1&&D<235)n("path",{d:"M"+A+"L"+B,stroke:L,"stroke-width":3,opacity:op*(1-D/300)},g)})});
      P.forEach(function(A,i1){var c1=n("circle",{cx:A[0],cy:A[1],r:i1%4?7:12,fill:i1%4?L:Z,opacity:Math.min(1,op*1.5)},g);if(i1%4===0){var dd=.6+r()*.5;tl.fromTo(c1,{attr:{r:8}},{attr:{r:17},duration:dd,yoyo:true,ease:"sine.inOut",repeat:Math.max(1,Math.floor(d/dd)-1),immediateRender:false},t0)}});
      tl.fromTo(g,{y:-24},{y:24,duration:d,ease:"none",immediateRender:false},t0);
    }
    if(tp==="hud"){
      var C=o.hud||[540,1560];
      [[250,"10 26",5,1],[330,"150 60",7,-1],[410,"4 18",14,1],[500,"340 120",4,-1]].forEach(function(z){var c2=n("circle",{cx:C[0],cy:C[1],r:z[0],stroke:z[3]>0?L:Z,"stroke-width":z[2],"stroke-dasharray":z[1],opacity:op},g);tl.fromTo(c2,{rotation:0,svgOrigin:C.join(" ")},{rotation:z[3]*18*d,duration:d,ease:"none",immediateRender:false},t0)});
    }
    if(tp==="rejilla"){
      var H=o.horizonte||1390,m2=n("g",{},g);for(var x3=-14;x3<=14;x3++)n("path",{d:"M"+(540+x3*46)+" "+H+"L"+(540+x3*250)+" 1920",stroke:L,"stroke-width":3,opacity:op},m2);
      for(var q3=0;q3<9;q3++){var li=n("path",{d:"M0 0H1080",stroke:L,"stroke-width":3,opacity:op},m2);(function(li,q3){var ob={p:0};function pon(){var z=((q3+ob.p)%9)/9;li.setAttribute("transform","translate(0 "+(H+(1920-H)*z*z).toFixed(1)+")")}pon();tl.fromTo(ob,{p:0},{p:d*1.5,duration:d,ease:"none",onUpdate:pon,immediateRender:false},t0)})(li,q3)}
      n("path",{d:"M0 "+H+"H1080",stroke:Z,"stroke-width":5,opacity:.9},m2);
    }
    if(tp==="bits"){
      for(var c4=0;c4<16;c4++){var lado=c4<8?14+c4*26:1066-(c4-8)*26-14,col=n("g",{},g),fa=c4%8;for(var b4=0;b4<44;b4++)if(r()>.42+fa*.05)n("rect",{x:lado,y:b4*48-200,width:15,height:r()>.6?34:15,rx:4,fill:r()>.8?Z:L,opacity:op*(1-fa*.1)},col);tl.fromTo(col,{y:0},{y:(c4%2?1:-1)*(60+r()*110),duration:d,ease:"none",immediateRender:false},t0)}
    }
  });
}
// Escena final de certificados (modelo de la ficha oficial)
function certificados(tl,T,D){
  gsap.set("#zl,#z1t,#z2t,#z3t,#z4t,#z5t,#ce1,#ce2,#ce3,#ce4,#ce5",{opacity:0});gsap.set("#bri",{x:-500});tl.set("#cz",{opacity:1},T);tl.fromTo("#cz",{clipPath:"polygon(0% 100%,100% 100%,100% 100%,0% 100%)"},{clipPath:"polygon(0% 0%,100% 0%,100% 100%,0% 100%)",duration:.5,ease:"power3.inOut",immediateRender:false},T);
  tl.fromTo("#zl,#z1t",{opacity:0,y:50},{opacity:1,y:0,duration:.35,ease:"power3.out",stagger:.08,immediateRender:false},T+.3);
  tl.fromTo("#z2t",{opacity:0,scale:1.6},{opacity:1,scale:1,duration:.28,ease:"power4.out",immediateRender:false},T+.55);
  [["#ce4",-225,-70,-17,.62],["#ce5",225,-70,17,.62],["#ce2",-130,-42,-8,.72],["#ce3",130,-42,8,.72],["#ce1",0,62,0,.84]].forEach(function(c,i){
    tl.fromTo(c[0],{opacity:0,x:0,y:900,rotation:0,scale:.4,rotationY:i===4?-70:0,transformPerspective:1600},{opacity:1,x:c[1],y:c[2],rotation:c[3],scale:c[4],rotationY:0,duration:.6,ease:"back.out(1.25)",immediateRender:false},T+.6+i*.1)});
  tl.fromTo("#bri",{x:-500},{x:1100,duration:.8,ease:"power2.inOut",immediateRender:false},T+1.7);
  tl.fromTo("#abn",{scale:1},{scale:1.035,duration:D-T-1.4,ease:"none",immediateRender:false},T+1.4);
  tl.fromTo("#z3t,#z4t,#z5t",{opacity:0,y:50},{opacity:1,y:0,duration:.32,ease:"back.out(1.6)",stagger:.22,immediateRender:false},T+1.6);
  tl.fromTo("#z5t",{scale:1},{keyframes:[{scale:1.06},{scale:1}],duration:.5,immediateRender:false},T+3.2);
}
