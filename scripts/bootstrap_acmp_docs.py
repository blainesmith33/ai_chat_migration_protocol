#!/usr/bin/env python3
"""Deterministically generate and verify the authoritative ACMP Markdown set."""

from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path
import sys
import zlib


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]

# This tuple is the complete and exclusive output manifest. The draft at
# docs/architecture/decisions/ACMP_System_Archetecture.md is intentionally
# unmanaged because repository evidence does not establish its relationship to
# the indexed architecture.
MANIFEST = (
    "README.md",
    "docs/README.md",
    "docs/architecture/ACMP_System_Architecture.md",
    "docs/architecture/ACMP_Technical_Architecture.md",
    "docs/architecture/decisions/ADR-0001-repository-structure.md",
    "docs/architecture/decisions/ADR-0002-source-preservation-and-lineage.md",
    "docs/architecture/decisions/ADR-0003-system-domains-and-runtime-boundaries.md",
    "docs/architecture/decisions/ADR-0004-verification-and-knowledge-semantics.md",
    "docs/architecture/decisions/ADR-0005-consumer-package-semantics.md",
    "docs/architecture/decisions/ADR-0006-source-and-integration-independence.md",
    "docs/architecture/decisions/ADR-0007-schema-readiness-gate.md",
    "docs/architecture/decisions/ADR-0008-acmp-kgi-responsibility-boundary.md",
    "docs/specifications/01_protocol.md",
    "docs/specifications/02_ingestion.md",
    "docs/specifications/03_extraction.md",
    "docs/specifications/04_verification.md",
    "docs/specifications/05_knowledge_model.md",
    "docs/specifications/06_automation.md",
    "docs/specifications/07_reference.md",
    "docs/specifications/08_roadmap.md",
    "docs/specifications/packaging.md",
)

