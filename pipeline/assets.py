# -*- coding: utf-8 -*-
"""The stylesheet and the script, written out as two files the pages share.

Kept out of build_site.py so the page builders stay readable.
"""

CSS = r"""
/* Toy City — the city plan.
   One family, Archivo, with its width axis doing the work a second family
   usually does: 125 for signage, 112 for labels, 100 for reading. Eight
   district colours, each fixed to one district for the life of the site.
   One action colour, the logo yellow. Flat grounds, 1px rules, square frames,
   because every photograph in this catalogue is square with the toy floating
   in the middle of it. */
*,*::before,*::after{box-sizing:border-box}
[hidden]{display:none!important}
:root{
  --blue:#185490; --blue-deep:#0E3257; --yellow:#E4B418; --yellow-deep:#C79A0B;
  --ink:#16222E; --ink-2:#55687A; --line:#DEE4EA; --paper:#fff; --wash:#F5F8FA;
  --band:clamp(3rem,5.5vw,6.5rem);
  --gut:clamp(18px,4vw,56px);
  --ease:cubic-bezier(.22,1,.36,1);
}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:Archivo,system-ui,-apple-system,"Segoe UI",sans-serif;
  font-variation-settings:"wdth" 100;
  font-size:clamp(15px,.55vw + 13px,17px);line-height:1.55;
  -webkit-font-smoothing:antialiased}
img{max-inline-size:100%;block-size:auto;display:block}
a{color:inherit}
button{font:inherit;color:inherit}
.wrap{inline-size:min(1320px,100%);margin-inline:auto;
  padding-inline:max(var(--gut),env(safe-area-inset-left,0px))}
.skip{position:absolute;inset-block-start:-100px;inset-inline-start:8px;z-index:99;
  background:var(--yellow);color:var(--ink);padding:10px 16px;font-weight:600}
.skip:focus{inset-block-start:8px}
:focus-visible{outline:3px solid var(--yellow);outline-offset:3px}
.sign{font-variation-settings:"wdth" 125;font-weight:700;line-height:1.02;
  letter-spacing:-.015em;text-wrap:balance;margin:0}
.sr{position:absolute;inline-size:1px;block-size:1px;overflow:hidden;
  clip-path:inset(50%);white-space:nowrap}

/* ── masthead ───────────────────────────────────────────────────────────── */
.bar{position:sticky;inset-block-start:0;z-index:40;background:var(--blue-deep);
  color:#fff;padding-block:10px;
  padding-block-start:calc(10px + env(safe-area-inset-top,0px))}
.bar .wrap{display:flex;align-items:center;gap:clamp(10px,1.8vw,22px)}
.logo{display:flex;align-items:center;gap:9px;text-decoration:none;flex:0 0 auto}
.logo img{inline-size:34px;block-size:34px}
.logo b{font-variation-settings:"wdth" 125;font-weight:800;font-size:17px;
  letter-spacing:.01em}
.bar nav{display:flex;gap:clamp(8px,1.5vw,18px);flex:1 1 auto}
.bar nav a{text-decoration:none;font-size:14px;font-weight:500;opacity:.88;
  padding-block:6px;border-block-end:2px solid transparent;white-space:nowrap}
.bar nav a:hover{opacity:1;border-block-end-color:var(--yellow)}
.bar nav a[aria-current]{opacity:1;border-block-end-color:var(--yellow)}
.count{font-variant-numeric:tabular-nums;background:var(--yellow);color:var(--ink);
  font-weight:700;font-size:11px;padding:1px 5px;margin-inline-start:5px}
.count:empty,.count[hidden]{display:none}
/* The language toggle sits before the search field, so the field is the last
   thing in the bar and its outer edge lands on the wrap's padding edge, which
   is the same edge the hero grid below it ends on. */
.lang{display:inline-flex;align-items:center;gap:7px;flex:0 0 auto;
  font-size:13px;font-weight:600;border:1px solid rgba(255,255,255,.3);
  padding:5px 9px;text-decoration:none;white-space:nowrap}
.lang:hover{background:rgba(255,255,255,.12)}
.lang .on{font-weight:700}
.lang .off{opacity:.62;font-weight:500}
.lang .sep{opacity:.4}
.find{flex:0 0 clamp(170px,22vw,260px);display:flex;align-items:center;gap:7px;
  background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);
  padding:7px 11px;margin:0}
.find input{flex:1;min-inline-size:0;background:none;border:0;color:#fff;
  font:inherit;font-size:14px}
.find input::placeholder{color:rgba(255,255,255,.62)}
.find input:focus{outline:none}
.find button{background:none;border:0;padding:0;cursor:pointer;font-size:15px;
  line-height:1}
.burger{display:none;margin-inline-start:auto;flex:0 0 auto;background:none;
  border:1px solid rgba(255,255,255,.3);padding:7px 11px;font-size:13px;
  font-weight:600;cursor:pointer}
.sheet{display:none}
@media (max-width:980px){
  /* :not(.sheet) matters. The sheet is also a .wrap and a child of .bar, so
     a plain .bar>.wrap>.lang rule hid the language toggle inside the open
     menu as well, and out-specified the rule meant to bring it back. */
  .bar>.wrap:not(.sheet)>nav,
  .bar>.wrap:not(.sheet)>.find,
  .bar>.wrap:not(.sheet)>.lang{display:none}
  .burger{display:block}
  /* the sheet is a .wrap too, and .bar .wrap is a flex row */
  .bar>.wrap.sheet{display:block;background:var(--blue-deep);color:#fff;
    border-block-start:1px solid #24405C;padding-block:14px 18px}
  .bar>.wrap.sheet[hidden]{display:none!important}
  .sheet .find{display:flex;flex:1 1 auto;margin-block-end:14px}
  .sheet nav{display:grid;gap:0}
  .sheet nav a{padding-block:11px;border-block-end:1px solid #24405C;
    font-size:16px;opacity:.95;border-inline:0}
  .sheet .lang{display:inline-flex;margin-block-start:14px;font-size:14px;
    padding:8px 12px}
}

/* ── hero / plan ────────────────────────────────────────────────────────── */
.plan{padding-block:clamp(2.2rem,4.5vw,5rem) clamp(1.8rem,3.5vw,3.5rem);
  overflow:hidden}
.plan .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.12fr);
  gap:clamp(24px,4vw,70px);align-items:center}
.plan h1{font-size:clamp(38px,6.4vw,84px)}
.plan .lede{max-inline-size:34ch;color:var(--ink-2);margin:clamp(16px,2vw,26px) 0 0;
  font-size:clamp(16px,.6vw + 14px,19px)}
.cta{display:flex;gap:12px;flex-wrap:wrap;margin-block-start:clamp(20px,2.6vw,32px)}
.btn{display:inline-block;padding:13px 22px;text-decoration:none;font-weight:600;
  font-size:15px;border:2px solid var(--ink);background:none;cursor:pointer;
  transition:transform .18s var(--ease),background .18s var(--ease)}
.btn:active{transform:translateY(1px)}
.btn.go{background:var(--yellow);border-color:var(--yellow)}
.btn.go:hover{background:#F0C42A;border-color:#F0C42A}
.btn.quiet:hover{background:var(--ink);color:#fff}
.btn.small{padding:9px 15px;font-size:14px;border-width:1px}
.block{display:grid;grid-template-columns:repeat(3,1fr);
  gap:1px;background:var(--line);border:1px solid var(--line)}
.plot{display:flex;flex-direction:column;background:#fff;text-decoration:none;
  padding:clamp(10px,1.3vw,16px);transition:background .2s var(--ease)}
.plot:hover{background:#F7F9FB}
.pshot{aspect-ratio:1/1;display:grid;place-items:center;overflow:hidden}
.pshot img{max-block-size:100%;inline-size:auto;object-fit:contain;
  transition:transform .6s var(--ease)}
.plot:hover .pshot img{transform:scale(1.04)}
.pname{font-variation-settings:"wdth" 112;font-weight:700;font-size:13px;
  line-height:1.2;margin-block-start:6px}
.pprice{font-variant-numeric:tabular-nums;font-weight:600;font-size:13px;
  color:var(--ink-2);margin-block-start:2px}
@media (max-width:860px){
  .plan .wrap{grid-template-columns:1fr}
  .pname{font-size:11px} .pprice{font-size:11px}
}
@media (max-width:420px){.block{grid-template-columns:repeat(2,1fr)}}

/* ── the directory ──────────────────────────────────────────────────────── */
.dir{padding-block:var(--band);border-block-start:1px solid var(--line)}
.kick{font-size:13px;font-weight:600;color:var(--ink-2);margin:0 0 10px}
.dir h2{font-size:clamp(28px,3.4vw,48px)}
.dir .lede{max-inline-size:52ch;color:var(--ink-2);margin:14px 0 clamp(26px,3vw,40px)}
.board{display:grid;gap:0;border-block-start:1px solid var(--line)}
.district{display:grid;
  grid-template-columns:14px minmax(0,1.15fr) minmax(70px,1fr) 56px 76px;
  align-items:center;gap:clamp(10px,2vw,22px);
  padding-block:clamp(12px,1.5vw,18px);
  border-block-end:1px solid var(--line);text-decoration:none;
  transition:background .2s var(--ease)}
.district:hover{background:#F7F9FB}
.swatch{inline-size:14px;block-size:36px;background:var(--rule)}
.dname{font-variation-settings:"wdth" 112;font-weight:700;
  font-size:clamp(17px,1.5vw,23px)}
/* The meter is a block, so its fill starts at the inline start edge and flips
   with direction on its own. It was once called .bar, collided with the
   masthead, stayed inline, and filled from the left on the Arabic page. */
.meter{display:block;background:#EDF1F5;block-size:8px}
.meter span{display:block;block-size:8px;background:var(--rule)}
.dcount{font-variant-numeric:tabular-nums;font-weight:600;color:var(--ink-2);
  text-align:end;font-size:15px}
.dshot{block-size:62px;display:flex;align-items:center;justify-content:flex-end}
.dshot img{max-block-size:62px;inline-size:auto;object-fit:contain;
  transition:transform .5s var(--ease)}
.district:hover .dshot img{transform:scale(1.06)}
@media (max-width:720px){
  .district{grid-template-columns:12px minmax(0,1fr) 46px 54px}
  .meter{display:none}
  .swatch{inline-size:12px;block-size:30px}
  .dshot{block-size:46px} .dshot img{max-block-size:46px}
}

/* ── the age ruler ──────────────────────────────────────────────────────── */
.ages{padding-block:var(--band);background:var(--wash)}
.ages h2{font-size:clamp(26px,3.2vw,44px)}
.ages .lede{max-inline-size:58ch;color:var(--ink-2);margin:14px 0 clamp(28px,3vw,42px)}
.ruler{display:grid;grid-template-columns:repeat(6,1fr);gap:clamp(6px,1.2vw,16px);
  align-items:end;border-block-end:2px solid var(--ink)}
.band{display:flex;flex-direction:column;justify-content:flex-end;gap:0;
  text-decoration:none;padding-block-end:10px}
.bh{display:block;background:var(--blue);inline-size:100%;
  margin-block-end:10px;transition:background .2s var(--ease)}
.band:hover .bh{background:var(--yellow-deep)}
.band[aria-current] .bh{background:var(--yellow-deep)}
/* "vacant", not "empty": .empty is the results empty-state box, and a band
   carrying both classes picked up its padding and its hatched ground, which
   turned a zero-count bar into a tall ghost plot. */
.band.vacant .bh{background:repeating-linear-gradient(135deg,#C7D3DD 0 4px,#EDF1F5 4px 8px)}
.bn{font-size:13px;font-weight:600;line-height:1.25}
.bc{font-variant-numeric:tabular-nums;font-size:12px;color:var(--ink-2)}
.note{margin:clamp(22px,2.6vw,34px) 0 0;max-inline-size:62ch;color:var(--ink-2);
  font-size:15px;border-inline-start:3px solid var(--yellow);padding-inline-start:14px}
@media (max-width:620px){
  .ruler{grid-template-columns:repeat(3,1fr);row-gap:20px;border-block-end:0}
  .band{border-block-end:2px solid var(--ink)}
}

/* ── product cards ──────────────────────────────────────────────────────── */
.feat{padding-block:var(--band)}
.feat .head{display:flex;align-items:flex-end;justify-content:space-between;
  gap:20px;flex-wrap:wrap;margin-block-end:clamp(24px,3vw,38px)}
.feat h2{font-size:clamp(26px,3.2vw,44px);
  border-inline-start:14px solid var(--f);padding-inline-start:16px}
.feat .lede{max-inline-size:46ch;color:var(--ink-2);margin:12px 0 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(230px,100%),1fr));
  gap:clamp(14px,2vw,26px)}
.card{border:1px solid var(--line);border-block-start:4px solid var(--rule);
  background:#fff;display:flex;flex-direction:column;position:relative;
  min-inline-size:0;
  transition:border-block-start-width .2s var(--ease)}
.card:hover{border-block-start-width:6px}
.card>a.hit{text-decoration:none;display:flex;flex-direction:column;flex:1}
.shot{aspect-ratio:1/1;display:grid;place-items:center;padding:clamp(12px,2vw,22px);
  overflow:hidden}
.shot img{max-block-size:100%;inline-size:auto;object-fit:contain;
  transition:transform .6s var(--ease)}
.card:hover .shot img{transform:scale(1.03)}
.meta{padding:0 clamp(12px,1.6vw,18px) clamp(14px,1.8vw,18px);
  display:flex;flex-direction:column;gap:6px;margin-block-start:auto}
.brand{margin:0;font-size:12px;font-weight:600;color:var(--ink-2)}
.card h3{margin:0;font-size:15px;font-weight:500;line-height:1.3}
.line{margin:4px 0 0;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.price{font-variant-numeric:tabular-nums;font-weight:700;font-size:17px}
.was{font-variant-numeric:tabular-nums;color:var(--ink-2);
  text-decoration:line-through;font-size:13px}
.age{margin-inline-start:auto;font-size:12px;font-weight:600;color:var(--ink-2);
  border:1px solid var(--line);padding:2px 7px;white-space:nowrap}
.keep{position:absolute;inset-block-start:8px;inset-inline-end:8px;z-index:2;
  background:#fff;border:1px solid var(--line);inline-size:34px;block-size:34px;
  display:grid;place-items:center;cursor:pointer;font-size:15px;line-height:1;
  color:var(--ink-2);transition:background .18s var(--ease)}
.keep:hover{background:var(--wash)}
.keep[aria-pressed="true"]{background:var(--yellow);border-color:var(--yellow);
  color:var(--ink)}
/* the same control used inline on a product page, beside the order button */
.btn.keep{position:static;inline-size:auto;block-size:auto;padding:13px 20px;
  border-width:2px;border-color:var(--ink);color:var(--ink);font-weight:600}
.btn.keep[aria-pressed="true"]{border-color:var(--yellow)}

/* ── index page: head band + filter rail ────────────────────────────────── */
.head-band{padding-block:clamp(1.8rem,3.4vw,3.2rem) clamp(1.4rem,2.4vw,2.2rem);
  border-block-end:1px solid var(--line)}
.head-band.tint{background:var(--tint);border-block-end:0}
.crumb{font-size:13px;color:var(--ink-2);margin:0 0 12px}
.crumb a{text-decoration:none;border-block-end:1px solid var(--line)}
.head-band h1{font-size:clamp(32px,5vw,66px)}
.head-band .lede{max-inline-size:58ch;color:var(--ink-2);margin:14px 0 0}
.rule-h{border-inline-start:16px solid var(--rule);padding-inline-start:18px}

.shelf-sec{padding-block:clamp(1.6rem,3vw,2.6rem) var(--band)}
.shelf{display:grid;grid-template-columns:240px minmax(0,1fr);
  gap:clamp(20px,3vw,44px);align-items:start}
.rail{position:sticky;inset-block-start:76px;min-inline-size:0}
.fgroup{border-block-start:1px solid var(--line);padding-block:14px}
/* :first-of-type, not :first-child: the rail's first child is now the phone's
   Filters button, which is display:none on a desktop but still a child. */
.fgroup:first-of-type{border-block-start:0;padding-block-start:0}
.fgroup h2{font-size:13px;font-weight:700;margin:0 0 10px;
  font-variation-settings:"wdth" 112}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.f{border:1px solid var(--line);background:#fff;padding:5px 10px;font-size:13px;
  cursor:pointer;display:inline-flex;align-items:center;gap:6px;
  transition:border-color .18s var(--ease),background .18s var(--ease)}
.f:hover{border-color:var(--ink-2)}
.f[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
.f .dot{inline-size:9px;block-size:9px;background:var(--rule);flex:0 0 auto}
.f .n{font-variant-numeric:tabular-nums;opacity:.6;font-size:12px}
.results{min-inline-size:0}
.rhead{display:flex;align-items:center;justify-content:space-between;gap:14px;
  flex-wrap:wrap;border-block-end:1px solid var(--line);padding-block-end:12px;
  margin-block-end:clamp(16px,2.2vw,26px)}
.rcount{margin:0;font-variation-settings:"wdth" 112;font-weight:700;font-size:17px}
.rcount span{font-variant-numeric:tabular-nums}
.tools{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.tools select{font:inherit;font-size:14px;padding:6px 8px;border:1px solid var(--line);
  background:#fff}
.inpage{display:flex;align-items:center;gap:8px;border:1px solid var(--line);
  padding:6px 10px;flex:1 1 200px;min-inline-size:0}
.inpage input{flex:1;min-inline-size:0;border:0;background:none;font:inherit;
  font-size:14px}
.inpage input:focus{outline:none}
.empty{border:1px solid var(--line);padding:clamp(22px,4vw,44px);
  background:repeating-linear-gradient(135deg,#fff 0 10px,var(--wash) 10px 20px)}
.empty h2{margin:0;font-size:clamp(20px,2.2vw,28px)}
.empty p{color:var(--ink-2);max-inline-size:48ch}
@media (max-width:900px){
  .shelf{grid-template-columns:1fr}
  .rail{position:static}
  .fgroup{border-block-start:1px solid var(--line)}
  .fgroup:first-of-type{border-block-start:1px solid var(--line);padding-block-start:14px}
}
/* On a phone the five chip groups run to about forty controls, which is a
   screen and a half before the first toy. Under 760px they fold behind one
   button that carries the number of filters now on. Search and sorting stay
   where they are. The rail is closed by the script, never by the stylesheet,
   so with no script every chip is still on the page. */
.rail-toggle{display:none}
@media (max-width:759px){
  .rail-toggle{display:inline-flex;align-items:center;gap:8px;font:inherit;
    font-size:14px;font-variation-settings:"wdth" 112;font-weight:700;
    inline-size:100%;justify-content:space-between;cursor:pointer;
    background:#fff;border:1px solid var(--ink);padding:10px 12px}
  .rail-toggle .n{background:var(--yellow);color:var(--ink);font-weight:700;
    font-size:12px;padding:1px 7px;font-variant-numeric:tabular-nums}
  .rail-toggle[aria-expanded="true"]{background:var(--ink);color:#fff}
  .rail.closed .fgroup{display:none}
}

/* ── product page ───────────────────────────────────────────────────────── */
.item{padding-block:clamp(1.6rem,3vw,3rem) var(--band)}
.item .wrap{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);
  gap:clamp(24px,4vw,64px);align-items:start}
.frame{border:1px solid var(--line);background:
  linear-gradient(var(--line) 1px,transparent 1px) 0 0/100% 25%,
  linear-gradient(90deg,var(--line) 1px,transparent 1px) 0 0/25% 100%,#fff;
  aspect-ratio:1/1;display:grid;place-items:center;padding:clamp(16px,3vw,40px)}
.frame img{max-block-size:100%;inline-size:auto;object-fit:contain}
.frame.none{place-items:center;color:var(--ink-2);font-size:14px;text-align:center}
.item h1{font-size:clamp(26px,3.4vw,46px)}
.item .brandline{margin:0 0 10px;font-size:13px;font-weight:600;color:var(--ink-2)}
.tag-d{display:inline-flex;align-items:center;gap:8px;text-decoration:none;
  font-size:13px;font-weight:600;border:1px solid var(--line);padding:4px 9px}
.tag-d .dot{inline-size:10px;block-size:10px;background:var(--rule)}
.pricerow{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;
  margin-block:clamp(16px,2vw,24px) 0}
.pricerow .big{font-variant-numeric:tabular-nums;font-weight:800;
  font-size:clamp(26px,3vw,38px);font-variation-settings:"wdth" 112}
.facts{inline-size:100%;border-collapse:collapse;margin-block-start:clamp(18px,2.4vw,28px);
  font-size:15px}
.facts th,.facts td{text-align:start;padding-block:10px;
  border-block-end:1px solid var(--line);vertical-align:top}
.facts th{font-weight:600;color:var(--ink-2);inline-size:38%;font-size:14px}
.desc{margin-block-start:clamp(18px,2.4vw,26px);max-inline-size:60ch}
.desc h2{font-size:15px;font-weight:700;margin:0 0 8px;
  font-variation-settings:"wdth" 112}
.desc p{margin:0;color:#2C3B49}
.buy{display:flex;gap:10px;flex-wrap:wrap;margin-block-start:clamp(20px,2.6vw,30px)}
.flag{margin-block-start:16px;border-inline-start:3px solid var(--yellow);
  padding-inline-start:14px;color:var(--ink-2);font-size:14px;max-inline-size:58ch}
.taglist{display:flex;flex-wrap:wrap;gap:6px;margin-block-start:18px}
.taglist a{font-size:12px;color:var(--ink-2);text-decoration:none;
  border:1px solid var(--line);padding:3px 8px}
.taglist a:hover{border-color:var(--ink-2)}
@media (max-width:860px){.item .wrap{grid-template-columns:1fr}}

/* ── the gift block on the home page ────────────────────────────────────── */
.gift{padding-block:var(--band);border-block-start:1px solid var(--line)}
.gift .wrap{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);
  gap:clamp(24px,4vw,64px);align-items:start}
.gift h2{font-size:clamp(26px,3.2vw,44px)}
.gift .lede{color:var(--ink-2);margin:14px 0 0;max-inline-size:40ch}
.qs{display:grid;gap:0;border-block-start:2px solid var(--ink)}
.q{padding-block:clamp(14px,1.8vw,20px);border-block-end:1px solid var(--line)}
.q b{display:block;font-variation-settings:"wdth" 112;font-weight:700;
  font-size:clamp(16px,1.3vw,20px)}
.q span{display:block;color:var(--ink-2);font-size:14px;margin-block-start:5px}
@media (max-width:820px){.gift .wrap{grid-template-columns:1fr}}

/* ── gift finder ────────────────────────────────────────────────────────── */
.quiz{padding-block:clamp(1.6rem,3vw,2.6rem) var(--band)}
.qrow{border-block-start:2px solid var(--ink);padding-block:clamp(16px,2.2vw,24px)}
.qrow+.qrow{border-block-start:1px solid var(--line)}
.qrow h2{font-size:clamp(18px,1.8vw,24px);font-variation-settings:"wdth" 112;
  font-weight:700;margin:0 0 4px}
.qrow p{margin:0 0 12px;color:var(--ink-2);font-size:14px}
.qrow .chips{gap:8px}
.qrow .f{padding:8px 13px;font-size:14px}
.go-row{display:flex;align-items:center;gap:14px;flex-wrap:wrap;
  margin-block-start:clamp(20px,2.6vw,30px)}
.go-row .said{color:var(--ink-2);font-size:14px}
.out{border-block-start:1px solid var(--line);padding-block:var(--band)}

/* ── closing band ───────────────────────────────────────────────────────── */
.close{background:var(--blue-deep);color:#fff;padding-block:var(--band);
  padding-block-end:calc(var(--band) + env(safe-area-inset-bottom,0px))}
.close h2{font-size:clamp(24px,2.8vw,38px)}
.close p{color:#C9D6E1;max-inline-size:60ch;margin:14px 0 0}
.close .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));
  gap:clamp(18px,3vw,40px);margin-block-start:clamp(26px,3vw,40px)}
.close .cols h3{font-size:13px;font-weight:700;margin:0 0 10px;color:#fff;
  font-variation-settings:"wdth" 112}
.close .cols a{display:block;color:#C9D6E1;text-decoration:none;font-size:14px;
  padding-block:5px}
.close .cols a:hover{color:#fff}
.links{display:flex;gap:12px;flex-wrap:wrap;margin-block-start:clamp(22px,2.6vw,32px)}
.links a{display:inline-block;padding:13px 22px;text-decoration:none;
  font-weight:600;font-size:15px;border:2px solid rgba(255,255,255,.3)}
.links a.go{background:var(--yellow);border-color:var(--yellow);color:var(--ink)}
.links a:not(.go):hover{background:rgba(255,255,255,.1)}
.small{margin-block-start:clamp(28px,3.4vw,44px);padding-block-start:20px;
  border-block-start:1px solid #2B3A48;color:#8FA2B2;font-size:13px;
  max-inline-size:72ch}

@media (prefers-reduced-motion:reduce){
  *{animation:none!important;transition:none!important;scroll-behavior:auto!important}
}
"""

