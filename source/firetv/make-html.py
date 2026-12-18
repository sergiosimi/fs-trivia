import re,sys
src=open(sys.argv[1]).read()
src=src.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n','')
src=re.sub(r'<link href="https://fonts.googleapis.com/[^"]*" rel="stylesheet">','<link href="fonts.css" rel="stylesheet">',src)
assert 'googleapis' not in src
css='''<style>.remote :focus{outline:5px solid #ffd23f!important;outline-offset:3px!important;box-shadow:0 0 0 9px #ffd23f55,0 0 28px #ffd23f!important}.remote .tile:focus{transform:scale(1.07);z-index:2}.remote .ib:focus span{max-width:12ch;opacity:1}.remote .ib:focus{gap:10px}
.remote .keys,.remote.tv .keys{display:none!important}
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