# Compressed UTF-8 JSON keeps the recovered authoritative prose byte-stable and
# independent from the output files that this script verifies and regenerates.
_DOCUMENT_ARCHIVE_B85 = """
c-rlKZI2_@b>?3wSRb4SWRE1<vUdhppsg9(4O`M+X6$^}UP#qsvAb66DyE9;QD?n?uzw-
`nEiA5C41h_xwmey*)vj{1PT(z(<H0z>v?_7bN=_wUcESf{`rfu+x5?${_KP5{G$5orruYdx7S0xZ~Lx#IrRH})o(Am%kD4DFv8!SR$qT~_VL+AU*q3C_yE2
<;-B$f=bwH4vTDbwuD<E|x7%iY-Bh>sth!rQ`=Rc}O+Vc7pT_%f-
`t+rZ~4p3=)Yf7UB9nZeRl_Mryq^<^^1K~uU5@&KUU4R`)26s?e@N^5Br;bX#b^I`xBN|O+B>Tbv5>fVbzR_YBw}vGu**z_)nJ|45t~|db_}f4fP71Iy84}^
R~X)HgPaRv+9TSSixx8O}p}m-5hRf7}mO3wYVDa7X0gO=+_5$XVt<dy9WNF+ru!2=ARD@%zTX#8xOb5Q0?l~H}y4q^KHAox$JNd4ZVEZ-nRQNaai$lp5^|Y-
tl_X?;8B%HBH9WfXBA#Z{eYvp}(#6H%)bbi7%>txUM_-
2L7w6ce^dj2HtnsUH5mmoE<!B*TY}$&nns*ojN`ye@C~6b*t*Ty4}*C_kGpwpTYmZiuCY)+(X#eZlC=UUVU4C)5tzlt8Lxhj`|&(^<CqKLk9pmO<U5zs_qVZ
SnBjt!5{AUsPccajk@e$XWKhixCQT5m2Ves!g6f3%_>gqj88cnA{g-jmS))3Ej(}Ab`AUhhIR}8hGPLwgZayfbq%~-
Ck030uHj|9YVLcy3%HQFWS8*e7LLa%Oc;ms$KPL6^#Ci>>}tFki|i;JMp|&bNTa+M)@JmJ2h;AtNxOl6^_$HzdNh4A?0CO{xzPRS<j}z;>P>^EUv`_r{s7}?
VO{iM!;SBE_}}U+jTw)33(o*Kpu@%!h6_OBpc|%#`FS(8*C=S(Zq@F#&4_>h_^kTy!<TYR^>nniw}(B<_Wta{53A4mVc<O)<(<1NT$x)K_gJll2Hy$0^G&n9
?5YZuaNlm|Uc(0J>3D`)a9^!^I-
f)H7S0^*CGIVZR1YN{fey#}366?oW0OlLT#o_X&{Q|=xbFuUWDr}ljk|uN6GDUH<NK@{_rqa@tGZqk#SSho9u^m+{nh`%$<yul1&-
<uc$`NWyImj}1W1b><=a|in~JOvt`i>Vw!^DKBjUGLSBJf>iriY-y?P6;`z5~a#kVk#rqUzJLTZ#LZ$N0^t!%zsZ4Yw0Zsq#Og`w+4Z?wy_zn5E7ne2nN{R-
dq$EMj;SN)+|gCK8E;G?u^_xQe-bY=0;>t+KFAMKzo<u=0^gtghXtMM7VQPu-
j;kLequY*u&JKR!#7B7GZE|fH|o@00tjO<e!*()9~9KAiR;WFG!92`qzKA<|R5oK^yuj?Hg7})%-r%`qFE$mQst7_A~l|FZMPa2|!0cLlLcIVePs^8-
u+grFyw|b2$-1Gbj>W1OvKGgV*aW%9%mZ3DN^-
yo%MXMW_r^rZqO2_gR?<aq*`?rP*0E>8N#~ay2y6CSOI5RC?jp}*N;u4?t>HsTx+f<*`yZWl#w)>VvfX$q~)Yt3VddHG*2SPj1y@Nk_%}?e#Iq;(|I~Xx+10
6unhr7N*DRCATmyZq%ct~buE5+w^HNf><j)yB2x3FDza3X7Zm=003)QCDBL>jyk$0%a+Z9jZN3-Si;vy87=>D2GzDaW~9bYK#&mVRNEcTxQ%C^guqKe{M-
)ohvpujC?}bKW>R-DlNnoxxHUv)Z)Hc8$9}?$H1fo!Y8Ct+(wuJS!}yY&zcCo2DJ$-}p>iJ$P2!s<ChoULFP%B)lN)7<W=+-
nw5M>=Z9I?J(}E8?b3mQ{m^N?{>10F#LL0-GCG)ak|h|PwxWE4Hgw<1-rXxuMdO#6~#8l3)p59+nr2(--
8j<UGuz60`p|P{`zaQ4$#P1jZZ53pYvo8=_)L8qeI3hmk1VZScOMbzbj3_3|E@Tll;pQ>l9~-
hZ<!y{RH=!X8R=l<+fkdTUloL2A$avgek8Ktk{_SsDqsu8&JCYbV=bQBv0)7&*NrR*G<<1*Fe@G906Q<7^yG%lkig7cpV}rbv*-
Nk7$GRvat;Vw>zGY>Z%4?5AHr5H$7^ohEV}zOJ1|dcG*3z_cd7ExLwujR2b1>>`BOMo4tv?blw*r$G^o-mev1AKSA~J?f?7-
I!)%8{Ud$xHA|d$vgC_#K2LB}zT)qG6~AlGdDE<JIvDTvv`5+3%TH4YD!)%p`jd}7{z`Yneqj=A<|m(g)#^9wH!k{Se)Nm4+_bS@MIkx!yI+14Z;JiW<Z1PJ
zi#Fx_p7hWK>O+zzh}R9$vgAYPrs_|EA}fB-
7`P>^;d&_!+*m{XXY2b`D)<LeZN!(lz*`^6=73}m&F8EendZr2WM$tlSe#%wfyL#kACx%uI%^U{VVz%uRu${H(F79zh$*|Upj~OxF`CgWxcxHEx);LmqYTHr
D)H49zI>Y&ko=xfCc*;e6el6!@E|!hU<19BjdvlixYIQpi<+kx|m7>w-
Z1&)+p`R4pK324+0U6G8jQ%3c)iz{4j)3G>T%rBWklC{KQECXK_`d#n|<3ddX+7QJ39t*f!DQT7iEDCl|y$JTXW$9=1*lB-76pKYNt?;0O^)-
GVHV)%KM=k3KxA1vN6u;unWY&%R4n2gZ4>f*ZDf6jO~BYb9H22jr}J6KCueylp~-yF`&5iV^XKq4ppr9iCcG#D4QFn6qZP$kc<~LZh|-
#ABmTl}4V>^zYG9WuJF#zSZJrB#IA%YoOG&xa>}jJH1N`4%cI1j8Dz{qt<+|)2p(X&YBX#0sIK?Su%T_y<s=j(cSFY+rw>j3;r<P%|(TaxyQ&4`Ze2j)2!}S
+h!52(t=(J6JcS(#@P{zpGPHgfk9b#N^hxq01J2D+9oyo%prJ{I|Jwg+#bfg8gCd>(=~8+17=0ug1GBf_h1vkp@wUP@l88{6L)aXAj#CjY#TS#bLY%NwRmZN
jUW9r7wdn;u+A+A<R}2Zb=`q=^;i7ya=EOM|HMC<i2#4(%Rh6eCIMZK-AK@8A^sum49Id2lI+sNXdHec23g^)5=lLmpb-zttq__Q1$N`zT)~6TNoqX)hy&Ty
aH50tFHvxb?s|;G+<Fq=K|*N!3Et|4$!Gd99$U0^Xd7t44Y+LwxtSLDbh#2jFYF6p+-
Bj?Y!@cHeM3h#)24|dN?t6lr4jj1;fU}_!_euD#_S({Nmo|_)SwEk+jJ?bw>Rxp_m!hOqM|8+#VaI1rF4b($vhY{t>7D9zJ-
Z_gM#m2p#ZM$Frq*m`|TZXr5=Wb2mp~VF?uC&J~E|;X3O8dX?L_N{=&E>A@T%^;&CUF7$^+v9FUO1DNo{9xRO`*yP8GiweH0~!LK*l{w*A;W_6&~4B_n_-GT
#70d9`xjPP8XG#poo$M+Q7eN4InlvoE6b>uKf+>X!m`!8h<f2BmlZ1|yiWc1;(y8^3@VwjZ+=`8FJLtG+!FxqA^6GbDYQZ75&h#lTvcoyy;+xBWs`lDXDwt5
x!KM4%HI3~C##D+_P|L^XybHTU#?-uP2LM;<Zlivpk1rI0)i!qZvnQ(gI(kOp)a?j!6g?m4iBuD-
n9~3;q?)yX@<UjMXiz_p8IP=3sJK;BRJYbRww>`Q2B>eoo7q0mI8JV*)LF1vMx8W?3zz8Z^?rDrk3>0<%!`>pfcJB7o_uu^+FEY%`*5~{0{-
0Vq6mWx|2aCSADP|2vZBP*L^%V*od(&n2SrGK+T|qeWO60P=p6uqc%Wifu9CE&5&&BT+i2;yE+j}!K`Rq$h$ft20^NGCS<=diq6qnrY*4fcK5(a!jBB`82Is
?~o+ptl!0+(c@VS{pA!%3{WV7h>OaS;HQnnR3|WaR@VdComKg!G)XJbc+;NYV^i@D!Q>Y!*ECSNH6=NVe9~hms$!yZc9aC1?4vJ~oS7O_Ip$L*Ns5be>VQWR
<6r;8~{H%`jtQSi;Sg0+QqLGPUQT{tXtX7_Ber)eXD@&NJL#wrR|URVzLih<pfWom<@dUE?uee-UL;-_x+5gz`7zL-vKg6mK8}4ROgR9D$DQWfvzG6VGT~)*
bG|2xgVYPdf0GtYwmE$Ncqu%(dsKcC&OBS<G3@&C4#8GY{t3FM`|7PPqnCVTyF>H@IM7Qg3gX&W}zzTCOps>g}AEA`#&sQk{HM`>Y*ZB-
5eyFP;@Lj+C2iYH}hmzMzvD5t*@|q+YiU)>F_jYB?=1Yqr|<BV`OUp$AXHY&^OeiB~Eqd{6}-
l;w8x8xWzn3OviQop_UH(w%ZHEWVQDJKf@}Y<e)bxaTARXtS3(d<{$8nje3z>Y7fjpkortbE3pkb${mAB!)G-I{&>JqZUx$_o8tNi?XZR!Jso9eS-
0&zAPPmcoF;tO=Ea5WwQ9<X6OkDST!g|3QG>p!Hwgvo`op49OXh0k{fahPg*SL(4<ivSm|9q@IWS}QaDWNDBxfTQeYQOMjb#V6>i0<fm@1FpY7&jLq-
w63I#769Zb=)DPAO13mETH@s5HJV-<J)$A8i3;TYE_LH8hQZ-
e%reZzop8_^^)AQ(7LxFjS*@O)jd(FaRMsddiYNZbWaM(41V@N&PUlmyzdjYcPePKamXdE8*Xg}}DsK;UN~_{&-vXAz^ScI-%dv;;eou--
0MIz_P?Ze9p(*<tW|8bmG$K9<cG<w>M1?l5cJrQ#XTy}GII+8!2zfgoc6W3~wKRXBFw4+_A^gffL9Cx|OJS-jC~`|&NRH+#Qjv_4<t$Or=(2#8{dCa^~pL+}
7ibBwI6VZ!T!*kI!0f!ziY_b_rWVT&@zmVz*8wZS^dIE=DLxv&7C;Fum|k77Is<6R_Og5ih=CO6yIqB7HP!A>}ti*6Op8jb|>;W06$DVV^E#QrS+>+mRrm=y
|KHI4<)<KCqPG8kCJriezj#m*%3(jUpb2pYZhYw*mpIlkG{xyn3r6z&~%N9ZJiLIta`b-)lkB!j20g0CGUWo{C~kLD}}J%nZ`6j2-
u6#8ruHmQ#US@1n#K!VJ;k0u1IunVY(sgZcEDRT7JXVq&Cmrrp(0te&l)eiN-y0Md<XGGvxzd4(Q4GClj-mvS(dix+~NY3MN;Lw(KCdoDMn4f!`A<IXfojo!
eUHHL6x#+@APRK+TesyXdy71G}ve1PeK9qwl{N!i`y72v@`RD2P3)$x)W+SGd^W5+!OI2Y(eJ<gsEHx@g&z{eH&H^4h{aJ=kJdgq1+mAF!J)iR=wd`m{I!^-
Pbr~aa2Y=^)KoSS&z@*t8dU?O?uQ4`-
Zj>o(l515+iK32>yXoi^x}C4>g=V#c3yVRoBo`=1JQlB|AlXyCv!+=E@HGYB$)hOYrb=GETm;!IDU2R|bP9^DItfIF(kdu~;Q<Wa*@LN15VG6;Uai*>Nb$Vd
-Q16OaxS}UTR9SWdxZ{LTv@YRDPm&DF~;YqC`JoDN!F2^Hm#XWf<xcD9i@=U9F+3m)GUk~EV~}x1m>$+vK7J_$hVP9t^1-
6<!q0`G%5BolPYj4e21aF)nQx1U3tgU1kZpLFX+mka^(a};0Q3t-+`gSjtMRWD`JXhbOd1FrM2sU(J}@yh|^=o1UCS!LN=-
?NEm*lfEDts%qk{es`}6KP&f4z^E7svBat99XNn~iCSl&{uZH@W<bv^^lN@YyG0ljm4ZQ<{G+M|p)oax$-
C9CfF{qd&D??rtB@==?LYS1_6JYdN8ad6U*qf&*TFnYpFOH>XD^s_4{CGV!@DU&NFpPgb)ciLIA~ox|<ZiL-
g+u!+1yCuu`HXAH{%J_sPjjr*OASxZmwml7bZY5=^=zj18Qli-Uuu+mc^H8mOB|eA+_PDQnD(5eVyowq1W+MFyErY|%P%>Sdi6vvNtg{U5veGA?lmPk4ttKU
t0vb-4xCnyb?_dXdE3EE@K#byki}wn1k+3_;Y>^Z1)B*GB;ip=o3n=_#|WZmJoxDD9fpz6b@w5`Xg#8`MEIH~nkWVQyB0T9MJsGij{**%9G-dQ_qv27k-
2VU5%zshWrn;%KV~iuJWUnk_S=`GoB-NPvYBXdge%Vq)$;*z-2Yx_0f~A|^8qo}LB$X<fz(bYW(D9e7^2~PoTLa|ymwY0ua<luD-
Z($r&i*r%m0k+L_QE%W?@>Am(<|VS;^9kuPkk+%Ih6+j_2@q4Y}YnLd*re$uWP5sB+k_&hw8U{TQ;3@D7jucn%UBhne(WIS0ur$oY*JLb~kCWP?|c4&`h37V
V0Vfs|p4XI9o>E{|;hPLLA62H`g!<({Ry4-PN)`ato32MSTMs7GFqTERWNVMC~s+%8U27bld>6|+TAkf-
?~y5tiH?A2m<&6y@a5QS&?nE1f`&CnmNZwjHBMNHO!9OQIO2=<yR53%5wTS_CxmT9UciKc$=w812iLuRzA6oV*%_+Mk@+H(dT%tAqmf6hZ%N8(utoalMGA*t
%>5uY@Q)ysoa4aXM3_8zSYN&vxMEpzmQl14OJR@DcJyhfbwIfs^m4qb&BYgRO+kn~jpF7;X?)6t8n@|-+);g5p~(-
o^j9iP5sg~!>1h64%F(5|;!b{X)E^8t17PGL)q#n8h5C~d>Q(*`Y=GMW@2seGQ-
7IK$#Aek~e4bNY}(>E=GbIlusLG8E*Yo*I`%TaAaOSa=Jopx~*mz$<pU%@xS$9&a-
tLTnUp;|d0!BV_oG${0_ym7(BAxZS;Z@K0GZIznH6TaxHZQWfT_&$OV#iYdotYO#;GzJ%7#5V`{%Ud%g5e14_Js1cq1YHkx6+w&3TCvil`K|rUmbqw0H}_^T
P=5*~UuMgg9<5=|R8^sG0Nc0k*Y|P(Bta??1I__yn=DL0%GQIq^%?^NWA%Gl=*#Z6&88n>xOtO!zgG<`0|$#fKH~^cgDy6zliU;bFgBYsSHa|3Kci$v02!fa
aeBPk!9Vh7id=(sf#ubt!U{~MXOz=mKg$x~IvPuBP^KbLRg~Ufn~<gy&nn5a2?oZq9$euz@2r#kq$zRQIIB>r;9%lqtI&x0nu~(in11p#{w{!DxSS*}k;$X<
TG6H<`C{SPgJo)u4dg#Eu>82FwXA7+bPK`fUoUy-mV<tCiSFHzkn`jbA1}QGXlc9v7Jim5JxwbLm%pRS`#C7IZ9T*ajMw@EEu!G?^i!k-
kk~r^9nMaJfBod6Pd;73M1JwH{9U)36f%AzJl)2}7tdm`Az(-
#SS>6`qLFH_I~LJ{k2QHgm1SQRM2K=E0Uq3kP*!?Y{T77>*|JQll1Zj37ClxvnpIzWK`2P&!*<PiVS>hF(Nltzf_Z{5LqdJlhqa^|r5<anH;tef-
=u|JAap>5g31bc$`IVYYW8oNrc0#uA}_68WL3nAxsqqGwijB;>&4Gpsaq^_CYBC92ez5u)01*2lxN?{IUEWnh1Gt{=1A0(H(<<CeDHaKq2T=zoFUuc)4~?ju
Br;y(8uFYuBArD3H`4%!5!Kpgb+?dI1P*?Nfl}Jxm0ptQMOtH3mF41tGhuK3=y#mHqg42NEep5**O76Y~K<fR<Byiy3i2jR)l%k{pH20*B4)YA?4_o-
S>a{x9|V<9sF-HQu^Tkg6{hMZ-0}IT@1w^Wr7hu(jTab;A(X(L-
(R`uN3zh@T8F2V9;z5jC``*Fm@p1BjQN`JA$Rd5F*raBqk~9=Y@kAvPF24$GE#*$V25scf=zD_V<=Bb8CSKkd@0IniW|VSwW*E0nlO_Igkn)OD-
rJNp$Yfh(b*{R555ZDbNqWbQv}$T0TIx6t5K#EF=lEi9`Y`o{bKi+L5(dilrLN-LU|)T}pTZtJ#M3uF;s_ctjfWAS6T>?CUC!kl>T$X3|PijRIAZ+|-
x`+%~B&L5>0yPRqow5Mdi;E-_2>KkRPdGQw$FH%stu#Z<Y-l>-`{yjPM&<h!VXU^HL89e9=5Q5X~86Pt2FJL00k<A>{pp7!E)hv1a-
oos9Ov7(O*(O?sYOrxHWFW`hHNC*nLz+64vGD^Wua6*FX;r@t<tMd!@J1)D4Pf~C-
$OS>w@I+y7N@SB1&^*da1ncab2@UkOCo>qp4^FT(Pc!3AfgwbT?vtmp1rC4G81N5ez`ah`w8VAO6U!y^&AN(F;*e=F>{k+-
@jS(h>Br_xU5$cr)B9l>k<0w*EgUjVfIB1&O|4}U^7cYf73rl&;!yB$$&kVTfIEv3|JI5+)@o(mg2{%&V<C`_*|sW6k4MjoMUuo>*aW%PygfnHbzSDL>2w<e
sD?=(ua<Blxa8__5J{qcQk<exFc~J(<EH_Eiw?ZeZS6U38%XGEsDZXm5VR#j@I6Xx(x~@;_DY+-
D>LE6J|P;62_8*rOgH#hu}Y%KvM3m$Wc3g06T=Om(lDzbWSbp!Lh$31!qaN#GZqZp-eR_NiPxGIuFbNLe6#JXhjBPsOXr8gfaQ?DdOz$XMVG=%EtmxpB?Dot
WIirLe9Do2E=>uVTVM&na+Oe?7Yr3Um)#GM5Ue~Oc-
g&sozPrf@S!@PDRCNx@HuOHpC${;eMM4&Ih%HQ41%1Cd5}l2TFn?X&5dj{ET^zzIRzoPxAa8bQj%6Kco|cy(qt|vR)uVs*t6iIu{=~c5fe&F)#TN6y&F?Fvv
VKHC5xFVSVCcGWD~u9Ti?qRbbHO=NDd21h_*Z6lvusSsxTE<ECO)?d}_lfkdh{P*B|m~(Ja$eM(}3XYI;j55G~)b*>I3L1^Jd>z3+nTeK&CLJL7xb590eMly
8dIJrT5<MoS+In3|K3LR!tVyg+5A5epZ-99jQ5x8NH$!N0EF)-g-VU^UovWRy!-
fIaR^npK#7(8W<nPU5Xur{uvD3K3^bYE6h#P#(tM03N662oN13+$H)%LWu~K)3mByT-GCJr#b|`SPJ8Tz+%Z45bWqOWC>HZ;1^GoaHzzXnO3j;FwTLUj1>B+
7jU5|!o@Tn_Mj7xGEtFv8{|bS4VVQIBi+@MD<~j!7zKlmrm(6+ay+TFN^<yFOvf}pPv%t4BP;UI>Kr5Q>Sgyj%|(UKp12FNJR*tV4|j=0;Y=87;zI_X8`K!a
Uog==1sC5FP!n-gl6abAhe*)w>Vc3OsuRsqIe3OM4?&<p*p|$FhbQP=nJ<!^<x7Z<nU<X%p*nfL!qdM8n{0_jmdpZs(v<6I)1wRg?6GXJ?+(8XNp^-
@heZ16nCs&_SwAG-OHMai#`sMwOck2zw!R+fTb86?XLdxufgCbeo+SthTTVDxc34J<da)fd$5pnh;x*Z)^|TJL&1DKF(A2kcg+P?mNzoZUGRm?1`9hnaMw?v
<amD<!6C;V<z$-XTP5n(H_G^!t8Vy>D5sQHHtEs^dwf*-Z-
24=<Ea7l$bBCF2jl{aaNgyGkOv`t38PViPGA7{o=u&Ak9f7imL>n2}^P^dsS)J9%rB)#Y{SLKLr)0VRE-
}@gjK%jh7Js>n*OW{}2ZcGRFtrtb`7|vtpym<gUA)#`{cxsYiEU_6WSv@MgE5k)+)Vs4$<tX_e~lTt{SC*F_Z(Yd0ar6D(Akq%@o88Qj?L{=drht|^Bg(!KX
5@N6;Rg010&b_UNkW>C>*6xGE0jo#7VTr>~5x!k*Wm*<~4bu1pEY1mI!Ije`EZrB??X{hnP*yJI<LYQYpGg23Gwjt|=JZ6*DTl7qyhL2Sx(0$S?Jx!2DNamk
Rt;a*EF8&r6%JO5N$V`1l;UErNM!PVoiIpWp^eio`7l3n*(dYjPxOmZSvp1xlhP1WDutrn-Jolc+C=paE}Rp}Kn+Dwkq84=y4&8-
&xI)a@uRBCN0FG^z@O*_aSMGR9EW#HrDivBQWRgiyuARuv|a2!z>f<nL~H+`_}q^gz=HUp;ZJmKlZmlsDgN7+Sbl%qvsRoN;_biBe7PuAGQ!0s^Ixyh&hiW^
lX5(jn~F7aPZ#90hB&P?gQ!Sd1?x!`-
zX&5Zdei1m|Q@_=3Pt7RS&nYBiK^>kVf@gvwEp~P((uaSCyG4`ZdYu;>Xe0X_*x9UOhi538X`}jli(ne(y(K<OyxZq1j&wZY>y~Bb7PHBzKNhP2{Fb?PsI%r
SfScW!jYvStNLQDiR!H4x%;|jkLYGd|<Lep{zbniWE-)}g;BujNX>Vu0Rhv^;JV$Y;-L??T+Fr+$O7h>ftffB5G2S%`|-
afCg6Qpn=(QcAH+#I%>cDp4wV4Od!X^+VpiW0;^6^8v#@tpp>p*~upRm)7$yP+a;Wu3L~$w_^0*wPXfD+`X%8ir6sgv?f1yS@_NlXvZt$^wOR;q?H+^hnw{t
t55g{$NEEC|1Mz`lT+FL7AykiXU>gL0MRrAdal?p7T+o*IIa>N^UJL<Q%OAF*KQ~#%Zm8L{0s!0f%={vOji|;wP>A-
dg!n#hPK9AmHvoGrCodH~ZA^X86vF0M^S3-
hLQ8tu)wWc|t6Dlm2(3G3m?#%D}0?5=Gcvj5Z%@`f9fQUaLMq<Tl$4Xx1@RmV)r%5>~3$8#${KaQg6GsbmWc9g~7Od)<Lq^P6vLlpQ3Gf{%+$Kd@qRU2{7$>
$Y2J#xQa7|3eY{e*fLyQifky;UAa7?~7hej#a#IA>v%`L@+0s?Y%YC!3MQA7*;}vifpM%?x|^@*vSsvRfm0<l$q&^n}H>QlT88aH2IiDaPWNL3B<Qc<$LJdf
bf`ION~Q`1qQC$QY*8|V=<UhWmuDqB{YqZvF@z5MF4&$eJrhorI+-
0)nSx8Wc8rcH@)Isdf5ezKDAS<0Rmn`3w+?n!#PZ0<a&O*&Q#eu^JZ=_DdJd10XxyoaNUk|T=}m6RQV5@s`$wWcyA+MzVtAv{a-
(=inWYCoT5M1dj;D>w|i_+h;KOZM+b5l0$j^ElF6ysk4-!{To-vKW3_~?E)rSt@K9^BnSa^My%FKXX(=$deFA@uoslilhyd0Yx;#R28A}o8DxLRzf7wyVQ7k
tMl}348^-bTdnyg(qEv`fXF1t`sT<9a87!(%#&T%X;9C@_#isByGl+c#q`GO|j^@0O^h&_~FM@Wm)SVR-
#OHLzNX>s&r_h5Cj@iK)?t|A{xJsQe?jq8iXNgkV>+6~WV4jsrRRBlZ7EBY@h9hW}0IzsYpXUpCTp>nEFA43{M7Wv^qcYKxCwMPrY;2Se#>Jh@BOn#XWB++k
!l_MmYF%xEVoY1w^6J6dUK>GRY(~5X}-|LLNVTtA=f?$@K@zI3Vk;3<%5UcMQ?EkM6zW50%@#7mlN3V{v@|w4o+{e@VlG^W+o}?3M-
ZwW6i=!%M(URDQ>@Dd>cTQhVs6ETIzGA#wcGNHy!AcVqWaxi!(L<Zlz-z}7c-3#41Qf`<6AGYO1~%458*pOm1Ffb9FpWP-r}~JA<R+O;{~HqV6T~KM-
4V!Sb?%SC2AYAGOb`ckEUPvw=@eY1v549nM1jdkid{)_Q<7W^99(yBFevtfOa-RVDWdb#4Dz(F4lV3stuQSLZv?4Yes`~xF;bs4N01sc^fMkp0kDC?*cHf8I
qgm=)6alBrT`#$YE4s{NA;?dbi<K$m5lKT+@kqZcz19B@5WUsy<anGQGDL|G;YyYsKXs;ALbgBx6X2n;_DM!s9-
dbjq$rCkIU1v_!La;%_a2$@l;xvN03g+;CbRMg|%wp=>(M0>5cG6BqIaGa68vc?kMi3%3wdvN_hhA=S76tGzccnxpYZ`dhw#fZ8eSNH(2|?P`c@n4fl4DeK$
g^r2igLAKGGLYO=YySHiX+LvXk$>n_5rw{0z5sHJ%iM}nQ}l^80$mrw{GG74A)<L81r7XkUX)z@Bj|Ab}IA*ff!<l#cvkd-
0rtRl2sh6v955{gqyKl}y`HXZ#!5RrnYqTE&W({}?To-
B!@Osw>aSZl|{z&r>eSQDvBUlx}SnI9H0ZBN0;B*uaj<y2GRhm?2==`k~$&pnm;8nkG_fla@4s%edu?0fFzl9%iyWJ`9rX_x=pxyjjf_LB)ID^+dVS7YgfoK
h{i78qqiG{6T*pHP`I`o%~1TaiZr7N`+VmAfY>f1aor^u6=jZ?Tb!cy#_`+y4rk*}qqtNhyt%mdUK+1BzZxJ5QEMgmDvhLrdh*bO!N&?-
_IXIuz34_5NSVAewSKNDDf(3oY2M$|Y8+hGJo@y%o-2+hM;+6c<qE0VUTGE<t@AX6RsnF|Huj|5!CjdE{}>g~DN-hKOCA42Jh4l2~t1Im8}Sp+^`?wx5q?Xa
)XFCx<+huHYCaueXy6R0Zs673m6QiFp4ml+?4;^K^7W!C-ouPphS$?S9Ei@Tj(zaO3}CXG++9Lug9^&{{+_Y3g30c_{H-
i`WcJBDK7H3#t_jce)gbPLm~2LBO0MB*f2fP%!|fG?OZ4pT^E=1T@#m9P=$<BJe4l8nAp6<%V<*-oifVSwRi%*h^>8_MD1*a?VPu)WoSse{Q72i*-
IyOT=L}F_UVIsM#<xnmdcH(t)(9vT4t?*Cmue>oxs29Ja&|)U%I~5~m!O&QwA>PUN8`^fPyBu7%rt&$ih4?2%j{Wrh$M?L33J7lj(P#V^ZL>c%nA#=dI50s;
I8qK{{>Nn9dOm8}Ll+8M7xGOkbGuiD_58P41+?bLz-txDlmX<6x<L)FtjOdTQ@6y+2Hei3l)<gelzCxCeFq;^u<*_2al(mhVjs`zN|-
2Yajd8Y8xy8te#DkeET{^+baEnjp(FS#^!g+KO-o#tsG<GxpDqB0w^(!^tBuCd}LH6$Ka)|zz^%0!j75_-
o<S6G=ZnwCtf;K{=0Belpvb0nn7C?M9&C&<jIbx-6=1~xi7Yke<X-
8<olxcLO7?5Or)+Tylc8CI+!oBFWhV$#TEj9l4SC<H#!xP~H_@nsro)_fw7v>K7pOKbWho5pcN#)c}ASVN&8cbdV-k6B!tJAo}Z4I$YjY+qxBqB4aPyykU-
u?%AMp8?Bx&{0AvRl-7*vb3Pk#u&3p%_JUh*)h;Jc%9zOHLEvUD5ZSBA_ohZfa*sYxz4t7l$=>efIXP&Iwh@jat7<fWYvRtspBcA<JqPxu{4+bNY}-
)AGUVyn*MNJ32l9lNp#O;ycQL1F7IryQmH%G=Nyc{fBB%_9m%-
RlK9JxU}BkJrs3~}gY`n>yXbO+acRF>2I)r#A0j|Q%jn2JqWR(E)<)fRo&odT8F`6q!QDqZ1-gG04$1_*m{ABOc>(hmR05C}VjbnANsn;KEf5&-
FhVi!wGr2d&zQsTwGXxU6NsEO0OFC37BHp9n>(gPpG6!YuI^>`xbD#BHpslxWpqHLrWoC?^TT@Ryn#6<OSkyS*t<(38Tw3LvlxMM1e72wtm(R(ndbHivoIlb
H{n?E7UF^bkc4_U6vhH)5+G|mYLZ`9YOk02W8u1Tx|LM*tGof=$xM@S(K&uG7i>#{TA&cX3+LkOY3o5+go_OVyjS~tK3FIddM1UK=b~^C*#~zi<6K5u)(V;>
wEt7Y3xfDGXpFIxMaV1c;~oj!-
Ai^vH8%AF#;Hi*Q~pHzlAlbnSsmfnB<w@R(HAS)3QZjurY4z1x>xr6LKnECpXq(7m}0M~*r9x%DiXHc19PtjtTeidg>A@ni3cg=2vrf0<_FCA&wC$?3z2l(D
M3R^S(N{6O@#+ZybKi<Y|r~e{_>C?<%mM^gZjyp=_Y+yi@`Z?q2{A=7dGV=#!*X&Bg%#dukh9VKA`oa@SgG`am~yRA8!a|sev{O98P{t%CCWAxAyYCvoIQe7
z^rAfa7=#_AG<a{2TLmi#;8$ZRtV>6M#}87$6IaXYPlzWQ-cr7n{JBbPMJI14+iMgbu(GRF{5>$#s)Z(ZXOule~yhvNIl)iSXT|KQqJCJm%;ePufD}jdqP03
OsT;uAx6<IC#Y{#SySk=4QCT9T;%m+v0ZW25aB3ufOd(xYA9!4wA<LnZ(Qt+x9By*Q5rw&3wl4ev!1WMTb3hKq$KE(#Sj2_3i|C$&;0|Br$MQN*DkPe5_G}!
thEjl_p_@_Pm4uG7t(ls(Z``I+{a?glW{FSXo<4Gaf+cfv-8WZ~@bBIy6aI8Y>4qY7*DD?8-
zqMamnL#+I#$38^W|IYEMzoY>8@p&nWNH~|O8#FOakdvP?MXWtJ?#)=RxoE_17iF`T@pJL_JG0=1jV^FZ<Dx@%EL6-
vDUn^eu7@@4s43uj+wKM6pwxRyAI>gxF+5o-Qz{<kl2`6v<=)8jJC{-^ftsQ4iXK~3PHyFNbt7es)5W9MS4?DHYrli<-
iV{|A1}sLFYqn>sqzY9(wqIEoulCxi0;~p|w1Z}6tnB{HNmSdy7p?=4axAwIL;AKS`e6dR*PciRL*Sc{^Zyc;H%C>w#JF=ThN4g(Q{PX`-
^Pls6t)0c6fTQfhS@FBwJRqosf0gt5GY!Es6|y?a{A+XK7lCKT=^I-
ggafn)C@yE&~sqnLqOR(y`knkY*7R~u7U24kUSPO_AZ@_UzB>UGxPhy8D8fpq7DET%X5m2!oQ<LA(buPlWRx5o1)05dSw$Eyrdh%0oQ7P-
%>>k?=#*?LPg(eKFq_c*4sSeJ&LncKM?GucDpt9epkI1k2tVI3hpNpB&yd~Y;zo6qV5<a19%>k@1?#}+P9n{?lQf~XD2{mvva{(#pp=Z$K5rwJ^=&B6tMDu+
GSVjh!HA@m8T&uBUY+034IIs$4paFr)tyKPnCmtONMn=FSe{{@zoMph1^C+q0il6OME6g_X(c|xrG5o5zPN2dt%gd%;~96)nJ4$zGie};lw_9=GjQaD2xF?z
$v4GseVdwD<RHx8rKYj8LgH_+Uk>Vzgz2xiT2+1dfL36L8VySoGrj*SFVDRep~|wCB}pT?nL`Nqn6Wc2fK=F5uEeS$IzxLy0l=)*KlMv2a4$6zKjR#T-
d7E+)%5iv@uN9LZJX{4ej0VN>A9Ic839P2nl!9q^Zjr32x@;ZIb?kU_-as#E713;>WUR$gr45pv3h?onpvVjuk54l}lE^{M;W9Ws9bjVq6XW6~&YxV$*@J1o
lP`EP^@KFeS(dV5Esp!Ol?OlhBduWF|)RiHLlX7@W$ijA5tJh?N}!M~yDLg-!G)l5IUgTI6k(EyRbN11-
ikXDdit!=R)jpr^!x)`CKPXO5D3DW@wo+c+f%iH9Il4>SC#KN1J$zcbIJ`Mm+}{wP>_u3gw;P^eqcZ=O2c6i!kl`7D9gr%o~7C>zvV@yHB`Wys=N^<7l@Us3
^G5<%m;#Vr77>~&tc>rNQ6e(47wDieSoIb$5QT2$))>)|&~hx$jxY2|EgR5ie`HuH6KxB)n7f$>m_@QmE@h;o9HvKtzycn+z~DDmQLn6P(kNsIVsZMFfJ?u_
eoa69ScVAvX}L<v0Lvh*FFEz_YarD06_NG*!II$3E}Hb7j3TacOSIRn=_Oo^eopip%yI2Yy}qkYFkO$9CexJQZM=B{|{+6!~|`8d%`sik{<93~QbPX>NrwZ#
)e2q811@GJ40{q$IPgCWpqHQc0`k(RmBM$(i1>~~DU8uVF0AUh@~xUA!mbKQ!v2^|PSD8kx(Rf8;BlO%)iJ?`QrymL;5kk}W6PN$dMpU5h;pL4BKxcqFj+J5
6^NH~ugm{wZMgV}wIcOfsn#7dOWMuiVZ#d@Ej(>c}>?rb!((vEX6hl}}7x*g%Z7GUXV_KPSJy**hbmLHCJWEO{C<1%LZk?{k}o;{p{s!mNoWwU!UM!e(?rnb
0wgvH9niAiSYvj}-J+jT5aG#eCxSR*E`Tp-
4FWGO|+iae7}0+BRWa9B4sb$%3bG5B_wH<PW^WBt1lO3Pim4Au26e%*v1J9BR(6I)t>Nq%aa)_x~0UNFO=kN1+jB(b%!iOHxq^&vHXp>?Yu8qynYh)fQ8X^D
+=7ZOMDHX%?oB3%LRIbaq>d9e?OlO)4Ki*(G!PXv1K9D=VPwGhF+55SdF0>^SmrAY9l3LTTQ1%Tb4aT@nXD}Bo>_0>d*D*|m6HRH9U6N#l!^s>L_D=?8TN8#
|%11lCqA1B~X%T{SaCnc*{XHGiDYNsUnP%8N9;3(|-qke*lE_M|BXA=hX#95f}70&)sdtzQFnK)$~F$-
s%2advy&!_Uk)<a5w4dsi*2GaLVND`?U##Butx}tljCq=->Qaj;TowS6NtvPW45@~UpS#2r2M?0V9O(!qA*qQb-QJ4!kUyJB6E=<*BfVO^PM%&~x2Kx$ue{`
hrY}Xyf*iQ^DQLrVAF4<LJh*?rborRcYDh%_o(!`2X<K05c!Q%8Z1ea<yT48vkq7}^zN<Sk<S=%H;rqT2pPq8xnR30%gDY!Eg))?29uVAQ<$r>16sy6ugu{I
|h%E#fJ9<VvlL)4_zA0tJ^;|$JdXa)n(qnsqi65$x?!X`o3*h3EkAtk>)RP?F+la{|9i*px@L8Yj7q2Uvmbl(GOGnNL9N-
}q(fN0KK%+UI7DTYYEd#3`7jN>6A8Pl~|qhctZqnzTWqy(b5=(BR_bd-
@hxG2UB;U>bwnz0_Am=KVvrW4rYgU?`bfxtoX8by9FKxFjpr%(s^nOTHvbVe6s@gfP#u;#Fcjzq5ucuF@wuWQeg7YZ#ma4)dcgVJG)n#yKNc|1F^6U@P-
yGWZ6>jwDUT2al<<CwZYlT=zT5SWySgdI;!Of1wX*Ju<s&ePw_MWYr$MNuTlLs*Un%V3k<N=GfMIC+ck@#>`|3fU6ov8Ym6gX;AVZ(9fohZs6NRjz3rs$qyh
pbRXLndk0FCq;;phNzL0N;tKGCqkKA)J3^m#$2oRQK=?@O71~H<F-3fYND#-
Cuu8Hq~syqs=Tenv+(7Nqo<m7sHAUmgGei*3(YCK4a!0g_vCe2OG>a{uLIl2q@`>1n2xSY-{OVq#~OfWNxXT%`~I4er1TJ?@irO)Gy^T!t<G=STr)qNp2-
X{PpMs!R-ge#E-Nd==Yb3$M1$zqAvbUJ0+F&@y-
<*&4S$;G*K4wS@nDcRbHyXzs~Z7P8O}su)LCpQ5Th<4Nj|#YLRO;|y@Wa!8Iagwv=d(~?F?^f=?pvP2pZ2AP-Atv$FB=D*=PZ(EycZAPBBFb+j$DaYtF(9aL
Io+WPO;z<DvCgZCXipxua^0RkRGY*^Uj75(QX@s$2vsod^)g*;*1ih|b_;m-
BTc2H%N6#I!`yjY8kc_qGWyZ2LjCf<pW@3lGwXI4F}%W;#C<H+;|z^oa;aYCMgT?tO?};QHcEX(e??Uz$`+@~Cr!Fl5R+ngZq$ExfVF`bF1|i6A3!n6h0>=a
12;6cFy=$i^{q^!w6EG2@avzOXneCoqZ?X=!V1XD}jy<cy*zUXqMKM%7hJX=m~&Oq#7v-
+BJ`tW07Gq6hJsvWuZ$44FBpcu|Lkj<I`_R0KvH(LCfMN!HBlTS#(Ck8Z;yF@o*Q1g;?P$qp%+r<4TY!xgM&5Ry(<_Ylj_3?xq~EcJr3OPeh0K`>BrzCY^O_
-vle)SR^q!f5Sb=z@-
ng=*Mf1_N{hcQ_|BQn_Wk_3>WaC)O5d*!^4Vk1{i3nxZY&Sykxv9@i&R2&aJrMFd3QQSAHvC%KAmP|Z+R;MIM)n^va9>q>^kcAMdw<{iY#Zid;Z#K|+y$731
l1;QP;$q<)M5iq`4FUdh$GMs%;Cg_>6>RBjM^E-H$Qf9CzRz8x1okt-tB$|YX0hy45@ycBwIFfqRKctHw)k@Nx>PR~pGYgGG*UO{-
;8G{%MaEM2Gb!{%am<aIXUdaf#jm4*sceByUsmZ`y-YcrLL!WOd#f?^64<QF^~`HO3h~<9M4q(-3!HoS<A_YtfZt@vh_z-C7sMV&nj20?GmS-X+Mm(6J_-
#QwKbq!sc<v$+vObK1*oSg4!bxP$9ZY7M!z8joINXkFO)$)bSV0QB}>>vhImcrVQopXc@zRSs9EH>=S7CgP9rJq6q4f^!mX~x7J(`_(iIgbih{E7gt|pti-
c<$Rh@5!a>Rg+EGEHx=D$5)E*B}em(+735O+^F*PZp7aaT@Q9$3l|nn+aMR^nt?3uk3WOL39wgHfIqKT4MYR(RUAN}!{2oDUQLRa9xD{HIv4SgNr@$8ysS)V
#z<%t2cp_$QwHW6oMSF-zOkv@5K-?M7h#{Nv^Gk3TUa3OylV+A74TJe-TR0%tFud9P5WhMzb+s*dHmlFqbVL>!0EULN!nJT>2c_pg8a{Y4gG@n?p~6LU59F!
~Lx^7r5Uo2@b?UMYY<3QJK_Jt@B}*Y~7(20U;~eJ=};wXJc|1nCNs@{s91et@NY-eF|wIDRIkt1xcFhAW(4=Sw;J47;YW#ZGmk!w$x5BzvCDn4)0cG|i5L_Q
S1rss}soAUd06N#1UU!5APk>0Za?I%$lRn)iLpGKL?;4Kr{#zT)M;P8OIrAp$FmVUBb`+fc=+!bms7$>S30{pXVK4?8eU?bK7F6>Qi9OO;ufvs6yl74CW@%-
5ogID6m(buQ<tcV?v%WU*KhX3=wN`@EMOBRHiK#iDxMtPV~)ZG<6V^<v`+Fgii*82{-
F9(4s^)`T3|hV&m<WMbf3@Sp68lh{Stq=6?|56!@Bwo82rLo3fd2}xX}`}10QG!a`u`Vm*-
UL!{>3KPmhqXp#p@)+$Qb0v5m5U*P2D?yc^$c>7UF47Yu39uCR6Ek3^_0GshsZ@!gDi~Y`zO7L)r_uKiT9^jnwSjVA<={0-tM*Ur_&H%>qJHFf(Puh-
J~v9Hg>_YBUtcC@E`TB&CVWka^J~i6d)KAt{2YisHBu7{RBT9zAinzwbzIu@QX1myB-0jH(&WOBh2*&;2T;o5Ej)!*ln@h1l=iMtv;W1Nn2z}O-
|;AtmgQQOZsm<>SBMSeiHtQ-
{eh99`0vt_z0{POLIPP=?wwIO9!sIOja$OHmVrAlmWZ0a!tq9hiiPV`WFpo}MY^WnvWG>r9<8w~J7ao^i&D6n1S<APhdyp<p^sOScD|*}Gw+lJcG8$A?Tngq
43)>u6B-
5ey!9Vh3PbB9Tcr1nos;2^wJMVMl(!tPQY#eBX|)~iV~nC(Z+BEoD02*car|ISTKy#FD%3#eB$!(@%?mTqfo?@)YdDb{b&gtOzJ9mJl4{}{buarCBD!2^6~k
9nhv7}3G(CCIDWL;3wPH6v)Xq^0K933*WY8lNsUQE!{CJH`ELBJaqS|y}rHNP*>0M^q*5n}%+(C+k*s<EzW<paS<g9u?hH2|>XLV<pi4p80GA@(BZ|-
;Ag`La+XRghLm~jXu8U9)-nUWMgiIFkQND35HdrC_1g!4!A6upcoTLCH2jNvu8&S--jYAob$8qcC9y2+w@b}kGZG&fIjlk(t_Q)^IC+E1}eXc1HDOhfP0T;Y
t1A%>{<Jqe6O3L%aZ8)sqE4hUsX%!CBRkdlW^6^oQGIo*+ls_~7VYY)6H9Vane6*U_*!*EAsn$|y$Ji%<~<hQmUAs}Zh2TJW-%FOc~?pDJ)EaoJ}9c59-
A!<xqZf_)-Nn0DF_?lyR`K+2{1PyV8is1)lz6-NBmJBo6ZV#%E8lXCGeUuP!(1n_>0{_f#(tnOP=@jNo7BORQ6eZft7F|!WN0D}d^AKG1KHv`&-
j=p`O(EENiuwfGk{0(-
!#x8ODWj#<eugH+I&2c>lNvrWfcE>XaG_cpp;SUanFDfM%&PybMYhtjrL|Ew{JZ=aM^H%Oa*`WL6}(xWvy=tk7<f$!SPc$CrSC&CO8PEh)&)6*hU68kUV0JF
Os~ZImDRMfFjrVNLH;AA-_NEOv3ct@ii@S_t`{K|z*(djNuFle3KC<Q8gNOJ87J`+ddDi|!Z0cf+?hnwC=H<|0brk$y;c7hu~Mq!7qTA6m8BjW>IZ4sJS73U
Y1c6MjCzRt<Omfj!wHWxf|%d~11PYL>@A8L3^?-
)8R%FZKUZ^zJc5fKxeRABST}~!QpVU(Zw18Lv#Nl?YWEqiE}+Dca?B}%YqFLWVBUJ$Lh^|i7oFkpqDCG1!}X2wg349Uj8t@5nt;JI+h_V_#Pcdbm9ZaSDEGs
DVUhU5sCCT6lKa^LBI{tsq05Tugx<D@HDHCHqgDhn?s?LVyU>XxbcV>V#$cWsv?HHVAatYH05`73S<)er0iZP3F?rXvSC*6~Ylhzu%N<tIK{x>+7s1ZPIH`g
xhb$KgYSinEd6g$7cb;elVp*?lcgt_C+hv-%SlW?L?^u5DG^RV!!<tBdr8vv*eeve0pF6f(tv>nalTVlM?vFlp<A8}-x%Tn=qWUbw!dj5)AMow}m@!iR-WTn
n+kmyINvF&1A7GgOh@=7o9ySF);bv0Xy}G)>SX(m$b^|XF#oN#t=<0yp2g7Qa;eR}UNz0vKj4e4w{|1h*WQP{UQWp!kjGlqDLQ<(>#h-9++wmI#yu-
2I)&utp#lZ4*iz)%^jXlAeQADufV(Tt!mwNtmFC;HPE%qeDWA|~cT><GaWM%TEoe~sxc{DeD!!~)n?vnKKdSbT}>~qOjP;(Y{{7hJxXG@s^XM}QMK$1#qYBq
`br4_-G?F%BfET0KGCwpu3K!%MX4w~++9r}*M2QGzrck=}aAyp6rB?(WVeq=Aj&W5Jooa-qtM=dy!dY2GvIFqrRDLTn8(IraCGO$cgH2ZqErUY=7+vJWj8@%
!$&@vBNh#kD!G!w!rg544yZ0W!_$i%F-WA9J20tR}Rr-=Abp?L!R{59W%$r+zEm;w_EeFIF(!jG>&y(n64)K(A;6?ky!)f&ku>M}LoWZEsq*&-s4&huym-Mn
5MHh_f}knRg%G-gR)kg!mOBA@pa=oi{J6UP{@q7_+GeCPd)xg1IAMD5_D5KOvSlY&~^A;N5dTi8FYzFvr~q%6}3|0#x+-GM?s-
V#;#isR80o@T2Wo;0m2k%N#bna$1fesE(6+yLrBZ@2?y$_#!+q-
qUkyckM<Zp0yy$hG80m!};LBXiR6`7?P;`i;iSMBrB1J@i~R%A#%3HJ*;4vH)q3H~J@5rWem^s%7T2gB=PUtfnvN-
r*?qbNUp$Jn6mVHB!{7OB*vXqDc{ucso6{sSyXc>sAEICOB=r-}RUl)ZiW`J#Jyo?$A3{NfRq$hLAN7-JTNyeV`I7H^!N&K_JMfpouue6G<qdiV)=Y3f8h;-
xu02Y<Nr)=pR=<>O~+#O6%Q-y4VSYOr8hzy1>F4pMf6|Cfy*Bt^+C(OwjO^*8}n2Ikm@>uM^*z@~m$($S~I`WF|DkUFb9PUEa-
nmV!fI?`pm0+!ME8E@m<@&4ZByG+<Dq3h_`?61EGmx=1CGSI|_2*4)mivpGFoz}0dVX~W-^*iYu-Zh6E4X$z{jfLb_^MphyMGU49TRnp9iM^>>`kM)$SWfWG
D5pwkxixML0B;%&99FdV4Uq<8Y{q(e#vJNwE>wFf;ZH_Y4MdlGk%L)OGn*dyuMc!ZxRPj&q1_bKp7fA$d025lalFlVl6EB4On*z0;VKEM+1t=+}x>b$nvYaI
Ih7l=Dih$;}@xIzX#@O_Upf+q}D~Uv6YFD`!o$;g5<2!2gO2hlIv0lXr--*4>a6vc4>C{ZtzrfG>EFG|CaMjXpIuHRjJW;|rvPH)dz<h)to8<y7-
Bq~j4H1)Cf#NMJl3UUFb$~U)JHv~{hd=WZ?26(>MroG_xv(K}tETn`w@260<09ASJ-
`s8xEWPoQ$S>LITqHEgB9r_SV2~3K5Cn}{1x7?5=T%xL^<2UwBq}NgibXt*U6yqKO8-
lVZk}kQKrWV!Ho+uaUUXqq5cu=ZOYImj5~av>{4b!D%0<X@LJ0a!Lx<|Eq4Z`5gG1*3Ih_q-g(1C!=f@#!>J3a(T_}na|6^sDY}=0NZH3-
PeVacJ2u%RH`bF!mnfYCgCzThplt@eEQ;I$0*+);*m_y})Dw$2d%G25@jkKryaNBJqfn5f1F1oU*wsnR7@pxT71Wh*Fs6K7Wd8G{yuBaeDEh+Boqyd~iYDD{
1v+ESSV~$%hoaN_tB|+!Y+9LZv`Q$tg^2-)h1*FJV4KTbL#C;gh5gvH+a`gkSs}(P>=&0mrQu^Z{8)g~j<=C@X45q5EBIpkv>)<@^A-b_nT#a}U0|B-
)&)=Wl{)_91PML6O2MW@4{eKh6I-^av$P0eG%fwexCAO(L<)#<uN3nMHLVnFt%Vyo!JOplpHhUXq2-
3Poz6EQVsbTYNgAE>q(*^9hSCUT@y~~Pi?9d0@>|}=Bos6Dm@%o9k78<yX=;tH9-
sYL)!|No*^2ELCtrJNW)c_G&Gv^x+fV8R&_*&iQ`<=!8qEXprOUh?)b7FYVZT@US@=_v+?9*$`{?y%COTOKRSu-e^h;Q$Xw^u_FY?H0YP&C5;!-
~}Ws=1qXxp49i9!TvV*k}g^zmf3O?5i#o6jEk8VS4HtTCR`(3zQNw$-
j5_ZB~hi>3fv5OA1JDugWp0z*KT3>&~p^b*5Hf?!NO)Po?89~z1M5cVq#Z#eawXeyk+Ev8C$7-y~$EbTIcwZ?KRj9%fviHYOENew|LR-9DU*GW`~-
{k3|2^M081>8La4yObwtxDR8C#-%ZhTVc)R)lww0b`;bEb#3ew>vYIZYfYn&0vkLsRE}J)Iv^E*6xHYEgW_%50$<n37oC!&dZbWZ5R@-
@`yO*!4BcB3CwPk_&5#ZTw%NsB94!@q>>Z(sX1e{s{IxO@aV?~N8;rrMAxZWDHMH-
GMoVP;p6*dCea-}Z9oU+2a+5>rX+$mNv9S9%5j#Id9zZ*Xw8MrIjYn}GTK1$GF4g_F)R4>7oq=gOrB^xJ7EiD$B1RVA%YVz7&7=n6*G=AUY~nLNGI-RnMRWZ
Y4L@7Dw@fU=g%3Uc^G4oGnR&8fWJ~>6uA>%0pUwp=0mhw35BSMNm(8hZeM_+48__~wly&!Q(h^N^I<#5wqx^#w-
W6mP&roy(o3nPrqFDQv}*xY;sx_+*xu>_q@Xl{d9oss`mQ>)PbW3cs6W_drJuQ-
?4aE>282a_ThuM+eePS8Zmb7BDEVT$iv(*T3f!fpr+8pp2@6+|v<*pQR$zU5KX^+{xo{F@V>+m8X=sUhzpJl<mR^I0LDRG~m%27;9~YwDaPpgLNsegKI^IJq
h~sU@K=Q^;PO&FkFechkE4l9OXOom@(i=rDHq5&2G|HUE$|~`CC1?XOsmr4i&p$S&<@v{-
Jfq<*12gNS;+cV3+U78=e3;%2b27Sm82YyveFi~|K{za=G|<wg3yKRwW4M$1^_mwUmJHME-eB1Q`Ja=I6yZVti1<hPLspfZR`IgMXqYSdr{QJ!UtD}b|NZM%
FV3HT{sQYU&AQ^!P5<C5?K+H-
F=?Ji$}$92B;Tn*gIyqr{<a%dpHlouh*kLbK)(Df8?_R_P@jvVU+UT}GP|+dQI1)Fqm?L$Q*9$kM{2%4w;c_JEaf7xG&QffdOqoK6svgn%#_ZVqv@pD5hwlg
G3Amh=4&rI2dSa2DX-GvUc5sf5w9C<Z!RG}yR7Nch^S#Un6OB5gmY>_U0iA4B5}9CFQzttWuvVg+<!`UZB4;1JuYdQIkxzIE75a8jfuYhxtn6qMw-
UmL6|jG9sqCBrltsJR*(b5{u2*a2-LOz6eZ<K>DP9`L*T$0rY<4DhR+Iz>1Y4v{{zNfVDt
"""

