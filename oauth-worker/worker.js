export default {
 async fetch(request, env) {
  const url = new URL(request.url);
  const origin = env.ALLOWED_ORIGIN;
  if (!origin) return new Response("Missing ALLOWED_ORIGIN", {status:500});
  if (url.pathname === "/auth") {
   const state = crypto.randomUUID();
   const redirect = `https://github.com/login/oauth/authorize?client_id=${encodeURIComponent(env.GITHUB_CLIENT_ID)}&redirect_uri=${encodeURIComponent(env.CALLBACK_URL)}&scope=repo,user:email&state=${state}`;
   return new Response(null,{status:302,headers:{
    "Location":redirect,
    "Set-Cookie":`dxm_oauth_state=${state}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=600`
   }});
  }
  if (url.pathname === "/callback") {
   const code=url.searchParams.get("code"), state=url.searchParams.get("state");
   const cookie=request.headers.get("Cookie")||"";
   const match=cookie.match(/(?:^|; )dxm_oauth_state=([^;]+)/);
   if(!code || !state || !match || match[1]!==state) return new Response("OAuth state validation failed",{status:400});
   const tokenRes=await fetch("https://github.com/login/oauth/access_token",{
    method:"POST",headers:{"Accept":"application/json","Content-Type":"application/json"},
    body:JSON.stringify({client_id:env.GITHUB_CLIENT_ID,client_secret:env.GITHUB_CLIENT_SECRET,code})
   });
   const tokenData=await tokenRes.json();
   if(!tokenData.access_token) return new Response("GitHub authorization failed",{status:401});
   const payload=JSON.stringify({token:tokenData.access_token,provider:"github"});
   const safePayload=JSON.stringify(payload);
   const page=`<!doctype html><meta charset="utf-8"><title>Đang kết nối…</title><script>
    (function(){var msg="authorization:github:success:"+${safePayload};
    if(window.opener){window.opener.postMessage(msg,${JSON.stringify(origin)});window.close();}
    else{document.body.innerText="Đã xác thực. Hãy quay lại cửa sổ quản trị Điềm Xá Media.";}})();
   </script>`;
   return new Response(page,{headers:{"Content-Type":"text/html; charset=utf-8","Cache-Control":"no-store","Set-Cookie":"dxm_oauth_state=; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=0"}});
  }
  return new Response("Not found",{status:404});
 }
};