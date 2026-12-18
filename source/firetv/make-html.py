import re,sys
src=open(sys.argv[1]).read()
src=src.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n','')
src=re.sub(r'<link href="https://fonts.googleapis.com/[^"]*" rel="stylesheet">','<link href="fonts.css" rel="stylesheet">',src)
assert 'googleapis' not in src
css='''<style>.remote :focus{outline:5px solid #ffd23f!important;outline-offset:3px!important;box-shadow:0 0 0 9px #ffd23f55,0 0 28px #ffd23f!important}.remote .tile:focus{transform:scale(1.07);z-index:2}.remote .ib:focus span{max-width:12ch;opacity:1}.remote .ib:focus{gap:10px}
.remote .keys,.remote.tv .keys,.remote .tvb{display:none!important}
.remote #menu{height:100vh;min-height:0;box-sizing:border-box;padding:3vh 3vw 3.5vh;gap:2vh;grid-template-rows:auto auto minmax(0,1fr);align-content:stretch}
.remote #menu>.mtabs{top:3vh;right:3vw;gap:1.4vh}.remote #menu>.mtabs .ib{height:9vh;min-height:0;min-width:9vh;padding:0 2.4vh;justify-content:center}.remote #menu>.mtabs .ib svg{width:4.4vh;height:4.4vh}.remote #menu>.mtabs .ib span{font-size:2.4vh}
.remote .marquee{width:auto;height:11vh}.remote .marquee svg{height:100%;width:auto}
.remote .mt{font-size:7.4vh;margin-top:.5vh}.remote .tag{margin-top:1vh;font-size:2.6vh}
.remote .mgrid{width:100%;grid-template-columns:repeat(3,minmax(0,1fr));gap:2vw;min-height:0;align-items:stretch}
.remote .mgrid .card{min-height:0;overflow:visible;display:flex;flex-direction:column;padding:2.6vh 1.6vw}
.remote .card.wide{grid-column:auto}
.remote .card h2{font-size:3.5vh;margin-bottom:1.5vh}.remote .card h2 button.sun{min-height:0;padding:.8vh 1vw;font-size:2.8vh}
.remote .card h2 .ib{height:6.4vh;min-height:0;min-width:6.4vh;padding:0 1.6vh;justify-content:center}.remote .card h2 .ib svg{width:3.4vh;height:3.4vh}.remote .card h2 .ib span{font-size:2.2vh}
.remote #mTeams{gap:1vh;min-height:0;flex:0 1 auto}
.remote #mTeams input{min-height:0;height:5.8vh;font-size:2.8vh;padding:0 .8vw}.remote #mTeams .sw{height:5.8vh;width:1vh}.remote #mTeams .tr{gap:.6vw}.remote #mTeams button{min-height:0;height:5.8vh;font-size:2.5vh;padding:0 .8vw}
.remote .mgrid .card:first-child>.muted{display:none}
.remote #mTopics{gap:1vh .5vw;margin-bottom:1.5vh;min-height:0;flex:0 1 auto}
.remote #mTopics span{font-size:2.4vh;padding:.8vh .9vw}
.remote .go{margin-top:auto;gap:1.4vh}.remote .go button{min-height:0;height:9vh;font-size:3.3vh}.remote .go .pri{font-size:3.6vh}
.remote #lb :focus{outline-offset:-4px!important;box-shadow:inset 0 0 0 7px #ffd23f66!important}
.remote #lb{display:block;overflow-y:auto;scrollbar-width:thin;scrollbar-color:#ffd23f55 transparent}.remote #lb::-webkit-scrollbar{width:6px}.remote #lb::-webkit-scrollbar-thumb{background:#ffd23f55;border-radius:3px}
.remote #lb h3{font-size:2.6vh;margin:2vh 0 1vh}.remote #lb .recent{font-size:2.3vh}.remote #lb .recent button,.remote #lb .row button{min-height:0;height:5vh;font-size:2.2vh;padding:0 .8vw}
.remote .lbw{grid-template-columns:1fr;gap:0;overflow:hidden}
.remote .lbr{padding:.6vh 0;gap:1.4vh;grid-template-columns:3vh minmax(0,1fr) auto}.remote .lbr .tr2{display:none}
.remote .seg button{min-height:0;height:5vh;font-size:2.3vh;padding:0 .7vw}.remote .lbr .rk,.remote .lbr .ct{font-size:2.7vh}.remote .lbr .nm{font-size:2.6vh}.remote .lbr .ct small{font-size:1.9vh}
.remote #lb .muted,.remote #lb p{font-size:2.4vh}
@media(max-height:640px){
.tv header{padding:6px 2vw}.tv nav button{min-height:36px;font-size:14px;padding:4px 14px}.tv .ib{height:42px}
.tv .cat{min-height:42px;font-size:12.5px;padding:4px 6px}.tv .board{gap:6px}
.tv .scores{margin-top:8px}.tv .team{padding:6px 12px}.tv .team .nm{font-size:15px}.tv .team .pts{font-size:30px}
.tv .team .adj button{min-height:28px;padding:2px 10px;font-size:13px}.tv .bar{margin-top:6px}.tv main{padding-bottom:6px}
.tv #dQ,.tv #dFinal{height:96vh}.tv #dQ .db,.tv #dFinal .db{max-height:calc(96vh - 58px);padding:10px 2vw}
.tv .dh{padding:8px 2vw}.tv .dh h2{font-size:20px}.tv .dh button{min-height:34px}
.tv .clue{font-size:33px;min-height:0;padding:16px 3vw}.tv .ans{font-size:24px;padding:6px;margin-top:6px}
.tv .db .muted{font-size:12.5px}.tv .db p.muted{margin-top:4px!important}
.tv .qsw svg{width:64px}.tv .qsw{margin-top:2px}.tv .award{margin-top:4px;gap:8px}
.tv .aw span{font-size:15px}.tv .aw button,.tv .db .row button{min-height:38px;font-size:15px}.tv #dQ .row{margin-top:6px}
}</style>'''
js=open(sys.argv[2]).read()
src=src.replace('</head>',css+'\n</head>',1).replace('</body>','<script>\n'+js+'</script>\n</body>',1)
open(sys.argv[3],'w').write(src)