_DOCS_INDEX = """# ACMP Documentation

This index is generated by `scripts/bootstrap_acmp_docs.py` from the complete
authoritative documentation manifest. The generator owns only the paths shown
by `python3 scripts/bootstrap_acmp_docs.py --list`.

## Architecture

- [System Architecture](architecture/ACMP_System_Architecture.md)
- [Technical Architecture](architecture/ACMP_Technical_Architecture.md)

## Architecture Decisions

ACMP and KGI are separate, independently usable systems. ACMP owns migration
and consumer handoff; KGI owns governance of representations it accepts. A
future integration is optional and requires a separate approved contract.

- [ADR-0001: Documentation-First Modular Repository Structure](architecture/decisions/ADR-0001-repository-structure.md)
- [ADR-0002: Source Preservation and Lineage](architecture/decisions/ADR-0002-source-preservation-and-lineage.md)
- [ADR-0003: System Domains and Runtime Boundaries](architecture/decisions/ADR-0003-system-domains-and-runtime-boundaries.md)
- [ADR-0004: Verification and Knowledge Semantics](architecture/decisions/ADR-0004-verification-and-knowledge-semantics.md)
- [ADR-0005: Consumer Package Semantics](architecture/decisions/ADR-0005-consumer-package-semantics.md)
- [ADR-0006: Source and Integration Independence](architecture/decisions/ADR-0006-source-and-integration-independence.md)
- [ADR-0007: Schema Readiness Gate](architecture/decisions/ADR-0007-schema-readiness-gate.md)
- [ADR-0008: ACMP–KGI Responsibility Boundary](architecture/decisions/ADR-0008-acmp-kgi-responsibility-boundary.md)

## Specifications

- [Protocol](specifications/01_protocol.md)
- [Ingestion](specifications/02_ingestion.md)
- [Extraction](specifications/03_extraction.md)
- [Verification](specifications/04_verification.md)
- [Knowledge Model](specifications/05_knowledge_model.md)
- [Automation](specifications/06_automation.md)
- [Reference](specifications/07_reference.md)
- [Roadmap](specifications/08_roadmap.md)
- [Packaging](specifications/packaging.md)

## Repository Overview

- [ACMP repository README](../README.md)
- [Version marker](../VERSION)

## Required Future Work

### Data Schema Specification

The Data Schema Specification is required future work. Conceptual contracts
and accepted architecture decisions do not constitute an approved serialized
schema. No data-schema document is generated, and `docs/schemas/` remains
reserved until a schema is proposed, reviewed, and approved.

## Unmanaged Preserved Draft

`architecture/decisions/ACMP_System_Archetecture.md` is preserved only as
non-authoritative decision input. It is deliberately excluded from the
generator manifest and remains unchanged.
"""


