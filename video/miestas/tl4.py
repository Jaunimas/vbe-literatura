# timing of preview 2 (40 s). beats at 154.7 BPM. Loud dance 58-74, song's own quiet bar 74-78, drop and wall break at 78
BT=60/154.7;FPS=24;END=104;APP=58;QUIET=74;DROP=78
SH={1:(0,10),2:(10,13.5),3:(13.5,17.5),4:(17.5,22.5),5:(22.5,32),6:(32,37.5),7:(37.5,49),8:(49,52),9:(52,58),
 10:(58,62),11:(62,64),12:(64,68),13:(68,72),14:(72,74),15:(74,78),16:(78,82),17:(82,85),18:(85,88),19:(88,91),21:(91,104)}
VS=dict(a1=.05,a2=.83,a3=2.5,b1=3.75,b2=5.2,b3=6.9,b4=7.75,c1=8.75,c2=10.35,c3=11.5,d1=12.48,d2=12.92,d3=13.88,
 e1=15.1,e2=16.0,e3=16.7,f1=19.0,f3=20.05,f4=21.4,k1=35.55,k2=37.4)
# song is one uncut run (song second = video second + S0); only 4 of the 8 quiet beats before its second drop are skipped
S0=86.92-QUIET*BT; S1=90.02-DROP*BT
fr=lambda b:round(b*BT*FPS)
