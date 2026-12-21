import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,staticFile,useCurrentFrame,interpolate} from 'remotion';
const Social=({brand,title,subtitle,cta,mascot})=>{
 const frame=useCurrentFrame(); const th=brand==='tophost';
 const opacity=interpolate(frame,[0,15],[0,1],{extrapolateRight:'clamp'});
 return <AbsoluteFill style={{background:th?'#FFD500':'#142C46',color:th?'#17283B':'white',fontFamily:'Arial',padding:70,justifyContent:'center',alignItems:'center',textAlign:'center'}}>
 <div style={{background:'white',padding:30,borderRadius:20,position:'absolute',top:80,left:70,right:70}}><Img src={staticFile('logo-'+brand+'.webp')} style={{width: '100%',height:140,objectFit:'contain'}}/></div>
 <div style={{opacity,fontSize:76,fontWeight:800}}>{title}</div>
 <div style={{fontSize:42,marginTop:30}}>{subtitle}</div>
 {th&&mascot&&<Img src={staticFile('mascot.webp')} style={{width:500,height:500,objectFit:'contain',marginTop:30}}/>}
 <div style={{position:'absolute',bottom:200,fontSize:42,fontWeight:700}}>{cta}</div>
 </AbsoluteFill>;
};
registerRoot(()=> <Composition id="Social" component={Social} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{brand:'misterdomain',title:'Più progetti, un solo server',subtitle:'Hosting e gestione Plesk',cta:'misterdomain.eu',mascot:false}}/>);
