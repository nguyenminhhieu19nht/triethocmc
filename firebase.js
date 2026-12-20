/* Optional Firebase adapter. Local learning works without this module. */
const FirebaseSync=(()=>{
  let app,db,auth;
  const enabled=()=>Boolean(window.FIREBASE_SYNC_ENABLED&&window.FIREBASE_CONFIG?.projectId);
  async function connect(){if(!enabled())return {connected:false,reason:'Chưa cấu hình Firebase Web App.'};try{const [{initializeApp,getApps},{getFirestore,doc,setDoc,getDoc},{getAuth,signInAnonymously,onAuthStateChanged}]=await Promise.all([import('https://www.gstatic.com/firebasejs/11.10.0/firebase-app.js'),import('https://www.gstatic.com/firebasejs/11.10.0/firebase-firestore.js'),import('https://www.gstatic.com/firebasejs/11.10.0/firebase-auth.js')]);app=getApps()[0]||initializeApp(window.FIREBASE_CONFIG);db=getFirestore(app);auth=getAuth(app);if(!auth.currentUser)await signInAnonymously(auth);return {connected:true,doc,setDoc,getDoc,onAuthStateChanged}}catch(error){return {connected:false,reason:error.message}}}
  async function push(userKey,payload){const c=await connect();if(!c.connected)return c;try{const safe={schemaVersion:1,updatedAt:new Date().toISOString(),progress:payload};await c.setDoc(c.doc(db,'learnerSync',userKey),safe,{merge:false});return {connected:true}}catch(error){return {connected:false,reason:error.message}}}
  async function pull(userKey){const c=await connect();if(!c.connected)return c;try{const snap=await c.getDoc(c.doc(db,'learnerSync',userKey));return {connected:true,data:snap.exists()?snap.data().progress:null}}catch(error){return {connected:false,reason:error.message}}}
  return {enabled,connect,push,pull};
})();