def _normalize_markdown(content: str) -> str:
    normalized = content.replace("\r\n", "\n").replace("\r", "\n")
    return normalized.rstrip("\n") + "\n"


def _load_documents() -> dict[str, bytes]:
    encoded = "".join(_DOCUMENT_ARCHIVE_B85.split()).encode("ascii")
    archive = zlib.decompress(base64.b85decode(encoded))
    documents = json.loads(archive.decode("utf-8"))
    documents["docs/README.md"] = _DOCS_INDEX

    if set(documents) != set(MANIFEST):
        missing = sorted(set(MANIFEST) - set(documents))
        extra = sorted(set(documents) - set(MANIFEST))
        raise RuntimeError(
            f"embedded document archive does not match manifest; "
            f"missing={missing}, extra={extra}"
        )

    return {
        relative_path: _normalize_markdown(documents[relative_path]).encode("utf-8")
        for relative_path in MANIFEST
    }


def _target_path(relative_path: str) -> Path:
    declared = Path(relative_path)
    if declared.is_absolute() or ".." in declared.parts or declared.suffix != ".md":
        raise RuntimeError(f"unsafe manifest path: {relative_path}")

    target = REPOSITORY_ROOT / declared
    try:
        target.resolve(strict=False).relative_to(REPOSITORY_ROOT)
    except ValueError as error:
        raise RuntimeError(f"manifest path escapes repository: {relative_path}") from error

    current = target
    while current != REPOSITORY_ROOT:
        if current.is_symlink():
            raise RuntimeError(f"refusing to manage symlink: {relative_path}")
        current = current.parent

    return target


