import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {mkdtempSync,writeFileSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
const pkg=resolve(process.argv[2]);
const {reviewIntake}=await import(pathToFileURL(join(pkg,'intake.mjs')));
const {offerCoordination,inspectCoordination,respond}=await import(pathToFileURL(join(pkg,'coordination.mjs')));
const root=mkdtempSync(join(tmpdir(),'honeygrit-uwh-'));
const git=(...args)=>execFileSync('git',args,{cwd:root,encoding:'utf8'});
try {
 git('init','--object-format=sha256','-b','fixture');
 git('config','user.name','Synthetic Fixture'); git('config','user.email','fixture@example.invalid');
 writeFileSync(join(root,'label.txt'),'synthetic label\n'); git('add','label.txt'); git('commit','-m','Synthetic fixture');
 const revision=git('rev-parse','HEAD').trim(); assert.match(revision,/^[a-f0-9]{64}$/);
 const status=git('status','--porcelain'); assert.equal(status,'');
 const workspace={root,identity:root+'#fixture',revision,status_digest:createHash('sha256').update(status).digest('hex')};
 const intake={outcome:'Inspect synthetic label',exclusions:['Modify source','Contact providers'],assignee:{kind:'human',id:'fixture-analyst'},accountableHuman:'fixture-owner',authority:{allowed:['inspect-labels'],prohibited:['publish','write-source']},dataClass:'public',resources:{effortMinutes:15,deadline:'none',dependencies:[],reviewerAvailability:'available'},acceptance:{checks:['Report label text'],reviewer:'fixture-reviewer'},escalation:{stopConditions:['Unexpected effect'],contact:'fixture-owner',mayPause:true},concerns:[]};
 const now=Date.now(); const review=reviewIntake(JSON.stringify(intake),{by:'fixture-reviewer',disposition:'clear',authority:'confirmed',scope:'consistent',concerns:'clear',availableMinutes:20,reviewerAvailable:true,evidenceRef:'synthetic:review',reviewedAt:new Date(now).toISOString(),expiresAt:new Date(now+3600000).toISOString()});
 let record=offerCoordination({intake,review,workspace,id:'sha256-fixture',purpose:'0xB'});
 const digest=inspectCoordination(record).assignmentDigest;
 assert.throws(()=>respond(record,'accept',{by:'fixture-analyst',note:'Synthetic wrong digest',evidence:'synthetic:negative',assignmentDigest:'0'.repeat(64)}));
 record=respond(record,'accept',{by:'fixture-analyst',note:'Synthetic acceptance',evidence:'synthetic:accept',assignmentDigest:digest});
 record=respond(record,'resume',{by:'fixture-analyst',note:'Synthetic resume',evidence:'synthetic:resume',assignmentDigest:inspectCoordination(record).assignmentDigest});
 assert.equal(git('rev-parse','HEAD').trim(),revision); assert.equal(git('status','--porcelain'),'');
 console.log(JSON.stringify({revision,objectFormat:'sha256',status:record.packet.status,fixture:'fictional attended coordination',providerContact:false,review:'pending; no real authority established'}));
} finally {rmSync(root,{recursive:true,force:true});}
