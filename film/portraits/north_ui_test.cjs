const fs = require('node:fs');
const assert = require('node:assert/strict');
const text = fs.readFileSync(process.argv[2],'utf8');
const js = text.split('<script>')[1].split('</script>')[0];
function element(){
 return {children:[],setAttribute(k,v){this[k]=v},append(...children){this.children.push(...children)},addEventListener(){},click(){this.onclick()},showModal(){this.open=true},close(){this.open=false},classList:{toggle(){}}};
}
const elements=new Map();
const document={body:element(),createElement:element,addEventListener(){},querySelector(s){if(!elements.has(s))elements.set(s,element());return elements.get(s)},querySelectorAll(s){return this.querySelector('nav').children}};
const code = js+ `
assert.equal(shots.length,15);
assert.equal(q('nav').children.length,15);
assert.equal(at,0);
q('#prev').click();assert.equal(at,14);
q('#next').click();assert.equal(at,0);
q('nav').children[9].click();assert.equal(q('#image').src,shots[9].src);
q('#concept').click();assert.equal(q('#ref').src,concept);
q('#previous').click();assert.equal(q('#ref').src,shots[2].src);
q('#previous').click();assert.equal(refType,'');
q('#image').click();assert(q('dialog').open);
q('dialog').click();assert(!q('dialog').open);
for (const im of [concept,...shots.map(s=>s.src)])assert(im.startsWith('data:image/png;base64,iVBOR'));
console.log('Verified embedded content, gallery selection, comparison modes and zoom events');
`;
require('node:vm').runInNewContext(code,{document,console,assert},{timeout:3000});