def _classify(target: Path, expected: bytes) -> str:
    if not target.exists():
        return "missing"
    if not target.is_file():
        return "drifted"
    return "matching" if target.read_bytes() == expected else "drifted"


def _report(statuses: list[tuple[str, str]], written: int) -> None:
    counts = {"matching": 0, "missing": 0, "drifted": 0}
    for relative_path, status in statuses:
        counts[status] += 1
        print(f"{status.upper():8} {relative_path}")
    print(
        "SUMMARY  "
        f"matching={counts['matching']} "
        f"missing={counts['missing']} "
        f"drifted={counts['drifted']} "
        f"written={written}"
    )


def _list_manifest() -> int:
    for relative_path in MANIFEST:
        print(f"MANAGED  {relative_path}")
    print(f"SUMMARY  managed={len(MANIFEST)}")
    return 0


def _check(documents: dict[str, bytes]) -> int:
    statuses = [
        (relative_path, _classify(_target_path(relative_path), documents[relative_path]))
        for relative_path in MANIFEST
    ]
    _report(statuses, written=0)
    return 0 if all(status == "matching" for _, status in statuses) else 1


def _generate(documents: dict[str, bytes]) -> int:
    statuses = [
        (relative_path, _classify(_target_path(relative_path), documents[relative_path]))
        for relative_path in MANIFEST
    ]

    written = 0
    for relative_path, status in statuses:
        if status == "matching":
            continue
        target = _target_path(relative_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(documents[relative_path])
        print(f"WRITTEN  {relative_path}")
        written += 1

    _report(statuses, written=written)
    return 0


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate or verify the deterministic ACMP Markdown manifest."
    )
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument(
        "--list",
        action="store_true",
        help="list every path owned by the generated-document manifest",
    )
    actions.add_argument(
        "--check",
        action="store_true",
        help="report drift without writing; exit nonzero for missing or drifted files",
    )
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    if args.list:
        return _list_manifest()

    documents = _load_documents()
    if args.check:
        return _check(documents)
    return _generate(documents)


if __name__ == "__main__":
    sys.exit(main())