RTL_CSS = r"""
body{font-family:Cairo,Archivo,system-ui,sans-serif;line-height:1.85;
  font-size:clamp(16px,.55vw + 14px,18px)}
.sign,.dname,.qrow h2,.logo b,.rcount,.fgroup h2,.pname,.pricerow .big,
.desc h2,.close .cols h3{font-family:Cairo,Archivo,sans-serif;font-weight:800;
  font-variation-settings:normal;letter-spacing:0;line-height:1.3}
.plan h1{font-size:clamp(30px,5vw,64px);line-height:1.3}
.head-band h1{font-size:clamp(26px,4.2vw,52px);line-height:1.3}
.item h1{font-size:clamp(22px,3vw,38px);line-height:1.35}
.bn{font-size:12px}
.facts th{font-size:13px}
/* a Latin run inside Arabic reverses unless it is isolated */
.price,.was,.dcount,.bc,.pprice,.big,.sku{direction:ltr;unicode-bidi:isolate}
"""

JS = r"""/* Toy City — saved list, catalogue filtering, gift finder, mobile menu.
   Every page is fully rendered in HTML first; this script only hides, shows
   and reorders what is already there, so the site works with no script at all.
   Nothing is fetched and nothing is sent anywhere. */
(function () {
  "use strict";
  var KEY = "toycity.saved.v1";

  /* ── the saved list ──────────────────────────────────────────────────── */
  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || "[]");
      return Array.isArray(v) ? v.filter(function (x) { return typeof x === "string"; }) : [];
    } catch (e) { return []; }
  }
  function write(ids) {
    try { localStorage.setItem(KEY, JSON.stringify(ids)); } catch (e) {}
  }
  function paintCount() {
    var ids = read();
    [].forEach.call(document.querySelectorAll("[data-saved-count]"), function (el) {
      el.textContent = ids.length ? String(ids.length) : "";
      if (ids.length) { el.removeAttribute("hidden"); } else { el.setAttribute("hidden", ""); }
    });
  }
  function paintButtons() {
    var ids = read();
    [].forEach.call(document.querySelectorAll(".keep"), function (b) {
      var on = ids.indexOf(b.getAttribute("data-keep")) > -1;
      b.setAttribute("aria-pressed", on ? "true" : "false");
      b.setAttribute("aria-label", (on ? b.getAttribute("data-off") : b.getAttribute("data-on")) || "");
      var word = b.getAttribute("data-word");
      b.textContent = (on ? "★" : "☆") + (word ? " " + word : "");
    });
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest(".keep");
    if (!b) return;
    ev.preventDefault();
    var id = b.getAttribute("data-keep"), ids = read(), at = ids.indexOf(id);
    if (at > -1) { ids.splice(at, 1); } else { ids.push(id); }
    write(ids);
    paintButtons();
    paintCount();
    if (document.body.hasAttribute("data-saved-page")) { runSaved(); }
  });

  /* ── the saved page ──────────────────────────────────────────────────── */
  function runSaved() {
    var ids = read(), grid = document.querySelector("[data-grid]");
    if (!grid) return;
    var n = 0;
    [].forEach.call(grid.querySelectorAll("[data-card]"), function (c) {
      var on = ids.indexOf(c.getAttribute("data-id")) > -1;
      if (on) { c.removeAttribute("hidden"); n++; } else { c.setAttribute("hidden", ""); }
    });
    show("[data-empty]", n === 0);
    show("[data-grid]", n > 0);
    var out = document.querySelector("[data-n]");
    if (out) out.textContent = fmt(n);
  }
  function show(sel, on) {
    var el = document.querySelector(sel);
    if (!el) return;
    if (on) { el.removeAttribute("hidden"); } else { el.setAttribute("hidden", ""); }
  }
  function fmt(n) {
    var s = String(n);
    if (document.documentElement.lang !== "ar") return s;
    var d = "٠١٢٣٤٥٦٧٨٩", o = "";
    for (var i = 0; i < s.length; i++) o += d.charAt(s.charCodeAt(i) - 48);
    return o;
  }

  /* ── the filter rail ─────────────────────────────────────────────────── */
  var FORM = document.querySelector("[data-filters]");

  function picked() {
    var m = {};
    if (!FORM) return m;
    [].forEach.call(FORM.querySelectorAll(".f"), function (b) {
      if (b.getAttribute("aria-pressed") === "true") {
        var g = b.getAttribute("data-group");
        (m[g] = m[g] || []).push(b.getAttribute("data-value"));
      }
    });
    return m;
  }

  function query() {
    var i = document.querySelector("[data-q]");
    return i ? i.value.trim().toLowerCase() : "";
  }

  function matches(card, m, q) {
    if (q && card.getAttribute("data-text").indexOf(q) === -1) return false;
    var keys = Object.keys(m);
    for (var i = 0; i < keys.length; i++) {
      var g = keys[i], want = m[g], have = (card.getAttribute("data-" + g) || "").split(" ");
      var hit = false;
      for (var j = 0; j < want.length; j++) {
        if (have.indexOf(want[j]) > -1) { hit = true; break; }
      }
      if (!hit) return false;
    }
    return true;
  }

  function sortGrid(how) {
    var grid = document.querySelector("[data-grid]");
    if (!grid) return;
    var cards = [].slice.call(grid.querySelectorAll("[data-card]"));
    if (how === "default") {
      cards.forEach(function (c) { c.style.order = ""; });
      return;
    }
    var keyed = cards.map(function (c, i) {
      return {
        c: c, i: i,
        p: parseFloat(c.getAttribute("data-pay")) || 0,
        n: (c.getAttribute("data-sortname") || "")
      };
    });
    keyed.sort(function (a, b) {
      if (how === "low") return a.p - b.p || a.i - b.i;
      if (how === "high") return b.p - a.p || a.i - b.i;
      return a.n < b.n ? -1 : a.n > b.n ? 1 : a.i - b.i;
    });
    keyed.forEach(function (k, at) { k.c.style.order = String(at + 1); });
  }

  function runFilter(pushUrl) {
    var grid = document.querySelector("[data-grid]");
    if (!grid) return;
    var m = picked(), q = query(), n = 0;
    [].forEach.call(grid.querySelectorAll("[data-card]"), function (c) {
      if (matches(c, m, q)) { c.removeAttribute("hidden"); n++; }
      else { c.setAttribute("hidden", ""); }
    });
    var out = document.querySelector("[data-n]");
    if (out) out.textContent = fmt(n);
    show("[data-empty]", n === 0);
    var clear = document.querySelector("[data-clear]");
    if (clear) {
      var any = q || Object.keys(m).length;
      if (any) { clear.removeAttribute("hidden"); } else { clear.setAttribute("hidden", ""); }
    }
    railCount();
    if (pushUrl !== false) saveUrl(m, q);
  }

  function saveUrl(m, q) {
    if (!history.replaceState) return;
    var parts = [];
    if (q) parts.push("q=" + encodeURIComponent(q));
    Object.keys(m).sort().forEach(function (g) {
      parts.push(g + "=" + m[g].map(encodeURIComponent).join(","));
    });
    var sel = document.querySelector("[data-sort]");
    if (sel && sel.value !== "default") parts.push("sort=" + sel.value);
    history.replaceState(null, "", location.pathname + (parts.length ? "?" + parts.join("&") : ""));
  }

  function readUrl() {
    var out = {};
    (location.search.replace(/^\?/, "").split("&")).forEach(function (bit) {
      if (!bit) return;
      var at = bit.indexOf("=");
      if (at < 0) return;
      out[bit.slice(0, at)] = decodeURIComponent(bit.slice(at + 1).replace(/\+/g, " "));
    });
    return out;
  }

  function applyUrl() {
    var p = readUrl();
    var qi = document.querySelector("[data-q]");
    if (qi && p.q) qi.value = p.q;
    if (FORM) {
      [].forEach.call(FORM.querySelectorAll(".f"), function (b) {
        var g = p[b.getAttribute("data-group")];
        var on = !!g && g.split(",").indexOf(b.getAttribute("data-value")) > -1;
        b.setAttribute("aria-pressed", on ? "true" : "false");
      });
    }
    var sel = document.querySelector("[data-sort]");
    if (sel && p.sort) sel.value = p.sort;
    if (sel) sortGrid(sel.value);
  }

  if (FORM) {
    FORM.addEventListener("click", function (ev) {
      var b = ev.target.closest && ev.target.closest(".f");
      if (!b) return;
      ev.preventDefault();
      b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") === "true" ? "false" : "true");
      runFilter();
    });
  }
  var qi = document.querySelector("[data-q]");
  if (qi) {
    qi.addEventListener("input", function () { runFilter(); });
    var f = qi.closest("form");
    if (f) f.addEventListener("submit", function (e) { e.preventDefault(); runFilter(); });
  }
  var sel = document.querySelector("[data-sort]");
  if (sel) sel.addEventListener("change", function () { sortGrid(sel.value); runFilter(); });
  var clear = document.querySelector("[data-clear]");
  if (clear) clear.addEventListener("click", function (e) {
    e.preventDefault();
    if (FORM) [].forEach.call(FORM.querySelectorAll(".f"), function (b) {
      b.setAttribute("aria-pressed", "false");
    });
    if (qi) qi.value = "";
    runFilter();
  });

  /* ── the Filters button, phones only ─────────────────────────────────── */
  var RTOG = document.querySelector("[data-rail-toggle]");
  function railCount() {
    if (!RTOG || !FORM) return;
    var n = FORM.querySelectorAll('.f[aria-pressed="true"]').length;
    var out = RTOG.querySelector("[data-rail-n]");
    if (!out) return;
    out.textContent = n ? fmt(n) : "";
    if (n) { out.removeAttribute("hidden"); } else { out.setAttribute("hidden", ""); }
  }
  if (RTOG && FORM) {
    /* The markup ships with the rail open and the button hidden, so a phone
       with no script loses nothing. Closing it is the script's doing, and the
       stylesheet acts on it only under 760px. */
    RTOG.removeAttribute("hidden");
    FORM.classList.add("closed");
    RTOG.setAttribute("aria-expanded", "false");
    RTOG.addEventListener("click", function () {
      var on = RTOG.getAttribute("aria-expanded") === "true";
      RTOG.setAttribute("aria-expanded", on ? "false" : "true");
      FORM.classList.toggle("closed", on);
    });
    railCount();
  }

  /* ── the gift finder ─────────────────────────────────────────────────── */
  var QUIZ = document.querySelector("[data-quiz]");
  if (QUIZ) {
    QUIZ.addEventListener("click", function (ev) {
      var b = ev.target.closest && ev.target.closest(".f");
      if (!b) return;
      ev.preventDefault();
      b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") === "true" ? "false" : "true");
      /* Once results are on screen they follow the answers, so what is shown
         always matches what is ticked. Before the first run nothing appears,
         so answering a question does not throw a list at the visitor. */
      var out = document.querySelector("[data-out]");
      if (out && !out.hasAttribute("hidden")) runQuiz(true);
    });
    var start = document.querySelector("[data-start]");
    if (start) start.addEventListener("click", function (e) {
      e.preventDefault();
      runQuiz();
    });
  }

  function quizPicked() {
    var m = {};
    [].forEach.call(QUIZ.querySelectorAll(".f"), function (b) {
      if (b.getAttribute("aria-pressed") === "true") {
        var g = b.getAttribute("data-group");
        (m[g] = m[g] || []).push(b.getAttribute("data-value"));
      }
    });
    return m;
  }

  function countWith(m) {
    var grid = document.querySelector("[data-grid]"), n = 0;
    [].forEach.call(grid.querySelectorAll("[data-card]"), function (c) {
      if (matches(c, m, "")) n++;
    });
    return n;
  }

  function runQuiz(quiet) {
    var grid = document.querySelector("[data-grid]");
    if (!grid) return;
    var m = quizPicked();
    /* Nothing is invented to fill a gap. If the real catalogue has no match,
       one answer is set aside at a time, in the order budget, then interest,
       then age, and the page says which one it had to let go. */
    var dropped = [];
    var order = ["pband", "dist", "bands"];
    for (var i = 0; i < order.length && countWith(m) === 0; i++) {
      if (m[order[i]]) { dropped.push(order[i]); delete m[order[i]]; }
    }
    var n = 0;
    [].forEach.call(grid.querySelectorAll("[data-card]"), function (c) {
      if (matches(c, m, "")) { c.removeAttribute("hidden"); n++; }
      else { c.setAttribute("hidden", ""); }
    });
    var out = document.querySelector("[data-n]");
    if (out) out.textContent = fmt(n);
    show("[data-out]", true);
    show("[data-grid]", n > 0);
    show("[data-empty]", n === 0);
    var said = document.querySelector("[data-said]");
    if (said) {
      var bits = [];
      [].forEach.call(QUIZ.querySelectorAll('.f[aria-pressed="true"]'), function (b) {
        bits.push(b.getAttribute("data-label") || b.textContent.trim());
      });
      var txt = bits.length ? bits.join(" · ") : (said.getAttribute("data-none") || "");
      if (dropped.length) {
        txt += " — " + (said.getAttribute("data-dropped") || "").replace(
          "%s", dropped.map(function (g) {
            return said.getAttribute("data-name-" + g) || g;
          }).join(", "));
      }
      said.textContent = txt;
    }
    var o = document.querySelector("[data-out]");
    if (!quiet && o && o.scrollIntoView) o.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  /* ── the mobile menu ─────────────────────────────────────────────────── */
  var burger = document.querySelector("[data-burger]");
  var sheet = document.querySelector("[data-sheet]");
  if (burger && sheet) {
    burger.addEventListener("click", function () {
      var on = burger.getAttribute("aria-expanded") === "true";
      burger.setAttribute("aria-expanded", on ? "false" : "true");
      if (on) { sheet.setAttribute("hidden", ""); } else { sheet.removeAttribute("hidden"); }
    });
  }

  /* ── boot ────────────────────────────────────────────────────────────── */
  paintButtons();
  paintCount();
  if (document.body.hasAttribute("data-saved-page")) {
    runSaved();
  } else if (document.querySelector("[data-grid]") && !QUIZ) {
    applyUrl();
    runFilter(false);
  } else if (QUIZ) {
    applyUrl();
  }
})();
"""
