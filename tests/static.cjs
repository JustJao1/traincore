const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');const h=fs.readFileSync('index.html','utf8'),s=fs.readFileSync('assets/app.js','utf8');new vm.Script(s);new vm.Script(fs.readFileSync('api/forma-chat.js','utf8'));const e=JSON.parse(s.match(/const E=(\[[\s\S]*?\]),K=/)[1]),m=JSON.parse(s.match(/const referenceMedia=(\{[^\n]*\});/)[1]);assert.equal(e.length,55);assert.equal(Object.keys(m).length,55);assert.ok(e.every(x=>m[x.id]));for(const x of ['forma-v2-local','FORMA1','/api/forma-chat','sessionFocus','function start(','function restoreBackup','function saveMedia'])assert.ok(s.includes(x),x);for(const x of ['/assets/base.css','/assets/traincore.css','/assets/app.js','/favicon.svg','/manifest.webmanifest'])assert.ok(h.includes(x)&&fs.existsSync(x.slice(1)),x);console.log('Static checks passed');

/* Ordered progression with existing check records; never silently skip pending work. */
const nextSource=s.slice(s.indexOf('function nextGuidedStep('),s.indexOf('function guideContext('));
const next=vm.runInNewContext(nextSource+';nextGuidedStep');
const day={ex:[{sets:2,warm:1},{sets:1,warm:0}],cardio:'10 min leves'};
const checks=new Set(),has=(i,j)=>checks.has(i+':'+j);
const expect=(kind,i,j)=>{const got=next(day,has);assert.equal(got.kind,kind);assert.equal(got.i,i);assert.equal(got.j,j)};
expect('warm');checks.add('warm:0');expect('prep',0);checks.add('prep-0:0');expect('set',0,0);checks.add('0:0');expect('set',0,1);checks.add('0:1');expect('exercise',0);checks.add('exercise-0:0');expect('set',1,0);checks.add('1:0');expect('exercise',1);checks.add('exercise-1:0');expect('cardio');checks.add('cardio:0');expect('finish');
checks.delete('0:0');expect('set',0,0);
assert.equal(next({ex:[],cardio:'Sem cardio'},()=>true).kind,'finish');
assert.equal(next({ex:[{sets:2,warm:0}],cardio:''},(i,j)=>i==='warm'||j===0).j,1);
console.log('Guided session sequence and resume checks passed');
