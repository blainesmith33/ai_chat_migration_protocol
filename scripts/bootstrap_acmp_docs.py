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
    "docs/specifications/data_schema.md",
    "docs/architecture/decisions/ADR-0009-shared-data-schema-baseline.md",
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


_RECOVERY_ARCHIVE_B64 = """
eyJkb2NzL3NwZWNpZmljYXRpb25zL2RhdGFfc2NoZW1hLm1kIjoiIyBBQ01QIFNoYXJlZCBEYXRhIFNjaGVtYSBTcGVjaWZpY2F0
aW9uIOKAlCBnb3Zlcm5lZCBkcmFmdFxuXG4jIyBEb2N1bWVudCBjb250cm9sXG5cbi0gUHJvamVjdDogQUkgQ2hhdCBNaWdyYXRp
b24gUHJvdG9jb2wgKEFDTVApXG4tIENvbnRpbnVpdHkgcHJvdG9jb2w6IEdvdmVybmVkIEFydGlmYWN0IENvbnRpbnVpdHkgUHJv
dG9jb2wgKEdBQ1ApXG4tIERhdGU6IDIwMjYtMDgtMTBcbi0gU3RhdHVzOiBQcm9wb3NlZCBwcm9zZSBzcGVjaWZpY2F0aW9uOyBu
b24tbm9ybWF0aXZlIHBlbmRpbmcgb3duZXIgYXBwcm92YWxcbi0gU2NvcGU6IFNoYXJlZCBzZXJpYWxpemVkLWRhdGEgY29udHJh
Y3QgZGVyaXZlZCBmcm9tIGFwcHJvdmVkIGRlY2lzaW9ucyBEMDEtRDE4XG4tIFN1YmplY3QgcmVwb3NpdG9yeTogYGJsYWluZXNt
aXRoMzMvYWlfY2hhdF9taWdyYXRpb25fcHJvdG9jb2xgXG4tIEF1dGhvcml0YXRpdmUgQUNNUCBiYXNlbGluZTogYDg4NGZhMTlj
MGVlNWRlYzBlZTljYjg3NmQyZTFmYjNlYzNkNmYwMzJgXG4tIEdvdmVybmluZyBwcm9wb3NhbCBjb21taXQ6IGAwNWY4NDBiOTQ2
YzJlZWFjMWM2Mzk5NzRhYjk3MjI3YzA0M2I2MGYxYFxuLSBHb3Zlcm5pbmcgYXBwcm92YWwtcmVjb3JkIGNvbW1pdDogYGU4ZTZl
N2Y0ODE2NzZjYjFhYTRkNzY1MzY0MzkxNzNjYjgyNDIwM2FgXG4tIFByb3Bvc2VkIEdBQ1AgYnJhbmNoOiBgZ2FjcC9hY21wLXNj
aGVtYS1mb3VuZGF0aW9uLXJlY29uY2lsaWF0aW9uLWhhbmRvZmYtMjAyNjA4MTBgXG4tIFByb3Bvc2VkIEdBQ1AgcGF0aDogYGhh
bmRvZmZzL2NoYXRncHQvMjAyNi0wOC0xMC9BQ01QX1NoYXJlZF9EYXRhX1NjaGVtYV9TcGVjaWZpY2F0aW9uX0RyYWZ0XzIwMjYt
MDgtMTAubWRgXG5cbiMjIDEuIFN0YXR1cyBhbmQgYXV0aG9yaXR5XG5cblRoaXMgZG9jdW1lbnQgY29udmVydHMgdGhlIG93bmVy
LWFwcHJvdmVkIEQwMS1EMTggc2NoZW1hLWZvdW5kYXRpb24gZGVjaXNpb25zIGludG8gYSB0ZXN0YWJsZSBzaGFyZWQgcHJvc2Ug
Y29udHJhY3QuIEl0IGlzIGEgcmV2aWV3IGFydGlmYWN0LCBub3QgeWV0IGFuIGF1dGhvcml0YXRpdmUgQUNNUCBzcGVjaWZpY2F0
aW9uLlxuXG5VbnRpbCBzZXBhcmF0ZWx5IGFwcHJvdmVkIGFuZCBpbnRlZ3JhdGVkIGludG8gQUNNUDpcblxuLSB0aGUgcmVxdWly
ZW1lbnRzIGluIHRoaXMgZG9jdW1lbnQgYXJlIHByb3Bvc2VkO1xuLSB0aGUgZmllbGQgbmFtZXMgYW5kIHRva2VucyBpbiB0aGlz
IGRvY3VtZW50IGFyZSBwcm9wb3NlZCBjYW5vbmljYWwgdm9jYWJ1bGFyeTtcbi0gbm8gSlNPTiBTY2hlbWEsIHJ1bnRpbWUgYmVo
YXZpb3IsIHBlcnNpc3RlbmNlIG1vZGVsLCBhZGFwdGVyLCBBUEksIG9yIGltcGxlbWVudGF0aW9uIGlzIGF1dGhvcml6ZWQ7XG4t
IG5vIGZpbGUgaW4gdGhlIEFDTVAgcmVwb3NpdG9yeSBpcyBtb2RpZmllZDtcbi0gbm8gUkFHLXNwZWNpZmljIHByb2ZpbGUsIGNo
dW5raW5nIG1ldGhvZCwgZW1iZWRkaW5nIG1vZGVsLCB2ZWN0b3IgZGF0YWJhc2UsIG9yIHJldHJpZXZhbCBwb2xpY3kgaXMgYXBw
cm92ZWQ7XG4tIG5vIHJlY2VpdmluZyBzeXN0ZW0sIGluY2x1ZGluZyBLR0ksIGlzIHJlcXVpcmVkIHRvIGFjY2VwdCBvciBpbnRl
cnByZXQgYW4gQUNNUCByZWNvcmQuXG5cbkFmdGVyIG93bmVyIGFwcHJvdmFsLCB0aGlzIGRvY3VtZW50IG1heSBiZWNvbWUgdGhl
IHNlbWFudGljIHNvdXJjZSBmb3Igc2VwYXJhdGVseSBnb3Zlcm5lZCBtYWNoaW5lIHNjaGVtYXMgYW5kIGNvbmZvcm1hbmNlIGZp
eHR1cmVzLiBNYWNoaW5lIHNjaGVtYXMgZG8gbm90IGJlY29tZSBub3JtYXRpdmUgbWVyZWx5IGJlY2F1c2UgdGhleSBhcmUgZ2Vu
ZXJhdGVkIG9yIGNvbW1pdHRlZC5cblxuIyMgMi4gQ29uZm9ybWFuY2UgbGFuZ3VhZ2VcblxuVGhlIHdvcmRzICoqTVVTVCoqLCAq
Kk1VU1QgTk9UKiosICoqUkVRVUlSRUQqKiwgKipTSE9VTEQqKiwgKipTSE9VTEQgTk9UKiosIGFuZCAqKk1BWSoqIGV4cHJlc3Mg
cHJvcG9zZWQgY29uZm9ybWFuY2UgcmVxdWlyZW1lbnRzIGluIHRoaXMgZG9jdW1lbnQuXG5cbkEgc2VyaWFsaXplZCByZWNvcmQg
Y29uZm9ybXMgb25seSB0byB0aGUgbGF5ZXJzIGFjdHVhbGx5IGV2YWx1YXRlZCB1bmRlciBzZWN0aW9uIDE5LiBTdHJ1Y3R1cmFs
IHNjaGVtYSB2YWxpZGl0eSBhbG9uZSBpcyBub3Qgb3ZlcmFsbCBBQ01QIGNvbmZvcm1hbmNlIGFuZCBkb2VzIG5vdCBlc3RhYmxp
c2ggdHJ1dGgsIGNvbXBsZXRlbmVzcywgZWxpZ2liaWxpdHksIGh1bWFuIGFwcHJvdmFsLCBwYWNrYWdlIGZpdG5lc3MsIHN1Y2Nl
c3NmdWwgaW1wb3J0LCBvciBkb3duc3RyZWFtIGFjY2VwdGFuY2UuXG5cbiMjIDMuIENvbnRyYWN0IG93bmVyc2hpcFxuXG5Qcm90
b2NvbCBvd25zIHRoZSBzaGFyZWQgcnVsZXMgaW4gdGhpcyBkb2N1bWVudC4gUnVudGltZSBzdWJzeXN0ZW1zIHJldGFpbiBvd25l
cnNoaXAgb2YgdGhlaXIgcGF5bG9hZCBzZW1hbnRpY3MsIGRldGFpbGVkIHN0YXRlcywgdHJhbnNpdGlvbnMsIHZhbGlkYXRpb24s
IGFuZCBwcm9jZXNzaW5nLlxuXG58IENvbnRyYWN0IGFyZWEgfCBTZW1hbnRpYyBvd25lciB8IFNoYXJlZC1zY2hlbWEgcmVzcG9u
c2liaWxpdHkgfFxufCAtLS0gfCAtLS0gfCAtLS0gfFxufCBFbnZlbG9wZSwgb2JqZWN0IHJlZ2lzdHJ5LCBzaGFyZWQgcHJlc2Vu
Y2UgcnVsZXMgfCBQcm90b2NvbCB8IENvbW1vbiBpbnZhcmlhbnRzIGFuZCBkaXNwYXRjaCB8XG58IFNvdXJjZSBBcnRpZmFjdCBw
YXlsb2FkIHwgSW5nZXN0aW9uIHwgUmV0YWluZWQgY29udGVudCwgYWNxdWlzaXRpb24gY29udGV4dCwgaW50ZWdyaXR5IGFjdGl2
aXR5LCBhbmQgc291cmNlIGxpbWl0YXRpb25zIHxcbnwgS25vd2xlZGdlIENhbmRpZGF0ZSBwYXlsb2FkIHwgRXh0cmFjdGlvbiB8
IENhbmRpZGF0ZSBjb250ZW50LCBjbGFzc2lmaWNhdGlvbnMsIHNvdXJjZS1yZWdpb24gdXNlLCBhbmQgZXh0cmFjdGlvbiBsaW1p
dGF0aW9ucyB8XG58IFZlcmlmaWNhdGlvbiBSZWNvcmQgcGF5bG9hZCB8IFZlcmlmaWNhdGlvbiB8IEV2YWx1YXRpb24gY2FzZXMs
IGV2aWRlbmNlLCBzY29wZWQgb3V0Y29tZXMsIGFuZCBodW1hbiBkZWNpc2lvbnMgfFxufCBLbm93bGVkZ2UgT2JqZWN0IHBheWxv
YWQgfCBLbm93bGVkZ2UgfCBHb3Zlcm5lZCBrbm93bGVkZ2UtdW5pdCBjb250ZW50IGFuZCBlbGlnaWJsZSBjcmVhdGUvdXBkYXRl
IGJlaGF2aW9yIHxcbnwgUmVmZXJlbmNlIFJlY29yZCBwYXlsb2FkIGFuZCBlZGdlIHJlZ2lzdHJ5IHwgUmVmZXJlbmNlIHwgRHVy
YWJsZSByZXNvbHV0aW9uLCBjaXRhdGlvbnMsIGNyb3NzLW9iamVjdCBsaW5lYWdlLCBhbmQgaGlzdG9yaWNhbCBlZGdlcyB8XG58
IFdvcmtmbG93IEV4ZWN1dGlvbiBSZWNvcmQgcGF5bG9hZCB8IEF1dG9tYXRpb24gfCBDb29yZGluYXRpb24gYXR0ZW1wdHMsIGdh
dGVzLCByZXRyaWVzLCBmYWlsdXJlcywgYW5kIGNvbXBlbnNhdGlvbiBoaXN0b3J5IHxcbnwgQ29uc3VtZXIgUGFja2FnZSBwYXls
b2FkIGFuZCBtYW5pZmVzdCB8IFBhY2thZ2luZyB8IFNlbGVjdGlvbiwgbWF0ZXJpYWxpemF0aW9uLCByZXByb2R1Y2liaWxpdHks
IGFuZCBoYW5kb2ZmIGV2aWRlbmNlIHxcblxuUmVmZXJlbmNlIE1BWSBpbmRleCBvciBub3JtYWxpemUgcHJvdmVuYW5jZSBlbWl0
dGVkIGJ5IGFub3RoZXIgc3Vic3lzdGVtLCBidXQgTVVTVCBwcmVzZXJ2ZSB0aGUgb3JpZ2luYXRpbmcgcmVjb3JkIGFuZCBNVVNU
IHJlY29yZCBub3JtYWxpemF0aW9uIHByb3ZlbmFuY2UuIEF1dG9tYXRpb24gTUFZIGNvb3JkaW5hdGUgYW5vdGhlciBzdWJzeXN0
ZW0gYnV0IE1VU1QgTk9UIGFjcXVpcmUgdGhhdCBzdWJzeXN0ZW0ncyBzZW1hbnRpYyBhdXRob3JpdHkuXG5cbiMjIDQuIEludGVy
Y2hhbmdlIHJlcHJlc2VudGF0aW9uXG5cbiMjIyA0LjEgUmVxdWlyZWQgYmFzZWxpbmVcblxuVGhlIHJlcXVpcmVkIEFDTVAgaW50
ZXJjaGFuZ2UgYmFzZWxpbmUgaXMgVVRGLTggSlNPTiBnb3Zlcm5lZCBieSBKU09OIFNjaGVtYSBEcmFmdCAyMDIwLTEyLiBUaGUg
cHJvcG9zZWQgY29tbW9uIHJlY29yZCBtZWRpYSB0eXBlIGlzIGBhcHBsaWNhdGlvbi92bmQuYWNtcC5yZWNvcmQranNvbmA7IHBy
b2ZpbGUtc3BlY2lmaWMgbWVkaWEgdHlwZXMgcmVxdWlyZSB0aGVpciBvd24gYXBwcm92ZWQgZGVmaW5pdGlvbnMuXG5cbkVhY2gg
cmVjb3JkIE1VU1QgYmUgb25lIEpTT04gb2JqZWN0LiBBIGNvbmZvcm1pbmcgaW50ZXJjaGFuZ2UgcmVwcmVzZW50YXRpb24gTVVT
VCB1c2UgVVRGLTgsIE1VU1QgTk9UIGNvbnRhaW4gYSBieXRlLW9yZGVyIG1hcmssIGFuZCBNVVNUIGJlIHZhbGlkIEpTT04uIElt
cGxlbWVudGF0aW9ucyBNQVkgdXNlIGFueSBpbnRlcm5hbCBzdG9yYWdlIHRlY2hub2xvZ3kuXG5cbkpTT04gb2JqZWN0IG1lbWJl
ciBvcmRlcmluZyBhbmQgaW5zaWduaWZpY2FudCB3aGl0ZXNwYWNlIGFyZSBub3Qgc2VtYW50aWMuIFdoZW4gZXhhY3QgYnl0ZXMg
YXJlIHByZXNlcnZlZCwgaW50ZWdyaXR5IGV2aWRlbmNlIGJpbmRzIHRob3NlIGV4YWN0IGJ5dGVzIGFzIGRlc2NyaWJlZCBpbiBz
ZWN0aW9uIDEwLlxuXG4jIyMgNC4yIFRvcC1sZXZlbCBmb3JtXG5cbkV2ZXJ5IGNhbm9uaWNhbCByZWNvcmQgTVVTVCBjb250YWlu
IHR3byByZXF1aXJlZCBjb3JlIHNlbWFudGljIHRvcC1sZXZlbCBtZW1iZXJzOlxuXG4tIGBlbnZlbG9wZWA6IFByb3RvY29sLW93
bmVkIHNoYXJlZCBjb250cmFjdCBpbmZvcm1hdGlvbjtcbi0gYHBheWxvYWRgOiB0aGUgb3duaW5nIHN1YnN5c3RlbSdzIGRvbWFp
biBjb250ZW50LlxuXG5Qcm9maWxlcyBNQVkgcGVybWl0IGFkZGl0aW9uYWwgdG9wLWxldmVsIGV4dGVuc2lvbiBtZW1iZXJzIG9u
bHkgdGhyb3VnaCB0aGUgZXh0ZW5zaW9uIHJ1bGVzIGluIHNlY3Rpb24gMTcuIEFuIGV4dGVuc2lvbiBNVVNUIE5PVCByZWRlZmlu
ZSBgZW52ZWxvcGVgLCBgcGF5bG9hZGAsIG9yIGFueSBjb3JlIHNlbWFudGljIHRlcm0uXG5cblRoZSBjb21tb24gZW52ZWxvcGUg
aXMgaW50ZW50aW9uYWxseSBtaW5pbWFsLiBTdWJzeXN0ZW0gZmllbGRzLCBkZXRhaWxlZCBzdGF0dXMgdmFsdWVzLCB0cmFuc2l0
aW9uIHJ1bGVzLCBhbmQgcHJvY2Vzc2luZyBjb250cm9scyBNVVNUIHJlbWFpbiBpbiBgcGF5bG9hZGAgb3IgYW4gaWRlbnRpZmll
ZCBwcm9maWxlLlxuXG4jIyA1LiBDYW5vbmljYWwgb2JqZWN0IHJlZ2lzdHJ5XG5cbkFDTVAgZGVmaW5lcyBleGFjdGx5IHNldmVu
IGNhbm9uaWNhbCB0b3AtbGV2ZWwgc2VyaWFsaXplZCBvYmplY3Qga2luZHMuXG5cbnwgSHVtYW4tcmVhZGFibGUga2luZCB8IFBy
b3Bvc2VkIGBvYmplY3Rfa2luZGAgdG9rZW4gfCBQYXlsb2FkIG93bmVyIHxcbnwgLS0tIHwgLS0tIHwgLS0tIHxcbnwgU291cmNl
IEFydGlmYWN0IHwgYHNvdXJjZV9hcnRpZmFjdGAgfCBJbmdlc3Rpb24gfFxufCBLbm93bGVkZ2UgQ2FuZGlkYXRlIHwgYGtub3ds
ZWRnZV9jYW5kaWRhdGVgIHwgRXh0cmFjdGlvbiB8XG58IFZlcmlmaWNhdGlvbiBSZWNvcmQgfCBgdmVyaWZpY2F0aW9uX3JlY29y
ZGAgfCBWZXJpZmljYXRpb24gfFxufCBLbm93bGVkZ2UgT2JqZWN0IHwgYGtub3dsZWRnZV9vYmplY3RgIHwgS25vd2xlZGdlIHxc
bnwgUmVmZXJlbmNlIFJlY29yZCB8IGByZWZlcmVuY2VfcmVjb3JkYCB8IFJlZmVyZW5jZSB8XG58IFdvcmtmbG93IEV4ZWN1dGlv
biBSZWNvcmQgfCBgd29ya2Zsb3dfZXhlY3V0aW9uX3JlY29yZGAgfCBBdXRvbWF0aW9uIHxcbnwgQ29uc3VtZXIgUGFja2FnZSB8
IGBjb25zdW1lcl9wYWNrYWdlYCB8IFBhY2thZ2luZyB8XG5cblRoZSByZWdpc3RyeSBpcyBjbG9zZWQgZm9yIGNvcmUga2luZHMu
IEEgcHJvZmlsZSBvciBzdWJ0eXBlIE1BWSByZWZpbmUgb25lIG9mIHRoZXNlIGtpbmRzIGJ1dCBNVVNUIE5PVCBjcmVhdGUgYSBo
aWRkZW4gZWlnaHRoIGtpbmQgb3Igd2Vha2VuIHRoZSBiYXNlIGtpbmQncyBydWxlcy5cblxuSHVtYW4gZGVjaXNpb25zLCBsaWZl
Y3ljbGUgZXZlbnRzLCBwcm92ZW5hbmNlIGV2ZW50cywgYXR0ZW1wdHMsIGRpc2Nsb3N1cmVzLCBwYWNrYWdlIG1hbmlmZXN0cywg
dmFsaWRhdGlvbiByZXBvcnRzLCBhbmQgaGFuZG9mZiBldmlkZW5jZSBhcmUgc3VwcG9ydGluZyBzdHJ1Y3R1cmVzIG93bmVkIGJ5
IGEgY2Fub25pY2FsIHJlY29yZC4gVGhleSBNQVkgaGF2ZSBzdGFibGUgSURzIGFuZCBNQVkgYmUgcmVmZXJlbmNlZCBpbmRlcGVu
ZGVudGx5LCBidXQgdGhleSBhcmUgbm90IGFkZGl0aW9uYWwgdG9wLWxldmVsIGtpbmRzLlxuXG5BQ01QIE1VU1QgTk9UIGNyZWF0
ZSBhIHBlcnNpc3RlbnQgYHZlcmlmaWVkX2tub3dsZWRnZWAga2luZC4gVmVyaWZpY2F0aW9uIGVsaWdpYmlsaXR5IGlzIHNjb3Bl
ZCBldmlkZW5jZSBmb3IgYSBzcGVjaWZpYyBBQ01QIGFjdGlvbjsgaXQgaXMgbm90IGEgdW5pdmVyc2FsIHRydXRoIG9iamVjdC5c
blxuIyMgNi4gQ29tbW9uIGVudmVsb3BlXG5cbiMjIyA2LjEgUmVxdWlyZWQgbWVtYmVyc1xuXG5FdmVyeSBgZW52ZWxvcGVgIE1V
U1QgY29udGFpbjpcblxuLSBgb2JqZWN0X2tpbmRgO1xuLSBgbG9naWNhbF9pZGA7XG4tIGB2ZXJzaW9uX2lkYDtcbi0gYGlzc3Vl
cmA7XG4tIGBjb250cmFjdGA7XG4tIGBjcmVhdGVkYDtcbi0gYGxpZmVjeWNsZWA7XG4tIGB0cmFjZWFiaWxpdHlgO1xuLSBgZGlz
Y2xvc3VyZXNgO1xuLSBgcHJvZmlsZXNgO1xuLSBgZXh0ZW5zaW9uc2AuXG5cbmBvYmplY3Rfa2luZGAsIGBsb2dpY2FsX2lkYCwg
YW5kIGB2ZXJzaW9uX2lkYCBhcmUgc3RyaW5ncy4gYGlzc3VlcmAsIGBjb250cmFjdGAsIGBjcmVhdGVkYCwgYGxpZmVjeWNsZWAs
IGFuZCBgdHJhY2VhYmlsaXR5YCBhcmUgb2JqZWN0cy4gYGRpc2Nsb3N1cmVzYCBhbmQgYHByb2ZpbGVzYCBhcmUgYXJyYXlzIGFu
ZCBNQVkgYmUgZW1wdHkuIGBleHRlbnNpb25zYCBpcyBhbiBvYmplY3QgYW5kIE1BWSBiZSBlbXB0eS4gQSByZXF1aXJlZCBlbnZl
bG9wZSBtZW1iZXIgTVVTVCBOT1QgYmUgcmVwbGFjZWQgYnkgcGxhaW4gYG51bGxgLlxuXG4jIyMgNi4yIEVudmVsb3BlIG1lbWJl
ciBtZWFuaW5nc1xuXG58IE1lbWJlciB8IFNoYXJlZCBtZWFuaW5nIHxcbnwgLS0tIHwgLS0tIHxcbnwgYG9iamVjdF9raW5kYCB8
IE9uZSB0b2tlbiBmcm9tIHNlY3Rpb24gNSB8XG58IGBsb2dpY2FsX2lkYCB8IFN0YWJsZSBpZGVudGl0eSBvZiB0aGUgZ292ZXJu
ZWQgbG9naWNhbCByZWNvcmQgfFxufCBgdmVyc2lvbl9pZGAgfCBJbW11dGFibGUgaWRlbnRpdHkgb2YgdGhpcyBleGFjdCBzZW1h
bnRpYyB2ZXJzaW9uIHxcbnwgYGlzc3VlcmAgfCBBY3RvciBvciBzeXN0ZW0gY29udGV4dCB0aGF0IG1pbnRlZCB0aGUgQUNNUCBJ
RHMgfFxufCBgY29udHJhY3RgIHwgUHJvdG9jb2wsIHNjaGVtYSwgbWVkaWEgdHlwZSwgYW5kIGNvbXBhdGliaWxpdHkgaWRlbnRp
dGllcyB8XG58IGBjcmVhdGVkYCB8IFJlcXVpcmVkIEFDTVAgcHJvY2Vzc2luZyB0aW1lIGFuZCBhdmFpbGFibGUgb3JpZ2luYWwt
dGltZSBjb250ZXh0IHxcbnwgYGxpZmVjeWNsZWAgfCBJbW11dGFibGUgbGlmZWN5Y2xlLWV2ZW50IHJlZmVyZW5jZXMgcGx1cyBv
cHRpb25hbCByZWJ1aWxkYWJsZSBwcm9qZWN0aW9uIHxcbnwgYHRyYWNlYWJpbGl0eWAgfCBSZWZlcmVuY2VzIHRvIHByb3ZlbmFu
Y2UgZXZlbnRzLCBjaXRhdGlvbnMsIGFuZCBoaXN0b3JpY2FsIG9yIGxpbmVhZ2UgZWRnZXMgfFxufCBgZGlzY2xvc3VyZXNgIHwg
QXBwbGljYWJsZSBzaGFyZWQgdW5jZXJ0YWludHksIGNvbmZsaWN0LCBvbWlzc2lvbiwgcmVkYWN0aW9uLCBhbmQgbGltaXRhdGlv
biBzdHJ1Y3R1cmVzIHxcbnwgYHByb2ZpbGVzYCB8IEV4YWN0IGlkZW50aWZpZWQgcHJvZmlsZXMgYXBwbGllZCB0byB0aGUgcmVj
b3JkIHxcbnwgYGV4dGVuc2lvbnNgIHwgTmFtZXNwYWNlZCBleHRlbnNpb24gY29udGVudCBnb3Zlcm5lZCBieSBzZWN0aW9uIDE3
IHxcblxuYHRyYWNlYWJpbGl0eWAgTUFZIGNvbnRhaW4gb3duZWQgc3RydWN0dXJlcyBvciBleGFjdCByZWZlcmVuY2VzIHRvIHN1
cHBvcnRpbmcgc3RydWN0dXJlcyBpbiB0aGUgc2FtZSBvciBhbm90aGVyIHJlY29yZC4gSXQgTVVTVCBOT1QgZHVwbGljYXRlIG9y
aWdpbmF0aW5nIHByb3ZlbmFuY2UgaW4gYSB3YXkgdGhhdCBzaWxlbnRseSBjaGFuZ2VzIG1lYW5pbmcuXG5cbiMjIDcuIFByZXNl
bmNlIGFuZCBhYnNlbmNlIHNlbWFudGljc1xuXG4jIyMgNy4xIENvbnRyYWN0IGRlY2xhcmF0aW9uc1xuXG5FdmVyeSBmaWVsZCBj
b250cmFjdCBNVVNUIGNsYXNzaWZ5IHRoZSBmaWVsZCBhcyBvbmUgb2Y6XG5cbi0gYHJlcXVpcmVkYDogYSB2YWx1ZSBNVVNUIGJl
IHByZXNlbnQgdW5sZXNzIHRoYXQgY29udHJhY3QgZXhwcmVzc2x5IHBlcm1pdHMgYSBzdHJ1Y3R1cmVkIGFic2VuY2Ugc3RhdGU7
XG4tIGBjb25kaXRpb25hbGA6IGEgdmFsdWUgTVVTVCBiZSBwcmVzZW50IHdoZW4gdGhlIHN0YXRlZCBjb25kaXRpb24gaXMgdHJ1
ZTtcbi0gYG9wdGlvbmFsYDogdGhlIHZhbHVlIE1BWSBiZSBvbWl0dGVkIGJlY2F1c2UgaXRzIHByZXNlbmNlIGNhcnJpZXMgbm8g
cmVxdWlyZWQgc2VtYW50aWMgZGlzdGluY3Rpb247XG4tIGBwcm9oaWJpdGVkYDogdGhlIG1lbWJlciBNVVNUIE5PVCBhcHBlYXIg
YW5kIGl0cyBwcmVzZW5jZSBpcyBhIHZhbGlkYXRpb24gZmFpbHVyZS5cblxuT3B0aW9uYWxpdHkgTVVTVCBOT1QgYmUgdXNlZCB0
byBjb25jZWFsIHVuYXZhaWxhYmxlLCB1bmtub3duLCByZWRhY3RlZCwgb3IgaW5hcHBsaWNhYmxlIGluZm9ybWF0aW9uIHdoZW4g
dGhlIGRpc3RpbmN0aW9uIG1hdHRlcnMgdG8gaW50ZXJwcmV0YXRpb24uXG5cbiMjIyA3LjIgU3RydWN0dXJlZCBhYnNlbmNlXG5c
bldoZW4gYSBmaWVsZCdzIGNvbmNlcHQgaXMgcmVsZXZhbnQgYnV0IGEgbm9ybWFsIHZhbHVlIGNhbm5vdCBiZSBzdXBwbGllZCwg
dGhlIGZpZWxkIE1VU1QgY29udGFpbiBhbiBgYWJzZW5jZWAgb2JqZWN0IGlmIGl0cyBjb250cmFjdCBwZXJtaXRzIGFic2VuY2Uu
IFRoZSBvYmplY3QgTVVTVCBjb250YWluIGBzdGF0ZWAgYW5kIE1BWSBjb250YWluIG9ubHkgcG9saWN5LXBlcm1pdHRlZCBzdXBw
b3J0aW5nIGNvbnRleHQuXG5cbkFsbG93ZWQgYHN0YXRlYCB0b2tlbnMgYXJlOlxuXG4tIGB1bmF2YWlsYWJsZWA6IHJlbGV2YW50
IGluZm9ybWF0aW9uIGNhbm5vdCBiZSBzdXBwbGllZDtcbi0gYHVua25vd25gOiB0aGUgaW5mb3JtYXRpb24gbWF5IGV4aXN0IGJ1
dCBpcyBub3Qga25vd24gZnJvbSBhdmFpbGFibGUgZXZpZGVuY2U7XG4tIGBpbmFwcGxpY2FibGVgOiB0aGUgY29uY2VwdCBkb2Vz
IG5vdCBhcHBseSBpbiB0aGlzIGNvbnRleHQ7XG4tIGByZWRhY3RlZGA6IGluZm9ybWF0aW9uIHdhcyB3aXRoaGVsZCBvciByZW1v
dmVkIHVuZGVyIGF1dGhvcml0eS5cblxuQW4gYGFic2VuY2VgIG9iamVjdCBTSE9VTEQgaWRlbnRpZnkgYSBzdGFibGUgcmVhc29u
IGNvZGUsIG9yaWdpbiwgYXBwbGljYWJsZSBhdXRob3JpdHkgb3IgcG9saWN5IHJlZmVyZW5jZSwgZWZmZWN0aXZlIHRpbWUsIGFm
ZmVjdGVkIHNjb3BlLCBhbmQgZGlzY2xvc3VyZSByZWZlcmVuY2Ugd2hlbiBwZXJtaXR0ZWQgYW5kIGtub3duLiBJdCBNVVNUIE5P
VCBleHBvc2UgaW5mb3JtYXRpb24gcHJvaGliaXRlZCBieSBwb2xpY3kuXG5cbkNvcmUgQUNNUCBjb250cmFjdHMgTVVTVCBOT1Qg
dXNlIHBsYWluIEpTT04gYG51bGxgIGFzIGEgc2VtYW50aWMgdmFsdWUuIFNpbGVudCBvbWlzc2lvbiBNVVNUIE5PVCBzdWJzdGl0
dXRlIGZvciBzdHJ1Y3R1cmVkIGFic2VuY2Ugd2hlbiBhIGZpZWxkIGlzIHJlcXVpcmVkLCBjb25kaXRpb25hbCB1bmRlciBhIHNh
dGlzZmllZCBjb25kaXRpb24sIG9yIG5lY2Vzc2FyeSB0byBkaXN0aW5ndWlzaCBtZWFuaW5ncy5cblxuRGVsZXRpb24sIGV4Y2x1
c2lvbiwgcmVqZWN0aW9uLCByZWRhY3Rpb24sIHVuYXZhaWxhYmlsaXR5LCBhbmQgaW5hcHBsaWNhYmlsaXR5IGFyZSBkaXN0aW5j
dCBhbmQgTVVTVCBOT1Qgc2hhcmUgb25lIGNhdGNoLWFsbCB0b2tlbi5cblxuIyMgOC4gSWRlbnRpdHkgYW5kIGlzc3VlciBjb250
cmFjdFxuXG4jIyMgOC4xIEFDTVAgSURzXG5cbkFsbCBuZXdseSBtaW50ZWQgQUNNUCBJRHMgdXNlIFVVSUR2Ny4gVGhlIHByb3Bv
c2VkIGNhbm9uaWNhbCBKU09OIHNwZWxsaW5nIGlzIHRoZSBsb3dlcmNhc2UsIGh5cGhlbmF0ZWQgMzYtY2hhcmFjdGVyIFVVSUQg
dGV4dCBmb3JtLlxuXG5BdCBtaW5pbXVtLCBldmVyeSBgbG9naWNhbF9pZGAgYW5kIGB2ZXJzaW9uX2lkYCBNVVNUIGJlIGdsb2Jh
bGx5IHVuaXF1ZSBhY3Jvc3MgYWxsIEFDTVAgb2JqZWN0IGtpbmRzIGFuZCBpc3N1ZXJzLiBBbiBJRCBNVVNUIE5PVCBiZSByZXVz
ZWQsIHJlYXNzaWduZWQsIG9yIG1hZGUgbWVhbmluZ2Z1bCBieSBhIGZpbGVzeXN0ZW0gcGF0aCwgVVJMLCBvYmplY3Qga2luZCwg
aXNzdWVyLCBvciByZXBvc2l0b3J5IGxvY2F0aW9uLlxuXG5TdXBwb3J0aW5nIHN0cnVjdHVyZXMgdGhhdCByZWNlaXZlIEFDTVAg
SURzIFNIT1VMRCB1c2UgdGhlIHNhbWUgVVVJRHY3IHRleHR1YWwgZm9ybSBhbmQgTVVTVCBOT1QgcmV1c2UgYW4gZXhpc3Rpbmcg
QUNNUCBJRC4gVGhlaXIgSURzIGRvIG5vdCBtYWtlIHRoZW0gdG9wLWxldmVsIG9iamVjdCBraW5kcy5cblxuIyMjIDguMiBMb2dp
Y2FsIGFuZCBleGFjdC12ZXJzaW9uIGlkZW50aXR5XG5cbmBsb2dpY2FsX2lkYCBpZGVudGlmaWVzIG9uZSBnb3Zlcm5lZCBsb2dp
Y2FsIHJlY29yZCBhY3Jvc3MgaXRzIHZhbGlkIHZlcnNpb25zLiBgdmVyc2lvbl9pZGAgaWRlbnRpZmllcyBvbmUgaW1tdXRhYmxl
IGV4YWN0IHNlbWFudGljIHZlcnNpb24uXG5cbkFueSBzZW1hbnRpYyBjb250ZW50IGNoYW5nZSBNVVNUIGNyZWF0ZSBhIG5ldyBg
dmVyc2lvbl9pZGAuIEEgY2hhbmdlZCBzdWJqZWN0LCBzY29wZSwgb3IgbWVhbmluZyB0aGF0IG5vIGxvbmdlciByZXByZXNlbnRz
IHRoZSBzYW1lIGdvdmVybmVkIHVuaXQgTVVTVCBhbHNvIGNyZWF0ZSBhIG5ldyBgbG9naWNhbF9pZGAgYW5kIGEgdHlwZWQgcmVs
YXRpb25zaGlwIHRvIGl0cyBwcmVkZWNlc3NvciB3aGVyZSBhcHBsaWNhYmxlLlxuXG5UaW1lc3RhbXBzLCBwYXRocywgVVJMcywg
ZGlzcGxheSBuYW1lcywgYW5kIGhhc2hlcyBNVVNUIE5PVCBzdWJzdGl0dXRlIGZvciBBQ01QIElEcy5cblxuIyMjIDguMyBJc3N1
ZXJcblxuYGlzc3VlcmAgTVVTVCBpZGVudGlmeTpcblxuLSBhIHN0YWJsZSBpc3N1ZXIgSUQ7XG4tIGlzc3VlciB0eXBlO1xuLSBt
aW50aW5nIG1ldGhvZCBvciBpbXBsZW1lbnRhdGlvbiBpZGVudGlmaWVyIHdoZW4ga25vd247XG4tIGFwcGxpY2FibGUgaXNzdWVy
IG9yIG1pbnRpbmctcnVsZSB2ZXJzaW9uIHdoZW4ga25vd24uXG5cbklzc3VlcnMgYXJlIGRlY2VudHJhbGl6ZWQuIE5vIGNlbnRy
YWwgb25saW5lIGFsbG9jYXRvciBpcyByZXF1aXJlZC4gQSBjb2xsaXNpb24gTVVTVCBxdWFyYW50aW5lIHRoZSBhZmZlY3RlZCBy
ZWNvcmRzIGFuZCBwcm9kdWNlIGF1ZGl0YWJsZSBkaWFnbm9zdGljczsgYW4gaW1wbGVtZW50YXRpb24gTVVTVCBOT1Qgc2lsZW50
bHkgcmVtaW50LCBvdmVyd3JpdGUsIG9yIHJlaW50ZXJwcmV0IGEgY29sbGlkaW5nIElELlxuXG4jIyMgOC40IEV4dGVybmFsIGlk
ZW50aWZpZXJzXG5cbkV4dGVybmFsIElEcyBNVVNUIGJlIHJlcHJlc2VudGVkIGFzIG1hcHBpbmdzLCBub3QgQUNNUCBpZGVudGl0
eS4gQSBtYXBwaW5nIE1VU1QgaWRlbnRpZnkgdGhlIGV4dGVybmFsIG5hbWVzcGFjZSBvciBzeXN0ZW0sIGV4dGVybmFsIHZhbHVl
LCBtYXBwaW5nIHNjb3BlLCBldmlkZW5jZSwgYXBwbGljYWJsZSB0aW1lLCBhbmQgbWFwcGluZyBzdGF0dXMuIEFuIGV4dGVybmFs
LUlEIG1hdGNoIE1VU1QgTk9UIGltcGx5IEFDTVAvS0dJIGlkZW50aXR5IGVxdWl2YWxlbmNlIG9yIGRvd25zdHJlYW0gYWNjZXB0
YW5jZS5cblxuIyMgOS4gVGltZSwgYWN0b3IsIGF1dGhvcml0eSwgYW5kIGh1bWFuIGRlY2lzaW9uc1xuXG4jIyMgOS4xIFRpbWUg
dmFsdWVzXG5cbkFuIGV4YWN0IHRpbWUgdmFsdWUgTVVTVCBjb250YWluIGEgVVRDIGluc3RhbnQgaW4gUkZDIDMzMzkgZm9ybSB1
c2luZyBgWmAuIFdoZW4ga25vd24sIGl0IFNIT1VMRCBwcmVzZXJ2ZSB0aGUgb3JpZ2luYWwgdGltZXpvbmUgbmFtZSBvciBudW1l
cmljIG9mZnNldCBzZXBhcmF0ZWx5LlxuXG5BbiBpbmV4YWN0IHRpbWUgTVVTVCBwcmVzZXJ2ZSB0aGUga25vd24gdmFsdWUgYW5k
IE1VU1QgZGVjbGFyZSBpdHMgcHJlY2lzaW9uIG9yIHVuY2VydGFpbnR5LiBJdCBNVVNUIE5PVCBiZSBzaWxlbnRseSBjb2VyY2Vk
IHRvIGEgZmFsc2VseSBleGFjdCBpbnN0YW50LlxuXG5PcmlnaW5hbCBldmVudCB0aW1lIGFuZCBBQ01QIHByb2Nlc3NpbmcgdGlt
ZSBhcmUgZGlzdGluY3QuIEFDTVAgcHJvY2Vzc2luZyB0aW1lIGlzIFJFUVVJUkVEIGZvciBldmVyeSBuZXdseSBjcmVhdGVkIHJl
Y29yZCBhbmQgc3VwcG9ydGluZyBldmVudC4gSWYgb3JpZ2luYWwgdGltZSBpcyByZWxldmFudCBidXQgdW5hdmFpbGFibGUsIHN0
cnVjdHVyZWQgYWJzZW5jZSBpcyBSRVFVSVJFRC5cblxuIyMjIDkuMiBBY3RvcnMgYW5kIGF0dHJpYnV0aW9uXG5cbkFuIGFjdG9y
IHJlZmVyZW5jZSBNVVNUIGNvbnRhaW4gYSBzdGFibGUgYWN0b3IgSUQgYW5kIGFjdG9yIHR5cGUuIERpc3BsYXkgaW5mb3JtYXRp
b24gaXMgb3B0aW9uYWwgYW5kIG5vbi1pZGVudGlmeWluZy4gQWN0b3IgdHlwZXMgTVVTVCBkaXN0aW5ndWlzaCBhdCBsZWFzdCBo
dW1hbiwgb3JnYW5pemF0aW9uLCBzZXJ2aWNlLCBhdXRvbWF0ZWQgYWdlbnQsIGFuZCB1bmtub3duIG9yIHVucmVzb2x2ZWQgYWN0
b3IuXG5cbkF0dHJpYnV0aW9uIE1VU1QgZGlzdGluZ3Vpc2ggYGNsYWltZWRgLCBgaW5mZXJyZWRgLCBgdmVyaWZpZWRgLCBgZGlz
cHV0ZWRgLCBhbmQgYHVucmVzb2x2ZWRgLiBBdHRyaWJ1dGlvbiBldmlkZW5jZSBhbmQgbWV0aG9kL3ZlcnNpb24gTVVTVCBiZSBs
aW5rZWQgd2hlbiBhdmFpbGFibGUuIEFuIHVua25vd24gYWN0b3IgTVVTVCBOT1QgY2F1c2UgdGhlIGFjdGlvbiBvciBldmlkZW5j
ZSB0byBiZSBkaXNjYXJkZWQuXG5cbiMjIyA5LjMgQXV0aG9yaXR5XG5cbkF1dGhvcml0eSBpcyBleHRlcm5hbCBldmlkZW5jZSBy
ZWNvcmRlZCBieSBBQ01QOyBBQ01QIGRvZXMgbm90IGNyZWF0ZSBpdC4gQW4gYXV0aG9yaXR5IHN0cnVjdHVyZSBNVVNUIGlkZW50
aWZ5IGl0cyBiYXNpcywgc2NvcGUsIHN1YmplY3QsIHBlcm1pdHRlZCBhY3Rpb24sIGV2aWRlbmNlLCBlZmZlY3RpdmUgdGltZSwg
YW5kIGV4cGlyYXRpb24gb3IgcmV2b2NhdGlvbiB3aGVuIGFwcGxpY2FibGUgYW5kIGtub3duLlxuXG5UZWNobmljYWwgYWNjZXNz
LCBwb3NzZXNzaW9uIG9mIGRhdGEsIGF1dG9tYXRlZCBjb25maWRlbmNlLCBzY2hlbWEgdmFsaWRpdHksIGFuZCB3b3JrZmxvdyBj
b21wbGV0aW9uIE1VU1QgTk9UIGJlIHRyZWF0ZWQgYXMgYXV0aG9yaXphdGlvbi5cblxuIyMjIDkuNCBIdW1hbiBkZWNpc2lvbnNc
blxuQSBodW1hbiBkZWNpc2lvbiBpcyBhbiBvd25lZCBzdXBwb3J0aW5nIHN0cnVjdHVyZSBhbmQgTUFZIGhhdmUgYSBzdGFibGUg
YGRlY2lzaW9uX2lkYC4gSXQgTVVTVCBjb250YWluOlxuXG4tIHRoZSBodW1hbiBhY3RvciByZWZlcmVuY2UgYW5kIGF0dHJpYnV0
aW9uIHN0YXR1cztcbi0gZGVjaXNpb24gc3ViamVjdDtcbi0gcGVybWl0dGVkIG9yIGRlbmllZCBhY3Rpb247XG4tIGFmZmVjdGVk
IHJlY29yZHMsIHZlcnNpb25zLCByZWdpb25zLCBvciBvcGVyYXRpb24gc2NvcGU7XG4tIGF1dGhvcml0eSBiYXNpcyBhbmQgZXZp
ZGVuY2U7XG4tIGRlY2lzaW9uIG91dGNvbWU7XG4tIGVmZmVjdGl2ZSB0aW1lO1xuLSBsaW1pdGF0aW9ucztcbi0gZXhwaXJhdGlv
biBhbmQgcmV2b2NhdGlvbiBjb250ZXh0IHdoZW4gYXBwbGljYWJsZTtcbi0gbGlua3MgdG8gYW1lbmRtZW50cywgc3VjY2Vzc29y
cywgb3Igc3VwZXJzZWRpbmcgZGVjaXNpb25zLlxuXG5BdXRvbWF0ZWQgYWN0aXZpdHkgTUFZIGluZm9ybSBvciBwcmVzZW50IGEg
ZGVjaXNpb24gYnV0IE1VU1QgTk9UIGJlIGVuY29kZWQgYXMgYSBodW1hbiBkZWNpc2lvbi4gQW1lbmRtZW50LCBleHBpcmF0aW9u
LCBvciByZXZvY2F0aW9uIE1VU1QgY3JlYXRlIGEgbGlua2VkIGV2ZW50IG9yIHN1Y2Nlc3NvciBhbmQgTVVTVCBOT1QgcmV3cml0
ZSB0aGUgb3JpZ2luYWwgZGVjaXNpb24uXG5cbiMjIDEwLiBSZXByZXNlbnRhdGlvbiBpbnRlZ3JpdHkgYW5kIHNjaGVtYSBpZGVu
dGl0eVxuXG4jIyMgMTAuMSBDb250cmFjdCBpZGVudGl0eVxuXG5gY29udHJhY3RgIE1VU1QgaWRlbnRpZnk6XG5cbi0gdGhlIEFD
TVAgbWVkaWEgdHlwZTtcbi0gdGhlIGltbXV0YWJsZSBjYW5vbmljYWwgc2NoZW1hIElEIGFzIGFuIGFic29sdXRlIFVSSTtcbi0g
dGhlIGV4YWN0IHNjaGVtYSB2ZXJzaW9uO1xuLSB0aGUgUHJvdG9jb2wgdmVyc2lvbi5cblxuVGhlIGVudmVsb3BlJ3MgYHByb2Zp
bGVzYCBtZW1iZXIgTVVTVCBpZGVudGlmeSBldmVyeSBhcHBsaWVkIHByb2ZpbGUgSUQsIGV4YWN0IHByb2ZpbGUgdmVyc2lvbiwg
YmFzZSBzY2hlbWEsIGFuZCB3aGV0aGVyIHRoZSBwcm9maWxlIGlzIHJlcXVpcmVkIG9yIG9wdGlvbmFsLiBBcHBsaWNhYmxlIGNs
YXNzaWZpY2F0aW9uLXJlZ2lzdHJ5IGlkZW50aXRpZXMgYW5kIGV4YWN0IHZlcnNpb25zIE1VU1QgYmUgcHJlc2VudCBpbiB0aGUg
b3duaW5nIHBheWxvYWQgb3IgcHJvZmlsZS1kZWZpbmVkIGxvY2F0aW9uIHdoZW4gdXNlZC5cblxuU2NoZW1hIElEcyBNVVNUIGJl
IGluZGVwZW5kZW50IG9mIHN0b3JhZ2UgbG9jYXRpb24uIEEgdHJ1c3RlZCBjYXRhbG9nIE1VU1QgbWFwIHNjaGVtYSBJRCBhbmQg
ZXhhY3QgdmVyc2lvbiB0byBpbnRlZ3JpdHktdmVyaWZpZWQgc2NoZW1hIGNvbnRlbnQuIE5ldHdvcmsgcmV0cmlldmFsIE1BWSBh
c3Npc3QgcmVzb2x1dGlvbiBidXQgTVVTVCBOT1QgYmUgcmVxdWlyZWQgb3IgYXV0b21hdGljYWxseSB0cnVzdGVkLlxuXG4jIyMg
MTAuMiBFeGFjdC1ieXRlIGludGVncml0eSBiaW5kaW5nXG5cbkFuIGludGVncml0eSBiaW5kaW5nIE1VU1QgaWRlbnRpZnkgdGhl
IGRpZ2VzdCBhbGdvcml0aG0sIGRpZ2VzdCB2YWx1ZSwgYnl0ZSBsZW5ndGgsIG1lZGlhIHR5cGUsIGFuZCBleGFjdCBgdmVyc2lv
bl9pZGAgb2YgdGhlIGVuY29kZWQgcmVwcmVzZW50YXRpb24uXG5cbkJlY2F1c2UgYnl0ZXMgY2Fubm90IGNvbnRhaW4gYSBub24t
Y2lyY3VsYXIgZGlnZXN0IG9mIHRoZW1zZWx2ZXMsIHRoZSBkaWdlc3Qgb2YgdGhlIGV4YWN0IGVuY29kZWQgcmVjb3JkIE1VU1Qg
YmUgY2FycmllZCBpbiBhIGRldGFjaGVkIGludGVncml0eSBiaW5kaW5nIGFzc29jaWF0ZWQgd2l0aCB0aG9zZSBieXRlcywgc3Vj
aCBhcyBhIHBhY2thZ2UgbWFuaWZlc3QgZW50cnksIHNpZGVjYXIsIGNvbnRlbnQtYWRkcmVzc2VkIHN0b3JlIHJlY29yZCwgb3Ig
dHJhbnNwb3J0IG1ldGFkYXRhLiBUaGF0IGRldGFjaGVkIGJpbmRpbmcgaXMgYSBzdXBwb3J0aW5nIHN0cnVjdHVyZSwgbm90IGFu
IGVpZ2h0aCBjYW5vbmljYWwgb2JqZWN0IGtpbmQuXG5cbklmIGFuIGluLXJlY29yZCBpbnRlZ3JpdHkgbWVtYmVyIGlzIHVzZWQs
IGl0IE1BWSBiaW5kIGEgZGVmaW5lZCBjb21wb25lbnQgb3IgYSBjYW5vbmljYWxpemVkIHByb2plY3Rpb24sIGJ1dCBpdCBNVVNU
IE5PVCBiZSBsYWJlbGVkIHRoZSBkaWdlc3Qgb2YgdGhlIGV4YWN0IGZ1bGwgZW5jb2RlZCByZWNvcmQuIENvbXBvbmVudCBhbmQg
Y2Fub25pY2FsaXplZC1wcm9qZWN0aW9uIGRpZ2VzdHMgTVVTVCBkZWNsYXJlIHRoZWlyIGNvdmVyYWdlIGFuZCBjYW5vbmljYWxp
emF0aW9uIG1ldGhvZC5cblxuUmVmb3JtYXR0aW5nLCB0cmFuc2NvZGluZywgcmVzZXJpYWxpemF0aW9uLCBvciBtaWdyYXRpb24g
dGhhdCBjaGFuZ2VzIGJ5dGVzIGNyZWF0ZXMgYSBuZXcgaW50ZWdyaXR5LWJvdW5kIHJlcHJlc2VudGF0aW9uIGFuZCBwcm92ZW5h
bmNlLiBJdCBNVVNUIE5PVCBzaWxlbnRseSByZXBsYWNlIHRoZSBwcmVzZXJ2ZWQgcmVwcmVzZW50YXRpb24uIEEgYnl0ZS1sZXZl
bCByZXByZXNlbnRhdGlvbiBjaGFuZ2UgZG9lcyBub3QgbmVjZXNzYXJpbHkgY3JlYXRlIGEgbmV3IHNlbWFudGljIGB2ZXJzaW9u
X2lkYDsgdGhlIHJlcHJlc2VudGF0aW9uIGJpbmRpbmcgTVVTVCBtYWtlIHRoYXQgZGlzdGluY3Rpb24gZXhwbGljaXQuXG5cbiMj
IDExLiBDaXRhdGlvbnMsIHNlbGVjdG9ycywgYW5kIHJlc29sdXRpb25cblxuIyMjIDExLjEgQ2l0YXRpb24gaWRlbnRpdHlcblxu
QSBjaXRhdGlvbiBNVVNUIGJpbmQgdG86XG5cbi0gdGFyZ2V0IGBsb2dpY2FsX2lkYDtcbi0gZXhhY3QgdGFyZ2V0IGB2ZXJzaW9u
X2lkYDtcbi0gYXBwbGljYWJsZSBzZWxlY3RvciBvciBzZWxlY3RvcnM7XG4tIGFwcGxpY2FibGUgZXhhY3QtYnl0ZSBvciBjb21w
b25lbnQgaW50ZWdyaXR5IGV2aWRlbmNlLlxuXG5QYXRocyBhbmQgVVJMcyBhcmUgb3B0aW9uYWwgcmVzb2x2ZXIgaGludHMuIFRo
ZXkgTVVTVCBOT1QgYmUgY2l0YXRpb24gaWRlbnRpdHkgYW5kIE1VU1QgTk9UIGNhdXNlIGRyaWZ0IHRvIGFub3RoZXIgdmVyc2lv
bi4gQSBoaW50IE1BWSBjaGFuZ2Ugb25seSB0byBsb2NhdGUgdGhlIHNhbWUgZXhhY3QgdmVyc2lvbi5cblxuIyMjIDExLjIgU2Vs
ZWN0b3IgcmVnaXN0cnlcblxuQ29yZSBzZWxlY3RvciB0eXBlcyBhcmU6XG5cbnwgU2VsZWN0b3IgdHlwZSB8IFJlcXVpcmVkIHNl
bWFudGljIGNvb3JkaW5hdGVzIHxcbnwgLS0tIHwgLS0tIHxcbnwgYHRleHRfc3BhbmAgfCBkZWNsYXJlZCB0ZXh0IHJlcHJlc2Vu
dGF0aW9uIHBsdXMgc3RhcnQgYW5kIGVuZCBvZmZzZXRzIGFuZCBvZmZzZXQgdW5pdCB8XG58IGBkb2N1bWVudF9yZWdpb25gIHwg
cGFnZSBpZGVudGlmaWVyIGFuZCBvcHRpb25hbCBnZW9tZXRyaWMgcmVnaW9uIHdpdGggZGVjbGFyZWQgY29vcmRpbmF0ZSBzeXN0
ZW0gfFxufCBgbWVkaWFfdGltZV9yYW5nZWAgfCBzdGFydCBhbmQgZW5kIHRpbWUgd2l0aCBkZWNsYXJlZCB0aW1lIHVuaXQgYW5k
IHRyYWNrIHdoZW4gYXBwbGljYWJsZSB8XG58IGBzdHJ1Y3R1cmVkX2RhdGFfcGF0aGAgfCBwYXRoIGxhbmd1YWdlIGFuZCBleGFj
dCBwYXRoIGV4cHJlc3Npb24sIHdpdGggSlNPTiBQb2ludGVyIHJlcXVpcmVkIGZvciBKU09OIHxcbnwgYGJ5dGVfcmFuZ2VgIHwg
emVyby1iYXNlZCBzdGFydCBvZmZzZXQgYW5kIGJ5dGUgbGVuZ3RoIGluIHRoZSBpZGVudGlmaWVkIGJ5dGUgcmVwcmVzZW50YXRp
b24gfFxuXG5FbmQgcG9zaXRpb25zIGZvciBzcGFucyBhbmQgdGltZSByYW5nZXMgYXJlIGV4Y2x1c2l2ZSB1bmxlc3MgYW4gaWRl
bnRpZmllZCBwcm9maWxlIGV4cHJlc3NseSBkZWNsYXJlcyBhbm90aGVyIGNvbnZlbnRpb24uIENvbWJpbmVkIHNlbGVjdG9ycyBN
VVNUIGRlY2xhcmUgd2hldGhlciB0aGV5IGFyZSBjdW11bGF0aXZlIGNvbnN0cmFpbnRzLCBhbHRlcm5hdGUgbG9jYXRvcnMsIG9y
IGRpc3RpbmN0IHNlbGVjdGVkIHJlZ2lvbnMuXG5cblByb2ZpbGVzIE1BWSBhZGQgbmFtZXNwYWNlZCBzZWxlY3RvciB0eXBlcyB3
aXRob3V0IGNoYW5naW5nIGNpdGF0aW9uIGlkZW50aXR5IG9yIHJlZGVmaW5pbmcgY29yZSBzZWxlY3RvciBtZWFuaW5nLlxuXG4j
IyMgMTEuMyBSZXNvbHV0aW9uIG91dGNvbWVzXG5cblJlc29sdXRpb24gTVVTVCByZXR1cm4gb25lIG9mIHRoZXNlIHN0cnVjdHVy
ZWQgb3V0Y29tZSBjYXRlZ29yaWVzOlxuXG4tIGByZXNvbHZlZF9leGFjdGA7XG4tIGB0YXJnZXRfdW5hdmFpbGFibGVgO1xuLSBg
dGFyZ2V0X2luYWNjZXNzaWJsZWA7XG4tIGB0YXJnZXRfZGVsZXRlZGA7XG4tIGB0YXJnZXRfcmVkYWN0ZWRgO1xuLSBgc2VsZWN0
b3JfdW5zdXBwb3J0ZWRgO1xuLSBgc2VsZWN0b3JfaW52YWxpZGA7XG4tIGBzZWxlY3RlZF9yZWdpb25fbWlzc2luZ2A7XG4tIGBh
bWJpZ3VvdXNgO1xuLSBgaW50ZWdyaXR5X21pc21hdGNoYDtcbi0gYHJlc29sdmVyX2ZhaWx1cmVgLlxuXG5UaGUgcmVzdWx0IE1V
U1QgaWRlbnRpZnkgdGhlIGF0dGVtcHRlZCBjaXRhdGlvbiwgcmVzb2x2ZXIgYW5kIHZlcnNpb24sIHRpbWUsIGV2aWRlbmNlLCBh
bmQgYXBwbGljYWJsZSBkaXNjbG9zdXJlcy4gQW4gdW5zdWNjZXNzZnVsIG91dGNvbWUgTVVTVCBOT1Qgc2lsZW50bHkgcmVzb2x2
ZSB0byBhbm90aGVyIHRhcmdldCwgdmVyc2lvbiwgbG9jYXRpb24sIG9yIHJlZ2lvbi5cblxuIyMgMTIuIExpZmVjeWNsZSBhbmQg
aGlzdG9yaWNhbCByZWxhdGlvbnNoaXBzXG5cbiMjIyAxMi4xIExpZmVjeWNsZSBldmVudHNcblxuUHJvdG9jb2wgZGVmaW5lcyBh
IHNoYXJlZCBpbW11dGFibGUgbGlmZWN5Y2xlLWV2ZW50IHN0cnVjdHVyZS4gRWFjaCBldmVudCBNVVNUIGlkZW50aWZ5OlxuXG4t
IHN0YWJsZSBldmVudCBJRDtcbi0gb3duaW5nIHJlY29yZCBhbmQgZXhhY3QgdmVyc2lvbjtcbi0gcHJldmlvdXMgYW5kIHJlc3Vs
dGluZyBzdWJzeXN0ZW0gc3RhdGUgd2hlbiBhcHBsaWNhYmxlO1xuLSBldmVudCB0eXBlO1xuLSBvcmlnaW5hbCBhbmQgcHJvY2Vz
c2luZyB0aW1lO1xuLSBhY3RvciBhbmQgYXV0aG9yaXR5IGNvbnRleHQ7XG4tIHJlYXNvbiBhbmQgZXZpZGVuY2U7XG4tIG9yaWdp
bmF0aW5nIHN1YnN5c3RlbTtcbi0gY29ycmVjdGlvbiBvciBwcmVkZWNlc3NvciBsaW5rcyB3aGVuIGFwcGxpY2FibGUuXG5cblN1
YnN5c3RlbXMgZGVmaW5lIHRoZWlyIHN0YXRlIHZvY2FidWxhcmllcyBhbmQgYWxsb3dlZCB0cmFuc2l0aW9ucy4gQUNNUCBNVVNU
IE5PVCBpbXBvc2UgYSB1bml2ZXJzYWwgc3Vic3lzdGVtLXN0YXR1cyBlbnVtLlxuXG5MaWZlY3ljbGUgZXZlbnQgaGlzdG9yeSBp
cyBhdXRob3JpdGF0aXZlLiBBIHN0b3JlZCBjdXJyZW50LXN0YXRlIHByb2plY3Rpb24gTUFZIGJlIHVzZWQgZm9yIGVmZmljaWVu
dCBhY2Nlc3MgYnV0IE1VU1QgYmUgcmVwcm9kdWNpYmxlIGZyb20gdmFsaWRhdGVkIGV2ZW50cyBhbmQgTVVTVCBiZSBpbnZhbGlk
YXRlZCB3aGVuIGluY29uc2lzdGVudCB3aXRoIHRoZW0uIEFuIGVycm9uZW91cyBldmVudCByZWNlaXZlcyBhIGxpbmtlZCBjb3Jy
ZWN0aW9uOyBpdCBpcyBub3QgbXV0YXRlZCBvciBlcmFzZWQuXG5cbiMjIyAxMi4yIFNoYXJlZCBlZGdlIHJlZ2lzdHJ5XG5cbkV2
ZXJ5IGxpbmVhZ2Ugb3IgaGlzdG9yeSBlZGdlIE1VU1QgaWRlbnRpZnkgaXRzIHN0YWJsZSBlZGdlIElELCB0eXBlLCBzb3VyY2Us
IHRhcmdldCwgZGlyZWN0aW9uLCBsb2dpY2FsLXZlcnN1cy1leGFjdCBiaW5kaW5nLCBvcmlnaW4gcHJvdmVuYW5jZSwgYXBwbGlj
YWJsZSB0aW1lLCBhbmQgY3VycmVudCByZXNvbHV0aW9uIHN0YXR1cy5cblxuQ29yZSByZWxhdGlvbnNoaXAgbWVhbmluZ3MgYXJl
OlxuXG58IEVkZ2UgdHlwZSB8IERpcmVjdGlvbiB8IFNoYXJlZCBtZWFuaW5nIHxcbnwgLS0tIHwgLS0tIHwgLS0tIHxcbnwgYGNp
dGVzYCB8IGNpdGluZyByZWNvcmQgdG8gZXhhY3QgdGFyZ2V0IHZlcnNpb24gb3IgcmVnaW9uIHwgVXNlcyB0aGUgdGFyZ2V0IGFz
IGlkZW50aWZpZWQgZXZpZGVuY2Ugb3IgY29udGV4dCB8XG58IGBkZXJpdmVkX2Zyb21gIHwgb3V0cHV0IHZlcnNpb24gdG8gZXhh
Y3QgaW5wdXQgdmVyc2lvbiB8IE91dHB1dCB3YXMgcHJvZHVjZWQgdXNpbmcgdGhlIGlkZW50aWZpZWQgaW5wdXQgfFxufCBgY29y
cmVjdHNgIHwgY29ycmVjdGVkIHZlcnNpb24gdG8gZXJyb25lb3VzIHZlcnNpb24gfCBQcmVzZXJ2ZXMgYSBjb3JyZWN0aW9uIHdp
dGhvdXQgcmV3cml0aW5nIGhpc3RvcnkgfFxufCBgcmVwbGFjZXNgIHwgcmVwbGFjZW1lbnQgcmVjb3JkL3ZlcnNpb24gdG8gcmVw
bGFjZWQgcmVjb3JkL3ZlcnNpb24gfCBSZXBsYWNlbWVudCBpcyBpbnRlbmRlZCBmb3IgdGhlIGRlY2xhcmVkIHNjb3BlIHxcbnwg
YHN1cGVyc2VkZXNgIHwgc3VjY2Vzc29yIHRvIHN1cGVyc2VkZWQgcHJlZGVjZXNzb3IgfCBTdWNjZXNzb3IgaGFzIGFwcHJvdmVk
IHByZWNlZGVuY2UgaW4gdGhlIGRlY2xhcmVkIHNjb3BlIHxcbnwgYHJlY29uY2lsZXNgIHwgcmVjb25jaWxlZCB2ZXJzaW9uIHRv
IGVhY2ggaW5wdXQgYnJhbmNoIHZlcnNpb24gfCBOZXcgdmVyc2lvbiByZWNvbmNpbGVzIG11bHRpcGxlIHByZXNlcnZlZCBzdWNj
ZXNzb3JzIHxcbnwgYHJlamVjdHNgIHwgZGVjaXNpb24tb3duaW5nIHJlY29yZCB0byBldmFsdWF0ZWQgY2FuZGlkYXRlL3ZlcnNp
b24gfCBDYW5kaWRhdGUgd2FzIHJlamVjdGVkIGZvciB0aGUgcmVjb3JkZWQgc2NvcGUgfFxufCBgZXhjbHVkZXNgIHwgc2VsZWN0
aW5nIG9yIGRlcml2aW5nIHJlY29yZCB0byBleGNsdWRlZCB2ZXJzaW9uL3JlZ2lvbiB8IE1hdGVyaWFsIHdhcyBkZWxpYmVyYXRl
bHkgb21pdHRlZCBmcm9tIGEgZGVyaXZlZCBvdXRwdXQgfFxufCBgcmVwcm9jZXNzZXNgIHwgbmV3IG91dHB1dCBvciBleGVjdXRp
b24gdG8gcHJpb3IgaW5wdXQvb3V0cHV0L2V4ZWN1dGlvbiB8IE1hdGVyaWFsIHdhcyBwcm9jZXNzZWQgYWdhaW4gdW5kZXIgaWRl
bnRpZmllZCBjb250ZXh0IHxcbnwgYHZlcmlmaWVzYCB8IFZlcmlmaWNhdGlvbiBSZWNvcmQgdG8gZXhhY3QgY2FuZGlkYXRlIHZl
cnNpb24gfCBDYW5kaWRhdGUgd2FzIGV2YWx1YXRlZCBpbiB0aGUgdmVyaWZpY2F0aW9uIGNhc2UgfFxufCBgc2VsZWN0c2AgfCBD
b25zdW1lciBQYWNrYWdlIHRvIGV4YWN0IHNlbGVjdGVkIG9iamVjdCB2ZXJzaW9uIHwgT2JqZWN0IHdhcyBzZWxlY3RlZCBmb3Ig
dGhlIHBhY2thZ2Ugc2NvcGUgfFxufCBgaW5jbHVkZXNgIHwgQ29uc3VtZXIgUGFja2FnZSB0byBleGFjdCBlbWJlZGRlZCBvciBy
ZWZlcmVuY2VkIGl0ZW0gfCBJdGVtIGlzIHJlcHJlc2VudGVkIGluIHRoZSBwYWNrYWdlIG1hbmlmZXN0IHxcblxuUmVmZXJlbmNl
IG93bnMgdGhlIHJlZ2lzdHJ5IGFuZCBNVVNUIGRlZmluZSBwZXJtaXR0ZWQgc291cmNlIGFuZCB0YXJnZXQga2luZHMsIGNhcmRp
bmFsaXR5LCBjeWNsZSBydWxlcywgYW5kIGludmVyc2VzIGluIHRoZSBsYXRlciBSZWZlcmVuY2Utc3BlY2lmaWMgY29udHJhY3Qu
IFVudGlsIHRoYXQgY29udHJhY3QgaXMgYXBwcm92ZWQsIHRoaXMgdGFibGUgZGVmaW5lcyBzaGFyZWQgbWVhbmluZ3MgYnV0IGRv
ZXMgbm90IGF1dGhvcml6ZSBpbXBsZW1lbnRhdGlvbnMgdG8gaW52ZW50IHBlcm1pc3NpdmUgY2FyZGluYWxpdGllcy5cblxuQ29y
cmVjdGlvbiwgcmVwbGFjZW1lbnQsIHN1cGVyc2Vzc2lvbiwgcmVqZWN0aW9uLCBleGNsdXNpb24sIHJlcHJvY2Vzc2luZywgZGVs
ZXRpb24sIGFuZCByZWRhY3Rpb24gTVVTVCByZW1haW4gZGlzdGluY3QuIEN1cnJlbnQtYXV0aG9yaXRhdGl2ZSBzdGF0dXMgTVVT
VCBkZXJpdmUgZnJvbSBhcHByb3ZlZCBsaWZlY3ljbGUgYW5kIHJlbGF0aW9uc2hpcCBldmlkZW5jZSwgbm90IHRpbWVzdGFtcCBy
ZWNlbmN5IGFsb25lLlxuXG5Db25jdXJyZW50IHN1Y2Nlc3NvcnMgTVVTVCByZW1haW4gdmlzaWJsZS4gUmVjb25jaWxpYXRpb24g
Y3JlYXRlcyBhIG5ldyB2ZXJzaW9uIGxpbmtlZCB0byBldmVyeSByZWNvbmNpbGVkIGJyYW5jaCB3aXRob3V0IG1vZGlmeWluZyB0
aG9zZSBicmFuY2hlcy5cblxuIyMgMTMuIFByb3ZlbmFuY2UgYW5kIG9wZXJhdGlvbiBldmVudHNcblxuRWFjaCBzZW1hbnRpY2Fs
bHkgbWVhbmluZ2Z1bCBvcGVyYXRpb24gTVVTVCByZWNvcmQgYW4gaW5kZXBlbmRlbnRseSByZWZlcmVuY2VhYmxlIHByb3ZlbmFu
Y2UgZXZlbnQgb3duZWQgYnkgdGhlIGNhbm9uaWNhbCByZWNvcmQgcHJvZHVjZWQgb3IgcHJpbmNpcGFsbHkgYWZmZWN0ZWQgYnkg
dGhlIG9yaWdpbmF0aW5nIHN1YnN5c3RlbS5cblxuQW4gZXZlbnQgTVVTVCBpZGVudGlmeTpcblxuLSBgZXZlbnRfaWRgIGFuZCBg
b3BlcmF0aW9uX2luc3RhbmNlX2lkYDtcbi0gb3JpZ2luYXRpbmcgc3Vic3lzdGVtO1xuLSBvcGVyYXRpb24gdHlwZSBhbmQgZXhh
Y3QgdmVyc2lvbjtcbi0gZXhhY3QgaW5wdXQgYW5kIG91dHB1dCB2ZXJzaW9uIHJlZmVyZW5jZXM7XG4tIHNlcXVlbmNlLCBwYXJl
bnQsIGFuZCBjb3JyZWxhdGlvbiBjb250ZXh0IHdoZW4gYXBwbGljYWJsZTtcbi0gb3JpZ2luYWwgYW5kIHByb2Nlc3NpbmcgdGlt
ZXM7XG4tIGFjdG9yLCBhdXRvbWF0ZWQgYWdlbnQsIGFuZCBhdXRob3JpdHkgY29udGV4dCBhcyBhcHBsaWNhYmxlO1xuLSBwYXJh
bWV0ZXJzIG9yIGV4YWN0IGNvbmZpZ3VyYXRpb24tdmVyc2lvbiByZWZlcmVuY2VzIHdoZW4gcmVsZXZhbnQ7XG4tIG91dGNvbWU6
IGBjb21wbGV0ZWAsIGBwYXJ0aWFsYCwgYGZhaWxlZGAsIG9yIGB1bmtub3duYDtcbi0gZXJyb3JzLCBvbWlzc2lvbnMsIHVucmVz
b2x2ZWQgZXZpZGVuY2UsIGFuZCBsaW1pdGF0aW9ucztcbi0gc3VwcG9ydGluZyBpbnRlZ3JpdHkgYW5kIHZhbGlkYXRpb24gZXZp
ZGVuY2UuXG5cbkNvbXBvdW5kIG9wZXJhdGlvbnMgdXNlIHBhcmVudCBhbmQgY2hpbGQgZXZlbnRzLiBPcmRlcmluZyBNVVNUIGJl
IGV4cGxpY2l0IHdoZXJlIHNlcXVlbmNlIG1hdHRlcnMgYW5kIE1VU1QgTk9UIGJlIGluZmVycmVkIG9ubHkgZnJvbSB0aW1lc3Rh
bXBzLlxuXG5UaGUgb3JpZ2luYXRpbmcgc3Vic3lzdGVtIGlzIGF1dGhvcml0YXRpdmUgZm9yIHRoZSBldmVudCBtZWFuaW5nLiBS
ZWZlcmVuY2Ugbm9ybWFsaXphdGlvbiBNVVNUIGxpbmsgYm90aCB0aGUgc291cmNlIGV2ZW50IGFuZCB0aGUgbm9ybWFsaXphdGlv
biBldmVudCBhbmQgTVVTVCBOT1Qgc3RyZW5ndGhlbiB1bmNlcnRhaW4gb3IgaW5jb21wbGV0ZSBwcm92ZW5hbmNlLlxuXG4jIyAx
NC4gU2hhcmVkIGRpc2Nsb3N1cmVzXG5cblRoZSBzaGFyZWQgZGlzY2xvc3VyZSByZWdpc3RyeSBpbmNsdWRlczpcblxuLSBgdW5j
ZXJ0YWludHlgO1xuLSBgY29uZmxpY3RgO1xuLSBgb21pc3Npb25gO1xuLSBgdW5hdmFpbGFibGVfaW5mb3JtYXRpb25gO1xuLSBg
ZGVyaXZlZF9vdXRwdXRfZXhjbHVzaW9uYDtcbi0gYGFjY2Vzc19yZXN0cmljdGlvbmA7XG4tIGByZWRhY3Rpb25gO1xuLSBgZXZp
ZGVuY2VfZ2FwYDtcbi0gYHByb3ZlbmFuY2VfZ2FwYDtcbi0gYGNvbXBhdGliaWxpdHlfbGltaXRhdGlvbmA7XG4tIGByZXByb2R1
Y2liaWxpdHlfbGltaXRhdGlvbmA7XG4tIGBvdGhlcl9rbm93bl9saW1pdGF0aW9uYC5cblxuRWFjaCBkaXNjbG9zdXJlIE1VU1Qg
aWRlbnRpZnk6XG5cbi0gc3RhYmxlIGRpc2Nsb3N1cmUgSUQgd2hlbiBpbmRlcGVuZGVudGx5IHJlZmVyZW5jZWQ7XG4tIGRpc2Ns
b3N1cmUgdHlwZTtcbi0gc2NvcGUgYW5kIGFmZmVjdGVkIHJlY29yZHMsIGZpZWxkcywgdmVyc2lvbnMsIG9yIHJlZ2lvbnM7XG4t
IG9yaWdpbiBhbmQgYXBwbGljYWJsZSBhY3RvciBvciBzdWJzeXN0ZW07XG4tIGV2aWRlbmNlIG9yIHJhdGlvbmFsZTtcbi0gYXBw
bGljYWJsZSB0aW1lO1xuLSByZXNvbHV0aW9uIHN0YXR1cztcbi0gbGlua3MgdG8gcmVsYXRlZCBvciBzdXBlcnNlZGluZyBkaXNj
bG9zdXJlcztcbi0gcG9saWN5LW1pbmltaXplZCBkZXRhaWwgd2hlbiBhY2Nlc3MsIHJlZGFjdGlvbiwgb3IgZGVsZXRpb24gcnVs
ZXMgYXBwbHkuXG5cbkZyZWUgdGV4dCBNQVkgc3VwcGxlbWVudCBidXQgTVVTVCBOT1QgcmVwbGFjZSBzdHJ1Y3R1cmVkIG1lYW5p
bmcuXG5cbkFueSBzdW1tYXJ5LCBLbm93bGVkZ2UgT2JqZWN0LCBvciBDb25zdW1lciBQYWNrYWdlIHByb2plY3Rpb24gTVVTVCBw
cmVzZXJ2ZSBhcHBsaWNhYmxlIHVucmVzb2x2ZWQgZGlzY2xvc3VyZXMgYW5kIGxpbmtzIHRvIGZ1bGxlciByZWNvcmRzLCBpZGVu
dGlmeSB0cmFuc2Zvcm1hdGlvbnMgb3IgYWdncmVnYXRpb24sIGFuZCBwcmVzZXJ2ZSBtYXRlcmlhbGx5IGNvbmZsaWN0aW5nIHBv
c2l0aW9ucy4gQSBwcm9qZWN0aW9uIE1VU1QgTk9UIGNvbnZlcnQgbWlzc2luZyBpbmZvcm1hdGlvbiBpbnRvIGNlcnRhaW50eSBv
ciB0cmVhdCBjb25maWRlbmNlLCBjb21wbGV0ZW5lc3MsIGVsaWdpYmlsaXR5LCBzY2hlbWEgdmFsaWRpdHksIG9yIHBhY2thZ2Ug
dmFsaWRhdGlvbiBhcyB0cnV0aCBvciBhcHByb3ZhbC5cblxuIyMgMTUuIENhbm9uaWNhbCBwYXlsb2FkIG9ibGlnYXRpb25zXG5c
blRoaXMgc2VjdGlvbiBkZWZpbmVzIHNoYXJlZCBtaW5pbXVtcyBhbmQgb3duZXJzaGlwIGJvdW5kYXJpZXMuIERldGFpbGVkIHBh
eWxvYWQgZmllbGRzLCBzdGF0ZSBtYWNoaW5lcywgYW5kIHZhbGlkYXRpb24gcmVtYWluIGluIGxhdGVyIHN1YnN5c3RlbSBjb250
cmFjdHMuXG5cbiMjIyAxNS4xIFNvdXJjZSBBcnRpZmFjdFxuXG5UaGUgSW5nZXN0aW9uLW93bmVkIHBheWxvYWQgTVVTVCBwcmVz
ZXJ2ZSBhdXRob3JpemVkIHNvdXJjZSBjb250ZW50IG9yIGFuIGV4cGxpY2l0IHBvbGljeS1wZXJtaXR0ZWQgYWJzZW5jZSwgYWNx
dWlzaXRpb24gY29udGV4dCwgYXV0aG9yaXphdGlvbiBjb250ZXh0LCBzb3VyY2Utc3BlY2lmaWMgcmVwcmVzZW50YXRpb24gaW5m
b3JtYXRpb24gbmVlZGVkIGZvciByZXZpZXcsIGludGVncml0eSBhY3Rpdml0eSwgb21pc3Npb25zLCBhbmQgbGltaXRhdGlvbnMu
XG5cblJldGFpbmVkIGNvbnRlbnQgaXMgaW1tdXRhYmxlLiBDb3JyZWN0aW9uIG9yIHJlcGxhY2VtZW50IGNyZWF0ZXMgbGlua2Vk
IHZlcnNpb25zIG9yIHJlY29yZHMuIFBvbGljeSBkZWxldGlvbiBmb2xsb3dzIHNlY3Rpb24gMTYuXG5cbiMjIyAxNS4yIEtub3ds
ZWRnZSBDYW5kaWRhdGVcblxuVGhlIEV4dHJhY3Rpb24tb3duZWQgcGF5bG9hZCBNVVNUIHJlcHJlc2VudCBvbmUgcHJvcG9zZWQg
a25vd2xlZGdlIHVuaXQsIGNpdGUgb25lIG9yIG1vcmUgZXhhY3Qgc291cmNlIHJlZ2lvbnMsIGlkZW50aWZ5IGFwcGxpY2FibGUg
Y2xhc3NpZmljYXRpb24gY29udGV4dCBhbmQgdmVyc2lvbnMsIGFuZCBwcmVzZXJ2ZSBleHRyYWN0aW9uIHByb3ZlbmFuY2UsIGV4
Y2x1c2lvbnMsIGVycm9ycywgdHJ1bmNhdGlvbiwgYW5kIGluY29tcGxldGUgcmVzdWx0cy5cblxuQSBjYW5kaWRhdGUgaXMgZGlz
dGluY3QgZnJvbSBpdHMgc291cmNlLCBWZXJpZmljYXRpb24gUmVjb3JkLCBhbmQgS25vd2xlZGdlIE9iamVjdC4gQXV0b21hdGVk
IGNvbmZpZGVuY2UgYW5kIGNsYXNzaWZpY2F0aW9uIGRvIG5vdCBlc3RhYmxpc2ggdHJ1dGggb3IgYXBwcm92YWwuXG5cbiMjIyAx
NS4zIFZlcmlmaWNhdGlvbiBSZWNvcmRcblxuRWFjaCBWZXJpZmljYXRpb24gUmVjb3JkIHJlcHJlc2VudHMgb25lIGFwcGVuZC1v
bmx5IHZlcmlmaWNhdGlvbiBjYXNlIGFuZCBiaW5kcyB0byBvbmUgb3IgbW9yZSBleGFjdCBLbm93bGVkZ2UgQ2FuZGlkYXRlIHZl
cnNpb25zIGV2YWx1YXRlZCB0b2dldGhlciB1bmRlciBvbmUgZGVjbGFyZWQgc2NvcGUuXG5cblRoZSBwYXlsb2FkIE1VU1QgcHJl
c2VydmUgZWFjaCBldmFsdWF0aW9uIGFjdGl2aXR5LCBtZXRob2QvdmVyc2lvbiwgZXZhbHVhdG9yLCBldmlkZW5jZSwgdGltZSwg
bGltaXRhdGlvbiwgYW5kIGEgc2VwYXJhdGUgb3V0Y29tZSBmb3IgZXZlcnkgY2FuZGlkYXRlLiBDb25mbGljdHMsIGluY29tcGxl
dGUgZXZpZGVuY2UsIGRpc3NlbnQsIGFuZCB1bmNlcnRhaW50eSByZW1haW4gdmlzaWJsZS5cblxuRWxpZ2liaWxpdHkgTVVTVCBp
ZGVudGlmeSB0aGUgZXhhY3QgQUNNUCBhY3Rpb24gaXQgcGVybWl0cywgc3VjaCBhcyBjcmVhdGlvbiBvciB1cGRhdGUgb2YgYSBL
bm93bGVkZ2UgT2JqZWN0LiBFbGlnaWJpbGl0eSBNVVNUIE5PVCBiZSBlbmNvZGVkIGFzIHVuaXZlcnNhbCB0cnV0aCwgZ2VuZXJh
bCBvcmdhbml6YXRpb25hbCBhcHByb3ZhbCwgcmV0cmlldmFsIGF1dGhvcml0eSwgZG93bnN0cmVhbSBhY2NlcHRhbmNlLCBvciBy
ZWNlaXZlciBnb3Zlcm5hbmNlLlxuXG5BdXRvbWF0ZWQgZXZhbHVhdGlvbiBNQVkgaW5mb3JtIGVsaWdpYmlsaXR5IGJ1dCBjYW5u
b3Qgc2F0aXNmeSBhIGh1bWFuLWRlY2lzaW9uIHJlcXVpcmVtZW50LiBSZWV2YWx1YXRpb24sIGFtZW5kbWVudCwgb3Igc3VwZXJz
ZXNzaW9uIGNyZWF0ZXMgbGlua2VkIGhpc3RvcnkuXG5cbiMjIyAxNS40IEtub3dsZWRnZSBPYmplY3RcblxuRWFjaCBLbm93bGVk
Z2UgT2JqZWN0IHJlcHJlc2VudHMgb25lIGNvaGVyZW50LCBkZWNsYXJlZCBnb3Zlcm5lZCBrbm93bGVkZ2UgdW5pdCBhbmQgdXNl
cyBpbW11dGFibGUgZXhhY3QgdmVyc2lvbnMuXG5cblRoZSBwYXlsb2FkIE1BWSBjb21iaW5lIG11bHRpcGxlIGV4YWN0IGNhbmRp
ZGF0ZSB2ZXJzaW9ucyBvbmx5IHdoZW4gdGhleSBzaGFyZSB0aGUgZGVjbGFyZWQgdW5pdCBzY29wZSBhbmQgZXZlcnkgY29udHJp
YnV0aW9uIHJlbWFpbnMgc2VwYXJhdGVseSB0cmFjZWFibGUuIENyZWF0aW9uIG9yIHVwZGF0ZSByZXF1aXJlcyBhbiBhcHBsaWNh
YmxlIFZlcmlmaWNhdGlvbiBlbGlnaWJpbGl0eSBvdXRjb21lIGZvciB0aGF0IGV4YWN0IGFjdGlvbi5cblxuQW4gdXBkYXRlIHJl
dGFpbnMgYGxvZ2ljYWxfaWRgIG9ubHkgd2hpbGUgc3ViamVjdCwgc2NvcGUsIGFuZCBtZWFuaW5nIHJlbWFpbiB0aGUgc2FtZSBn
b3Zlcm5lZCB1bml0LiBBIG1hdGVyaWFsIGNoYW5nZSBjcmVhdGVzIGEgbmV3IGBsb2dpY2FsX2lkYCBhbmQgYW4gZXhwbGljaXQg
ZGVyaXZhdGlvbiwgcmVwbGFjZW1lbnQsIG9yIHN1cGVyc2Vzc2lvbiBlZGdlLlxuXG5FdmVyeSBjb250cmlidXRpbmcgY2FuZGlk
YXRlLCBWZXJpZmljYXRpb24gUmVjb3JkLCBodW1hbiBkZWNpc2lvbiwgZGlzY2xvc3VyZSwgYW5kIHNvdXJjZSBsaW5lYWdlIE1V
U1QgcmVtYWluIGxpbmtlZC4gVW5yZXNvbHZlZCBjb25mbGljdCByZW1haW5zIHZpc2libGUuIE5vIGluLXBsYWNlIG92ZXJ3cml0
ZSBvciBwZXJzaXN0ZW50IFZlcmlmaWVkIEtub3dsZWRnZSBvYmplY3QgaXMgcGVybWl0dGVkLlxuXG4jIyMgMTUuNSBSZWZlcmVu
Y2UgUmVjb3JkXG5cblRoZSBSZWZlcmVuY2Utb3duZWQgcGF5bG9hZCBNVVNUIHJlcHJlc2VudCByZXNvbHZhYmxlIGNpdGF0aW9u
LCBsaW5lYWdlLCBoaXN0b3JpY2FsLWVkZ2UsIG5vcm1hbGl6YXRpb24sIG9yIHJlc29sdXRpb24gZXZpZGVuY2Ugd2l0aG91dCBi
ZWNvbWluZyBhbiBhbHRlcm5hdGUgc291cmNlIHN0b3JlIG9yIHJlcGxhY2luZyBvcmlnaW5hdGluZyBwcm92ZW5hbmNlLlxuXG5B
IHJlc29sdmFibGUgcmVmZXJlbmNlIHByb3ZlcyBuZWl0aGVyIHRydXRoIG5vciBhdXRob3JpemF0aW9uLlxuXG4jIyMgMTUuNiBX
b3JrZmxvdyBFeGVjdXRpb24gUmVjb3JkXG5cbkVhY2ggV29ya2Zsb3cgRXhlY3V0aW9uIFJlY29yZCByZXByZXNlbnRzIG9uZSBk
ZWNsYXJlZCB3b3JrZmxvdyBpbnZvY2F0aW9uLiBJdHMgQXV0b21hdGlvbi1vd25lZCBwYXlsb2FkIE1VU1QgaWRlbnRpZnkgdGhl
IGV4YWN0IHdvcmtmbG93IGRlZmluaXRpb24vdmVyc2lvbiwgaW5pdGlhdG9yLCBzY29wZSwgZXhhY3QgaW5wdXRzLCBhdXRob3Jp
dHkgY29udGV4dCwgbGlua2VkIG9wZXJhdGlvbnMgYW5kIHByb3ZlbmFuY2UsIGFwcGVuZC1vbmx5IGV4ZWN1dGlvbiBldmVudHMs
IGF0dGVtcHRzLCBnYXRlcywgZmFpbHVyZXMsIHBhcnRpYWwgcmVzdWx0cywgcmV0cmllcywgcmVzdW1wdGlvbnMsIGFuZCBjb21w
ZW5zYXRpbmcgb3BlcmF0aW9ucy5cblxuQSBodW1hbiBnYXRlIGlzIHNhdGlzZmllZCBvbmx5IGJ5IGFuIGFwcGxpY2FibGUsIHVu
ZXhwaXJlZCBodW1hbiBkZWNpc2lvbiB3aG9zZSBzY29wZSBleHByZXNzbHkgcGVybWl0cyB0aGUgYWN0aW9uLiBBdXRvbWF0aW9u
IE1VU1QgTk9UIGluZmVyLCBicm9hZGVuLCBvciBtYW51ZmFjdHVyZSBhcHByb3ZhbC5cblxuRWFjaCByZXRyeSBpcyBhIG5ldyBs
aW5rZWQgYXR0ZW1wdC4gQW4gaWRlbXBvdGVuY3kga2V5IE1VU1QgYmUgc2NvcGVkIHRvIHdvcmtmbG93IGRlZmluaXRpb24sIG9w
ZXJhdGlvbiwgZXhhY3QgaW5wdXRzLCBhbmQgcmVsZXZhbnQgYXV0aG9yaXR5LiBDaGFuZ2VkIGlucHV0IG9yIGF1dGhvcml0eSBy
ZXF1aXJlcyBhIG5ldyBzY29wZS4gQUNNUCBkb2VzIG5vdCBwcm9taXNlIGV4YWN0bHktb25jZSBleGVjdXRpb24uIER1cGxpY2F0
ZSwgaW5kZXRlcm1pbmF0ZSwgYW5kIHBhcnRpYWxseSBjb21wbGV0ZWQgb3V0Y29tZXMgcmVtYWluIHZpc2libGUuIENvbXBlbnNh
dGlvbiBpcyBhIG5ldyBvcGVyYXRpb24gYW5kIGRvZXMgbm90IGVyYXNlIGhpc3RvcnkuXG5cbiMjIyAxNS43IENvbnN1bWVyIFBh
Y2thZ2VcblxuRWFjaCBDb25zdW1lciBQYWNrYWdlIGlzIGltbXV0YWJsZSBhbmQgaW5kZXBlbmRlbnRseSByZXF1ZXN0ZWQuIFRo
ZSBQYWNrYWdpbmctb3duZWQgcGF5bG9hZCBNVVNUIGNvbnRhaW4gaXRzIHBhY2thZ2UgbWFuaWZlc3QgYW5kIGlkZW50aWZ5IHBh
Y2thZ2UgdHlwZS9wcm9maWxlL3ZlcnNpb24sIGludGVuZGVkIGNvbnN1bWVyLCBzZWxlY3Rpb24gc2NvcGUsIGV4YWN0IHNlbGVj
dGVkIG9iamVjdCBhbmQgdmVyc2lvbiBJRHMsIGludGVncml0eS9zY2hlbWEgZXZpZGVuY2UsIGluY2x1c2lvbiBhbmQgZXhjbHVz
aW9uIGNvbnRleHQsIHRyYW5zZm9ybWF0aW9ucywgbGluZWFnZSwgZGlzY2xvc3VyZXMsIHJlcHJvZHVjaWJpbGl0eSBsaW1pdHMs
IGFuZCBtYXRlcmlhbGl6YXRpb24gbW9kZSBmb3IgZXZlcnkgaXRlbS5cblxuQWxsb3dlZCBtYXRlcmlhbGl6YXRpb24gbW9kZXMg
YXJlIGBlbWJlZGRlZGAsIGBhY21wX3JlZmVyZW5jZWAsIGFuZCBgZXh0ZXJuYWxfcG9pbnRlcmAsIHN1YmplY3QgdG8gdGhlIGV4
YWN0IHBhY2thZ2UgcHJvZmlsZS4gUmVmZXJlbmNlcyBiaW5kIGV4YWN0IHZlcnNpb25zLiBFbWJlZGRlZCB0cmFuc2Zvcm1hdGlv
bnMgcmV0YWluIG9yaWdpbmFsIGxpbmtzIGFuZCBzZXBhcmF0ZSBpbnRlZ3JpdHkgZXZpZGVuY2UuXG5cblVucmVzb2x2ZWQgb3Ig
aW5hY2Nlc3NpYmxlIHJlZmVyZW5jZXMgYXJlIGFsbG93ZWQgb25seSB3aGVuIHRoZSBwcm9maWxlIHBlcm1pdHMgdGhlbSBhbmQg
dGhlIGxpbWl0YXRpb24gaXMgZXhwbGljaXQuIFBhY2thZ2UgdmFsaWRhdGlvbiBkb2VzIG5vdCBpbXBseSB0cnV0aCwgYXBwcm92
YWwsIGNvbXBhdGliaWxpdHksIHN1Y2Nlc3NmdWwgaW1wb3J0LCBvciBkb3duc3RyZWFtIGFjY2VwdGFuY2UuXG5cblJlY2VpdmVy
LXJlcG9ydGVkIGFja25vd2xlZGdtZW50LCByZWplY3Rpb24sIHBhcnRpYWwgaW1wb3J0LCBvciBmYWlsdXJlIGlzIGFwcGVuZC1v
bmx5IGhhbmRvZmYgZXZpZGVuY2UuIEl0IGRvZXMgbm90IG11dGF0ZSB0aGUgcGFja2FnZSBvciBtYW51ZmFjdHVyZSByZWNlaXZl
ciBhY2NlcHRhbmNlLlxuXG4jIyAxNi4gUmV0ZW50aW9uLCBkZWxldGlvbiwgYW5kIHJlZGFjdGlvblxuXG5SZXRlbnRpb24gYW5k
IGRlbGV0aW9uIGF1dGhvcml0eSByZW1haW4gZXh0ZXJuYWwuIEFDTVAgTVVTVCBOT1QgZGVmaW5lIHJldGVudGlvbiBwZXJpb2Rz
LCBkZWNpZGUgZGVsZXRpb24gZWxpZ2liaWxpdHksIG9yIGdyYW50IGRlbGV0aW9uIGF1dGhvcml0eS5cblxuV2hlbiBwZXJtaXR0
ZWQsIGEgZGVsZXRpb24gb3IgcmVkYWN0aW9uIGV2ZW50IGlkZW50aWZpZXM6XG5cbi0gZXhhY3QgZXh0ZXJuYWwgcG9saWN5IGFu
ZCB2ZXJzaW9uIG9yIGF1dGhvcml0eSByZWZlcmVuY2U7XG4tIGF1dGhvcml6ZWQgYWN0b3Igb3IgcHJvY2Vzcztcbi0gYWZmZWN0
ZWQgbG9naWNhbCByZWNvcmRzLCBleGFjdCB2ZXJzaW9ucywgb3IgcmVnaW9ucztcbi0gcmVxdWVzdGVkIGFuZCBlZmZlY3RpdmUg
dGltZXM7XG4tIGFjdGlvbiB0eXBlO1xuLSBzY29wZSBhbmQgb3V0Y29tZTtcbi0ga25vd24gbGltaXRhdGlvbnM7XG4tIGNhdGVn
b3JpZXMgb2YgcmVzaWR1YWwgZXZpZGVuY2UgcGVybWl0dGVkIGJ5IHBvbGljeS5cblxuT25seSBwb2xpY3ktcGVybWl0dGVkIG1p
bmltdW0gZXZpZGVuY2UgbWF5IHN1cnZpdmUuIFRvbWJzdG9uZXMsIGVkZ2VzLCBzZWxlY3RvcnMsIGhhc2hlcywgaWRlbnRpZmll
cnMsIHJlYXNvbnMsIGFuZCBwb2xpY3kgZGV0YWlscyBNVVNUIGJlIG9taXR0ZWQgb3IgbWluaW1pemVkIHdoZW4gcG9saWN5IHBy
b2hpYml0cyB0aGVtLlxuXG5BIHJlZmVyZW5jZSBNVVNUIE5PVCByZWRpcmVjdCB0byBzdWJzdGl0dXRlIGNvbnRlbnQuIFdoZW4g
cGVybWl0dGVkLCByZXNvbHV0aW9uIHJldHVybnMgZXhwbGljaXQgZGVsZXRpb24sIHJlZGFjdGlvbiwgb3IgdW5hdmFpbGFiaWxp
dHkuIElmIG5vIHRhcmdldCBpZGVudGlmaWVyIG9yIGV2ZW50IGRldGFpbCBtYXkgcmVtYWluLCB0aGUgcmVmZXJyaW5nIHJlY29y
ZCByZXRhaW5zIG9ubHkgdGhlIGxlYXN0IGluZm9ybWF0aXZlIGNvbXBsaWFudCBtYXJrZXLigJRvciBubyByZXNpZHVhbCBldmlk
ZW5jZeKAlGFuZCBkaXNjbG9zZXMgdGhlIHJlc3VsdGluZyBsaW5lYWdlIGxpbWl0YXRpb24gd2hlcmUgYWxsb3dlZC5cblxuIyMg
MTcuIFZlcnNpb25zLCBwcm9maWxlcywgY29tcGF0aWJpbGl0eSwgYW5kIGV4dGVuc2lvbnNcblxuUHJvdG9jb2wsIHNjaGVtYSwg
Y2xhc3NpZmljYXRpb24tcmVnaXN0cnksIHByb2ZpbGUsIHRyYW5zZm9ybWF0aW9uLCB2YWxpZGF0aW9uLXJ1bGVzZXQsIGFuZCBz
dWJzeXN0ZW0tY29udHJhY3QgdmVyc2lvbnMgYXJlIGRpc3RpbmN0LiBBIHJlY29yZCBNVVNUIGlkZW50aWZ5IGVhY2ggb25lIHRo
YXQgZ292ZXJucyBpdHMgaW50ZXJwcmV0YXRpb24uXG5cblB1Ymxpc2hlZCBzY2hlbWFzIGFuZCB2ZXJzaW9uZWQgZGVmaW5pdGlv
bnMgYXJlIGltbXV0YWJsZS4gQ29tcGF0aWJpbGl0eSBNVVNUIGJlIGV4cGxpY2l0bHkgZGVjbGFyZWQgYW5kIE1VU1QgTk9UIGJl
IGluZmVycmVkIGZyb20gdmVyc2lvbiBudW1iZXJpbmcsIG1hdGNoaW5nIG1ham9yIHZlcnNpb25zLCBzY2hlbWEgdmFsaWRpdHks
IG9yIGlnbm9yZWQgdW5rbm93biBmaWVsZHMuXG5cblByb2ZpbGVzIE1VU1Q6XG5cbi0gaGF2ZSBhbiBpbW11dGFibGUgYWJzb2x1
dGUgcHJvZmlsZSBJRCBhbmQgZXhhY3QgdmVyc2lvbjtcbi0gaWRlbnRpZnkgdGhlIGJhc2Ugc2NoZW1hIGFuZCB2ZXJzaW9uO1xu
LSBkZWNsYXJlIHdoZXRoZXIgdGhleSBhcmUgcmVxdWlyZWQgb3Igb3B0aW9uYWw7XG4tIGRlY2xhcmUgY29tcGF0aWJpbGl0eSBh
bmQgbWlncmF0aW9uIHJ1bGVzO1xuLSBhZGQgY29uc3RyYWludHMgd2l0aG91dCB3ZWFrZW5pbmcgb3IgcmVkZWZpbmluZyBjb3Jl
IHNlbWFudGljcy5cblxuRXh0ZW5zaW9ucyBNVVNUIHVzZSBvd25lci1jb250cm9sbGVkIG5hbWVzcGFjZXMgYW5kIGltbXV0YWJs
ZSB2ZXJzaW9uZWQgZGVmaW5pdGlvbnMuIFVua25vd24gb3B0aW9uYWwgZXh0ZW5zaW9uIGNvbnRlbnQgTUFZIGJlIHByb2Nlc3Nl
ZCBvbmx5IHdoZW4gY29yZSBtZWFuaW5nIHJlbWFpbnMgdW5hbWJpZ3VvdXMgYW5kIHRoZSBjb250ZW50IGlzIHByZXNlcnZlZCBm
b3Igcm91bmQtdHJpcHBpbmcuIEFuIHVuc3VwcG9ydGVkIHJlcXVpcmVkIGV4dGVuc2lvbiBwcm9kdWNlcyBgdW5zdXBwb3J0ZWRg
LCBub3QgYSBwYXJ0aWFsIHN1Y2Nlc3MgZGlzZ3Vpc2VkIGFzIGNvbmZvcm1hbmNlLlxuXG5CcmVha2luZyBzZW1hbnRpYyBjaGFu
Z2VzIHJlcXVpcmUgYSBuZXcgY29udHJhY3Qgb3IgcHJvZmlsZSB2ZXJzaW9uIGFuZCBkb2N1bWVudGVkIG1pZ3JhdGlvbiBydWxl
cy4gQ29tcGF0aWJsZSBhZGRpdGlvbnMgc3RpbGwgcmVxdWlyZSBhIHB1Ymxpc2hlZCBjb21wYXRpYmlsaXR5IGRlY2xhcmF0aW9u
LiBEZXByZWNhdGlvbiBkb2VzIG5vdCBpbnZhbGlkYXRlIHByaW9yIHJlY29yZHMgb3Igc2lsZW50bHkgcmVsYWJlbCB0aGVtLlxu
XG5VbnN1cHBvcnRlZCB2ZXJzaW9ucyBNVVNUIGJlIHF1YXJhbnRpbmVkIHdpdGhvdXQgcmVpbnRlcnByZXRhdGlvbi4gQSBtaWdy
YXRpb24gcHJlc2VydmVzIHRoZSBvcmlnaW5hbCwgY3JlYXRlcyBhIHNlcGFyYXRlbHkgaWRlbnRpZmllZCB0cmFuc2Zvcm1lZCBy
ZXByZXNlbnRhdGlvbiwgcmVjb3JkcyBjb21wbGV0ZSBwcm92ZW5hbmNlIGFuZCBkaXNjbG9zdXJlcywgYW5kIHJlcG9ydHMgZmFp
bHVyZSBvciBwYXJ0aWFsIG91dGNvbWUgd2l0aG91dCByZXBsYWNpbmcgdGhlIG9yaWdpbmFsLlxuXG4jIyAxOC4gU2NoZW1hIGNh
dGFsb2cgYW5kIG1vZHVsZSBtYXBcblxuTWFjaGluZSBzY2hlbWFzIHJlbWFpbiBmdXR1cmUgZ292ZXJuZWQgd29yay4gV2hlbiBh
dXRob3JpemVkLCB0aGUgcHJvc2UgY29udHJhY3QgbWFwcyB0byB0aGVzZSBwcm9wb3NlZCBtb2R1bGVzOlxuXG58IE1vZHVsZSB8
IEludGVuZGVkIGNvdmVyYWdlIHxcbnwgLS0tIHwgLS0tIHxcbnwgYGFjbXAtZW52ZWxvcGVgIHwgVG9wLWxldmVsIGZvcm0sIG9i
amVjdCByZWdpc3RyeSwgY29tbW9uIGVudmVsb3BlLCBwcmVzZW5jZS9hYnNlbmNlIHxcbnwgYGFjbXAtaWRlbnRpdHlgIHwgSURz
LCBpc3N1ZXJzLCBleHRlcm5hbC1JRCBtYXBwaW5ncyB8XG58IGBhY21wLXRpbWUtYWN0b3ItYXV0aG9yaXR5YCB8IFRpbWUsIGFj
dG9yLCBhdHRyaWJ1dGlvbiwgYXV0aG9yaXR5LCBodW1hbiBkZWNpc2lvbnMgfFxufCBgYWNtcC1pbnRlZ3JpdHktY29udHJhY3Rg
IHwgQ29udHJhY3QgaWRlbnRpdHksIHByb2ZpbGUgaWRlbnRpdHksIGRldGFjaGVkIGFuZCBjb21wb25lbnQgaW50ZWdyaXR5IGJp
bmRpbmdzIHxcbnwgYGFjbXAtY2l0YXRpb24tcmVmZXJlbmNlYCB8IENpdGF0aW9ucywgc2VsZWN0b3JzLCByZXNvbHV0aW9uIHJl
c3VsdHMsIHJlc29sdmVyIGhpbnRzIHxcbnwgYGFjbXAtbGlmZWN5Y2xlLWxpbmVhZ2VgIHwgTGlmZWN5Y2xlIGV2ZW50cywgaGlz
dG9yaWNhbCByZWxhdGlvbnNoaXBzLCBlZGdlIHJlZ2lzdHJ5IHxcbnwgYGFjbXAtcHJvdmVuYW5jZWAgfCBPcGVyYXRpb24gZXZl
bnRzLCBpbnB1dHMvb3V0cHV0cywgb3V0Y29tZXMsIG9yZGVyaW5nIHxcbnwgYGFjbXAtZGlzY2xvc3VyZWAgfCBVbmNlcnRhaW50
eSwgY29uZmxpY3QsIG9taXNzaW9uLCByZWRhY3Rpb24sIGxpbWl0YXRpb24gfFxufCBgc291cmNlLWFydGlmYWN0YCB8IEluZ2Vz
dGlvbi1vd25lZCBTb3VyY2UgQXJ0aWZhY3QgcGF5bG9hZCB8XG58IGBrbm93bGVkZ2UtY2FuZGlkYXRlYCB8IEV4dHJhY3Rpb24t
b3duZWQgS25vd2xlZGdlIENhbmRpZGF0ZSBwYXlsb2FkIHxcbnwgYHZlcmlmaWNhdGlvbi1yZWNvcmRgIHwgVmVyaWZpY2F0aW9u
LW93bmVkIGNhc2UsIGV2YWx1YXRpb25zLCBkZWNpc2lvbnMsIGVsaWdpYmlsaXR5IHxcbnwgYGtub3dsZWRnZS1vYmplY3RgIHwg
S25vd2xlZGdlLW93bmVkIGdvdmVybmVkIHVuaXQgYW5kIHZlcnNpb24gYmVoYXZpb3IgfFxufCBgcmVmZXJlbmNlLXJlY29yZGAg
fCBSZWZlcmVuY2Utb3duZWQgcmVzb2x1dGlvbiBhbmQgZWRnZSBwYXlsb2FkIHxcbnwgYGNvbnN1bWVyLXBhY2thZ2VgIHwgUGFj
a2FnaW5nLW93bmVkIG1hbmlmZXN0IGFuZCBoYW5kb2ZmIGV2aWRlbmNlIHxcbnwgYHdvcmtmbG93LWV4ZWN1dGlvbi1yZWNvcmRg
IHwgQXV0b21hdGlvbi1vd25lZCBpbnZvY2F0aW9uLCBnYXRlcywgYXR0ZW1wdHMsIHJldHJpZXMgfFxufCBgYWNtcC12YWxpZGF0
aW9uLXJlcG9ydGAgfCBEaWFnbm9zdGljcyBhbmQgY29uZm9ybWFuY2UgZXZpZGVuY2UgYXMgYW4gb3duZWQgc3VwcG9ydGluZyBz
dHJ1Y3R1cmUgfFxuXG5UaGUgY2F0YWxvZyBNVVNUIGJpbmQgZXZlcnkgY2Fub25pY2FsIHNjaGVtYSBJRCBhbmQgZXhhY3QgdmVy
c2lvbiB0byBpbnRlZ3JpdHktdmVyaWZpZWQgY29udGVudC4gTG9jYXRpb24gY2hhbmdlcyBNVVNUIE5PVCBjaGFuZ2Ugc2NoZW1h
IGlkZW50aXR5LiBDYXRhbG9nIHRydXN0IHBvbGljeSBhbmQgZGlzdHJpYnV0aW9uIGFyZSBsYXRlciBzZWN1cml0eSBhbmQgb3Bl
cmF0aW9uYWwgZGVjaXNpb25zLlxuXG4jIyAxOS4gVmFsaWRhdGlvbiBhbmQgY29uZm9ybWFuY2UgZXZpZGVuY2VcblxuIyMjIDE5
LjEgVmFsaWRhdGlvbiBsYXllcnNcblxuVmFsaWRhdGlvbiByZXBvcnRzIHRoZXNlIGxheWVycyBpbmRlcGVuZGVudGx5OlxuXG4x
LiBgcmVwcmVzZW50YXRpb25faW50ZWdyaXR5YDtcbjIuIGBzdHJ1Y3R1cmFsX3NjaGVtYWA7XG4zLiBgcHJvZmlsZV9leHRlbnNp
b25gO1xuNC4gYG9iamVjdF9zZW1hbnRpY3NgO1xuNS4gYHJlZmVyZW50aWFsX2xpbmVhZ2VgO1xuNi4gYHN1YnN5c3RlbV9jb25z
dHJhaW50c2AuXG5cbkVhY2ggbGF5ZXIgcmVzdWx0IGlzIG9uZSBvZiBgcGFzc2VkYCwgYGZhaWxlZGAsIGBpbmRldGVybWluYXRl
YCwgYHVuc3VwcG9ydGVkYCwgb3IgYG5vdF9ldmFsdWF0ZWRgLlxuXG4jIyMgMTkuMiBEaWFnbm9zdGljc1xuXG5FdmVyeSBkaWFn
bm9zdGljIE1VU1QgaW5jbHVkZTpcblxuLSBzdGFibGUgZGlhZ25vc3RpYyBjb2RlO1xuLSBzZXZlcml0eTtcbi0gdmFsaWRhdGlv
biBsYXllcjtcbi0gZXhhY3QgaW5zdGFuY2UgcGF0aDtcbi0gZ292ZXJuaW5nIHNjaGVtYSBvciBydWxlIGlkZW50aXR5IGFuZCB2
ZXJzaW9uO1xuLSBhZmZlY3RlZCBgbG9naWNhbF9pZGAgYW5kIGB2ZXJzaW9uX2lkYCB3aGVuIHJlc29sdmFibGU7XG4tIGh1bWFu
LXJlYWRhYmxlIGV4cGxhbmF0aW9uO1xuLSBzdXBwb3J0aW5nIGV2aWRlbmNlIGFuZCByZWxhdGVkIGRpYWdub3N0aWNzIHdoZW4g
YXBwbGljYWJsZS5cblxuV2FybmluZ3MgTVVTVCBOT1Qgc2F0aXNmeSBmYWlsZWQgcmVxdWlyZW1lbnRzIG9yIGNvbmNlYWwgdW5l
dmFsdWF0ZWQgdmFsaWRhdGlvbi5cblxuIyMjIDE5LjMgQ29uZm9ybWFuY2UgZXZpZGVuY2VcblxuQSB2YWxpZGF0aW9uIHJlcG9y
dCBNVVNUIGlkZW50aWZ5IHZhbGlkYXRvciBhbmQgdmVyc2lvbiwgcnVsZXNldCB2ZXJzaW9ucywgc2NoZW1hcyBhbmQgcHJvZmls
ZXMgdXNlZCwgaW5wdXQgaW50ZWdyaXR5IGJpbmRpbmcsIHZhbGlkYXRpb24gdGltZSwgbGF5ZXJzIHBlcmZvcm1lZCwgY29tcGxl
dGUgcmVzdWx0cywgYW5kIGV2ZXJ5IGxheWVyIG9yIGRlcGVuZGVuY3kgbm90IGV2YWx1YXRlZC5cblxuQW4gb3ZlcmFsbCByZXN1
bHQgTVVTVCBOT1QgYmUgYHBhc3NlZGAgaWYgYW55IHJlcXVpcmVkIGxheWVyIGZhaWxlZCwgaXMgdW5zdXBwb3J0ZWQsIG9yIHdh
cyBub3QgZXZhbHVhdGVkLiBgaW5kZXRlcm1pbmF0ZWAgTVVTVCByZW1haW4gZGlzdGluY3QgZnJvbSBzdWNjZXNzIGFuZCBmYWls
dXJlLlxuXG4jIyAyMC4gQ29uZm9ybWFuY2UgZml4dHVyZSBwbGFuXG5cbkxhdGVyIG1hY2hpbmUtc2NoZW1hIHdvcmsgTVVTVCBp
bmNsdWRlOlxuXG4tIHBvc2l0aXZlIGFuZCBuZWdhdGl2ZSBmaXh0dXJlcyBmb3IgZXZlcnkgY2Fub25pY2FsIGtpbmQgYW5kIHNo
YXJlZCBwcmltaXRpdmU7XG4tIHJlamVjdGlvbiBvZiBwbGFpbiBgbnVsbGAgd2hlcmUgc3RydWN0dXJlZCBhYnNlbmNlIGlzIHJl
cXVpcmVkO1xuLSBleHBsaWNpdCB1bmF2YWlsYWJsZSwgdW5rbm93biwgaW5hcHBsaWNhYmxlLCBhbmQgcmVkYWN0ZWQgY2FzZXM7
XG4tIFVVSUR2NyBsZXhpY2FsLCB1bmlxdWVuZXNzLCByZXVzZSwgZXh0ZXJuYWwtbWFwcGluZywgYW5kIGNvbGxpc2lvbi1xdWFy
YW50aW5lIGNhc2VzO1xuLSBleGFjdC12ZXJzaW9uIGNpdGF0aW9uIGFuZCBzZWxlY3Rvci1yZXNvbHV0aW9uIGNhc2VzO1xuLSBp
bnRlZ3JpdHkgbWlzbWF0Y2ggYW5kIHJlc29sdmVyLWZhaWx1cmUgY2FzZXMgd2l0aG91dCBmYWxsYmFjaztcbi0gcHJvdmVuYW5j
ZSBjYXNlcyB3aXRoIGNvbXBsZXRlLCBwYXJ0aWFsLCBmYWlsZWQsIGFuZCB1bmtub3duIG91dGNvbWVzO1xuLSBjb3JyZWN0aW9u
LCByZXBsYWNlbWVudCwgcmVqZWN0aW9uLCBleGNsdXNpb24sIHJlcHJvY2Vzc2luZywgc3VwZXJzZXNzaW9uLCByZWNvbmNpbGlh
dGlvbiwgZGVsZXRpb24sIGFuZCByZWRhY3Rpb24gaGlzdG9yeSBjYXNlcztcbi0gY29uY3VycmVudC1zdWNjZXNzb3IgYW5kIHJl
YnVpbGRhYmxlLWN1cnJlbnQtc3RhdGUgY2FzZXM7XG4tIGh1bWFuLWF1dGhvcml0eSBjYXNlcyBwcm92aW5nIGF1dG9tYXRpb24g
Y2Fubm90IHNhdGlzZnkgYSBodW1hbiBnYXRlO1xuLSBWZXJpZmljYXRpb24gY2FzZXMgd2l0aCBtdWx0aXBsZSBjYW5kaWRhdGVz
IGFuZCBzZXBhcmF0ZSBvdXRjb21lcztcbi0gS25vd2xlZGdlIE9iamVjdCBjcmVhdGUsIHVwZGF0ZSwgbmV3LWxvZ2ljYWwtaWRl
bnRpdHksIGFuZCBjb25mbGljdC1wcmVzZXJ2YXRpb24gY2FzZXM7XG4tIGV4dGVuc2lvbiByb3VuZC10cmlwIGFuZCB1bnN1cHBv
cnRlZC1yZXF1aXJlZC1wcm9maWxlIGNhc2VzO1xuLSBtaWdyYXRpb24gcHJlc2VydmF0aW9uIGFuZCBxdWFyYW50aW5lIGNhc2Vz
O1xuLSBDb25zdW1lciBQYWNrYWdlIHNlbGVjdGlvbiwgZW1iZWRkaW5nLCByZWZlcmVuY2UsIHVucmVzb2x2ZWQtdGFyZ2V0LCBk
aXNjbG9zdXJlLCBhbmQgaGFuZG9mZiBjYXNlcztcbi0gV29ya2Zsb3cgcmV0cnksIGR1cGxpY2F0ZSwgaW5kZXRlcm1pbmF0ZSwg
cGFydGlhbCwgYW5kIGNvbXBlbnNhdGlvbiBjYXNlcztcbi0gc3RydWN0dXJhbC12ZXJzdXMtc2VtYW50aWMtdmVyc3VzLXJlZmVy
ZW50aWFsIGZhaWx1cmUgZGlzdGluY3Rpb25zO1xuLSBVVEYtOCwgbm8tQk9NLCBmaW5hbC1uZXdsaW5lIHBvbGljeSBmb3IgcmVw
b3NpdG9yeSBhcnRpZmFjdHMsIGxpbmssIGNhdGFsb2csIGdlbmVyYXRvci1tYW5pZmVzdCwgYW5kIGlkZW1wb3RlbmNlIGNoZWNr
cy5cblxuIyMgMjEuIFJBRy1yZWFkaW5lc3MgYm91bmRhcnlcblxuVGhpcyBzaGFyZWQgY29udHJhY3QgbWFrZXMgbGF0ZXIgUkFH
LXJlYWR5IHBhY2thZ2luZyBwb3NzaWJsZSB3aXRob3V0IG1ha2luZyBSQUcgQUNNUCdzIHVuaXZlcnNhbCBzdG9yYWdlIG1vZGVs
LlxuXG5JdCBwcm92aWRlcyBzdGFibGUgcmVjb3JkIGtpbmRzLCBwb3J0YWJsZSBsb2dpY2FsIGFuZCBleGFjdC12ZXJzaW9uIElE
cywgc291cmNlLXJlZ2lvbiBjaXRhdGlvbnMsIHByb3ZlbmFuY2UsIHNjb3BlZCBWZXJpZmljYXRpb24gb3V0Y29tZXMsIGltbXV0
YWJsZSBLbm93bGVkZ2UgT2JqZWN0cywgc3RydWN0dXJlZCBjb25mbGljdCBhbmQgbGltaXRhdGlvbnMsIHR5cGVkIGxpbmVhZ2Us
IGxheWVyZWQgdmFsaWRhdGlvbiwgYW5kIHJlcHJvZHVjaWJsZSBDb25zdW1lciBQYWNrYWdlIG1hbmlmZXN0cy5cblxuQSBsYXRl
ciBSQUcgQ29uc3VtZXIgUGFja2FnZSBwcm9maWxlIG1heSBkZWZpbmUgY2h1bmtpbmcsIGVtYmVkZGluZ3MsIHJldHJpZXZhbCBt
ZXRhZGF0YSwgY29uc3VtZXIgbGltaXRzLCBpbmRleCBkZWxldGlvbiBiZWhhdmlvciwgYW5kIG1hdGVyaWFsaXphdGlvbiBydWxl
cy4gTm9uZSBhcmUgZGVmaW5lZCBvciBhcHByb3ZlZCBoZXJlLiBNaWdyYXRpb24gYW5kIFJBRyBwYWNrYWdlcyByZW1haW4gaW5k
ZXBlbmRlbnRseSByZXF1ZXN0ZWQgYW5kIGFyZSBub3QgcmVxdWlyZWQgYXMgYSBwYWlyLlxuXG4jIyAyMi4gRXhwbGljaXQgbm9u
LWNsYWltcyBhbmQgZXhjbHVzaW9uc1xuXG5UaGlzIHNwZWNpZmljYXRpb24gZG9lcyBub3Q6XG5cbi0gZXN0YWJsaXNoIHRydXRo
LCBwZXJmZWN0IHByb3ZlbmFuY2UsIGNvbXBsZXRlbmVzcywgaHVtYW4gYXBwcm92YWwsIG9yZ2FuaXphdGlvbmFsIHJlbGlhbmNl
LCBvciBkb3duc3RyZWFtIGFjY2VwdGFuY2U7XG4tIGNyZWF0ZSBzb3VyY2UgYXV0aG9yaXphdGlvbiwgcmV0ZW50aW9uIGF1dGhv
cml0eSwgZGVsZXRpb24gYXV0aG9yaXR5LCBvciByZWNlaXZlciBnb3Zlcm5hbmNlO1xuLSBtYWtlIFRlY2huaWNhbCBhY2Nlc3Mg
ZXZpZGVuY2Ugb2YgYXV0aG9yaXR5O1xuLSBjcmVhdGUgYSBwZXJzaXN0ZW50IFZlcmlmaWVkIEtub3dsZWRnZSBvYmplY3Q7XG4t
IG1ha2UgUmVmZXJlbmNlIGF1dGhvcml0YXRpdmUgZm9yIG9yaWdpbmF0aW5nIHByb3ZlbmFuY2U7XG4tIG1ha2UgQXV0b21hdGlv
biBhdXRob3JpdGF0aXZlIGZvciBzdWJzeXN0ZW0gbWVhbmluZywgZWxpZ2liaWxpdHksIHBhY2thZ2Ugc2VsZWN0aW9uLCBvciBo
dW1hbiBkZWNpc2lvbnM7XG4tIGRlZmluZSBwcm92aWRlciBhZGFwdGVycywgbmFtZWQgaW50ZWdyYXRpb25zLCBzdG9yYWdlLCBk
YXRhYmFzZXMsIEFQSXMsIHRyYW5zYWN0aW9ucywgZGVwbG95bWVudCwgcGVyZm9ybWFuY2UsIG9yIHJ1bnRpbWUgaW1wbGVtZW50
YXRpb247XG4tIGRlZmluZSBhIFJBRyBwcm9maWxlLCBlbWJlZGRpbmcgbW9kZWwsIHZlY3RvciBkYXRhYmFzZSwgY2h1bmtpbmcg
c3RyYXRlZ3ksIG9yIHJldHJpZXZhbCBwb2xpY3k7XG4tIGRlZmluZSBhbiBBQ01QL0tHSSBpZGVudGl0eSBtYXBwaW5nLCBjb21w
YXRpYmlsaXR5IGNvbnRyYWN0LCBhY2tub3dsZWRnbWVudCBydWxlLCBvciBsaWZlY3ljbGUgcHJvcGFnYXRpb247XG4tIHBvcHVs
YXRlIGBkb2NzL3NjaGVtYXMvYCwgaW50ZWdyYXRlIGEgZ2VuZXJhdG9yLCBtb2RpZnkgQUNNUCwgbWVyZ2UgYSBicmFuY2gsIG9y
IGFwcHJvdmUgbWFjaGluZSBzY2hlbWFzLlxuXG4jIyAyMy4gRDAxLUQxOCB0cmFjZWFiaWxpdHlcblxufCBBcHByb3ZlZCBkZWNp
c2lvbiB8IEltcGxlbWVudGVkIGluIHRoaXMgZHJhZnQgfFxufCAtLS0gfCAtLS0gfFxufCBEMDEg4oCUIG9iamVjdCByZWdpc3Ry
eSB8IFNlY3Rpb25zIDMsIDUsIGFuZCAxNSB8XG58IEQwMiDigJQgZW52ZWxvcGUgYW5kIHByZXNlbmNlIHwgU2VjdGlvbnMgNCwg
NiwgYW5kIDcgfFxufCBEMDMg4oCUIGlkZW50aXR5IGFuZCB1bmlxdWVuZXNzIHwgU2VjdGlvbnMgNiBhbmQgOCB8XG58IEQwNCDi
gJQgY2l0YXRpb25zIGFuZCByZXNvbHV0aW9uIHwgU2VjdGlvbnMgMTAgYW5kIDExIHxcbnwgRDA1IOKAlCB0aW1lLCBhY3Rvciwg
YXV0aG9yaXR5LCBkZWNpc2lvbnMgfCBTZWN0aW9uIDkgfFxufCBEMDYg4oCUIGxpZmVjeWNsZSBldmVudHMgfCBTZWN0aW9uIDEy
LjEgfFxufCBEMDcg4oCUIGhpc3RvcmljYWwgcmVsYXRpb25zaGlwcyB8IFNlY3Rpb25zIDEyLjEgYW5kIDEyLjIgfFxufCBEMDgg
4oCUIHByb3ZlbmFuY2UgZXZlbnRzIHwgU2VjdGlvbiAxMyB8XG58IEQwOSDigJQgZWRnZSByZWdpc3RyeSB8IFNlY3Rpb25zIDEx
LCAxMi4yLCBhbmQgMTUuNSB8XG58IEQxMCDigJQgVmVyaWZpY2F0aW9uIGNhc2VzIGFuZCBlbGlnaWJpbGl0eSB8IFNlY3Rpb25z
IDkuNCBhbmQgMTUuMyB8XG58IEQxMSDigJQgZGlzY2xvc3VyZXMgYW5kIHByb2plY3Rpb24gfCBTZWN0aW9ucyA3IGFuZCAxNCB8
XG58IEQxMiDigJQgS25vd2xlZGdlIE9iamVjdCBpZGVudGl0eSBhbmQgdXBkYXRlcyB8IFNlY3Rpb24gMTUuNCB8XG58IEQxMyDi
gJQgc2VyaWFsaXphdGlvbiwgc2NoZW1hIGlkZW50aXR5LCBpbnRlZ3JpdHkgfCBTZWN0aW9ucyA0IGFuZCAxMCB8XG58IEQxNCDi
gJQgY29tcGF0aWJpbGl0eSBhbmQgZXh0ZW5zaW9ucyB8IFNlY3Rpb24gMTcgfFxufCBEMTUg4oCUIHZhbGlkYXRpb24gYW5kIGNv
bmZvcm1hbmNlIHwgU2VjdGlvbnMgMTkgYW5kIDIwIHxcbnwgRDE2IOKAlCBDb25zdW1lciBQYWNrYWdlIG1hbmlmZXN0cyB8IFNl
Y3Rpb24gMTUuNyB8XG58IEQxNyDigJQgcmV0ZW50aW9uIGFuZCBkZWxldGlvbiBldmlkZW5jZSB8IFNlY3Rpb24gMTYgfFxufCBE
MTgg4oCUIHdvcmtmbG93cywgZ2F0ZXMsIHJldHJpZXMsIGlkZW1wb3RlbmN5IHwgU2VjdGlvbiAxNS42IHxcblxuIyMgMjQuIFJl
dmlldyBmaW5kaW5ncyBhbmQgcHJvcG9zZWQgaW50ZXJwcmV0YXRpb25zXG5cblRoZSBmb2xsb3dpbmcgaXRlbXMgYXJlIG1hZGUg
ZXhwbGljaXQgZm9yIG93bmVyIHJldmlldyBiZWNhdXNlIHRoZXkgY29udmVydCBhcHByb3ZlZCBzZW1hbnRpY3MgaW50byBjb25j
cmV0ZSBwcm9zZSB2b2NhYnVsYXJ5OlxuXG4xLiBUaGUgc2V2ZW4gcHJvcG9zZWQgYG9iamVjdF9raW5kYCB0b2tlbnMgYW5kIGFs
bCBmaWVsZC90b2tlbiBzcGVsbGluZ3MgaW4gdGhpcyBkb2N1bWVudCBiZWNvbWUgY2Fub25pY2FsIG9ubHkgaWYgdGhpcyBwcm9z
ZSBzcGVjaWZpY2F0aW9uIGlzIGFwcHJvdmVkLlxuMi4gU3VwcG9ydGluZy1zdHJ1Y3R1cmUgSURzIHVzZSB0aGUgVVVJRHY3IGxl
eGljYWwgZm9ybSBhbmQgY2Fubm90IGNvbGxpZGUgd2l0aCBleGlzdGluZyBBQ01QIElEcywgYnV0IGRvIG5vdCBjcmVhdGUgYWRk
aXRpb25hbCBjYW5vbmljYWwga2luZHMuXG4zLiBFeGFjdC1mdWxsLXJlY29yZCBieXRlIGRpZ2VzdHMgdXNlIGEgZGV0YWNoZWQg
aW50ZWdyaXR5IGJpbmRpbmcgdG8gYXZvaWQgYW4gaW1wb3NzaWJsZSBzZWxmLXJlZmVyZW50aWFsIGhhc2guIEluLXJlY29yZCBk
aWdlc3RzIG11c3QgZGVjbGFyZSBuYXJyb3dlciBjb3ZlcmFnZS5cbjQuIFNlbGVjdG9yIGNvb3JkaW5hdGVzIHVzZSBleGNsdXNp
dmUgZW5kcyBieSBkZWZhdWx0OyBgYnl0ZV9yYW5nZWAgdXNlcyBhIHplcm8tYmFzZWQgc3RhcnQgcGx1cyBsZW5ndGg7IEpTT04g
c3RydWN0dXJlZCBwYXRocyB1c2UgSlNPTiBQb2ludGVyLlxuNS4gVGhlIHNoYXJlZCBlZGdlIHRhYmxlIGZpeGVzIG1lYW5pbmdz
IGFuZCBkaXJlY3Rpb25zLCB3aGlsZSBmaW5hbCBzb3VyY2UvdGFyZ2V0IGtpbmQgY29uc3RyYWludHMsIGNhcmRpbmFsaXR5LCBj
eWNsZSBydWxlcywgYW5kIGludmVyc2VzIHJlbWFpbiBpbiB0aGUgc2VwYXJhdGVseSByZXZpZXdlZCBSZWZlcmVuY2UgY29udHJh
Y3QuXG42LiBUaGlzIHNwZWNpZmljYXRpb24gZGVmaW5lcyBzaGFyZWQgcGF5bG9hZCBvYmxpZ2F0aW9ucyBidXQgZG9lcyBub3Qg
ZmluYWxpemUgc3Vic3lzdGVtIGZpZWxkIHNldHMsIHN0YXR1cyB2b2NhYnVsYXJpZXMsIHRyYW5zaXRpb25zLCBvciBwcm9jZXNz
aW5nIHJ1bGVzLlxuXG5ObyBvdGhlciBleGNlcHRpb24gdG8gRDAxLUQxOCBpcyBwcm9wb3NlZC5cblxuIyMgMjUuIEFwcHJvdmFs
IGFuZCBuZXh0IGdhdGVcblxuT3duZXIgYXBwcm92YWwgb2YgdGhpcyBleGFjdCBkcmFmdCB3b3VsZCBhcHByb3ZlIHRoZSBzaGFy
ZWQgcHJvc2Ugc2VtYW50aWMgY29udHJhY3QgYW5kIGl0cyBwcm9wb3NlZCBpbnRlcnByZXRhdGlvbnMuIEl0IHdvdWxkIGF1dGhv
cml6ZSBhIGxhdGVyIGdvdmVybmVkIEFDTVAgaW50ZWdyYXRpb24gcHJvcG9zYWwgYW5kIGRlcGVuZGVuY3ktb3JkZXJlZCBzdWJz
eXN0ZW0gY29udHJhY3Qgd29yay5cblxuQXBwcm92YWwgd291bGQgc3RpbGwgbm90IGF1dGhvcml6ZTpcblxuLSBkaXJlY3QgbW9k
aWZpY2F0aW9uIG9mIEFDTVAgaW4gdGhlIHNhbWUgYXBwcm92YWwgYWN0aW9uO1xuLSBtYWNoaW5lLXNjaGVtYSBjcmVhdGlvbiBv
ciBwb3B1bGF0aW9uIG9mIGBkb2NzL3NjaGVtYXMvYDtcbi0gcnVudGltZSBpbXBsZW1lbnRhdGlvbjtcbi0gYSBSQUcgQ29uc3Vt
ZXIgUGFja2FnZSBwcm9maWxlO1xuLSBtb2RpZmljYXRpb24gb2YgR0FDUCBgbWFpbmA7XG4tIGFueSBicmFuY2ggbWVyZ2UuXG5c
bkFueSBhbWVuZG1lbnQgbXVzdCBpZGVudGlmeSB0aGUgYWZmZWN0ZWQgc2VjdGlvbi4gVW5jaGFuZ2VkIHNlY3Rpb25zIG1heSBy
ZW1haW4gYXBwcm92ZWQgd2l0aG91dCByZW9wZW5pbmcgRDAxLUQxOC5cbiIsImRvY3MvYXJjaGl0ZWN0dXJlL2RlY2lzaW9ucy9B
RFItMDAwOS1zaGFyZWQtZGF0YS1zY2hlbWEtYmFzZWxpbmUubWQiOiIjIEFEUi0wMDA5OiBTaGFyZWQgRGF0YSBTY2hlbWEgQmFz
ZWxpbmVcblxuLSBTdGF0dXM6IEFjY2VwdGVkIHJlcG9zaXRvcnkgYWRvcHRpb247IHVuZGVybHlpbmcgcHJvc2UgYXBwcm92ZWQg
Ynkgb3duZXIgb24gMjAyNi0wOC0xMC5cbi0gRGF0ZTogMjAyNi0xMi0wOVxuXG4jIyBDb250ZXh0IGFuZCBkZWNpc2lvblxuXG5B
ZG9wdCB0aGUgZXhhY3QgYXBwcm92ZWQgc2hhcmVkIERhdGEgU2NoZW1hIFNwZWNpZmljYXRpb24gYXQgW2RhdGFfc2NoZW1hLm1k
XSguLi8uLi9zcGVjaWZpY2F0aW9ucy9kYXRhX3NjaGVtYS5tZCkuIEl0cyBvcmlnaW5hbCBkcmFmdCBoZWFkaW5nIGFuZCBkb2N1
bWVudC1jb250cm9sIHRleHQgYXJlIHByZXNlcnZlZCBhcyBoaXN0b3JpY2FsIGJ5dGVzLCBub3QgYSBzdGF0ZW1lbnQgdGhhdCB0
aGUgb3duZXIncyBzdWJzdGFudGl2ZSBhcHByb3ZhbCBpcyBhYnNlbnQuIFRoZSBzZXBhcmF0ZSBhcHByb3ZhbCByZWNvcmQgaW5j
bHVkZXMgdGhlIHNpeCBpbnRlcnByZXRhdGlvbnMgaW4gc2VjdGlvbiAyNC5cblxuVGhlIGFwcHJvdmVkIHNvdXJjZSBpcyBHQUNQ
IGNvbW1pdCBlY2Q3OTlkOTdkYTgwODE0ZmU4ZDk0MGViZjU5Mjc3YzM3MDIxOWViLCBibG9iIDdiYWZiYTA4N2RjODkwYTI2NGIz
YzE4YmVkMDFjZmUwMDhjZjNjOTcsIHJlY29yZGVkIFNIQS0yNTYgM2E0MGQyY2IzMDU3OTQzYTVmM2IzNzE1NGE0OTRjNDhiN2Mz
ODVhYmU1NWZiMjY5NWM1ODQ0MGMxN2ZjMTI3OS4gRDAx4oCTRDE4IGFuZCB0aGVpciBhcHByb3ZhbCBhcmUgcHJlc2VydmVkIGlu
IFtoaXN0b3JpY2FsIGV2aWRlbmNlXSguLi8uLi9oaXN0b3J5L1JFQURNRS5tZCkuXG5cbiMjIENvbnNlcXVlbmNlcyBhbmQgZ2F0
ZXNcblxuVGhlIHNoYXJlZCBwcm9zZSBjb250cmFjdCBkZWZpbmVzIGNhbm9uaWNhbCBzZXJpYWxpemVkIHZvY2FidWxhcnkgYW5k
IG9ibGlnYXRpb25zLCBub3QgZXhlY3V0YWJsZSBKU09OIFNjaGVtYXMgb3IgYSBydW50aW1lLiBBRFItMDAwNyByZW1haW5zIGlu
IGZvcmNlLiBTdWJzeXN0ZW0gY29udHJhY3RzLCBtYWNoaW5lIHNjaGVtYXMsIGNvbmZvcm1hbmNlIGZpeHR1cmVzIGFuZCBpbXBs
ZW1lbnRhdGlvbiByZXF1aXJlIHRoZWlyIGFwcGxpY2FibGUgYXBwcm92YWxzLiBQeXRob24gd2l0aCB1diBhbmQgYSBwaW5uZWQg
RHJhZnQgMjAyMC0xMiB2YWxpZGF0b3IsIGFuZCBhbiBvZmZsaW5lIHRhZyBVUkkgbmFtZXNwYWNlLCB3ZXJlIHNlbGVjdGVkIGZv
ciBmdXR1cmUgaW1wbGVtZW50YXRpb247IG5vIGltcGxlbWVudGF0aW9uIGlzIGF1dGhvcml6ZWQgYnkgdGhpcyBhZG9wdGlvbi4g
UmVhbCBwaWxvdCBzY29wZSBhbmQgcHJpdmF0ZSByZXRlbnRpb24gcmVtYWluIHVucmVzb2x2ZWQuIEFDTVDigJNLR0kgaW5kZXBl
bmRlbmNlIHJlbWFpbnMgdW5jaGFuZ2VkLlxuXG5SZXBvc2l0b3J5IGFkb3B0aW9uIGZvbGxvd3MgdGhlIG93bmVyJ3MgRGVjZW1i
ZXIgMjAyNiByZWNvdmVyeSBhbmQgaW50ZWdyYXRpb24gZGlyZWN0aW9uIGFuZCByZXBvcnRlZCBzdWNjZXNzZnVsIGdlbmVyYXRv
ciBhbmQgZXhhY3QtYnl0ZSB2YWxpZGF0aW9uLiBTZWUgLi4vLi4vaGlzdG9yeS9BQ01QX1JlY292ZXJ5X0ludGVncmF0aW9uX1Jl
dmlld18yMDI2LTEyLTA5Lm1kLlxuIiwiZG9jcy9SRUFETUUubWQiOiIjIEFDTVAgRG9jdW1lbnRhdGlvblxuXG5UaGlzIGluZGV4
IGlzIGdlbmVyYXRlZCBieSBgc2NyaXB0cy9ib290c3RyYXBfYWNtcF9kb2NzLnB5YCBmcm9tIHRoZSBjb21wbGV0ZVxuYXV0aG9y
aXRhdGl2ZSBkb2N1bWVudGF0aW9uIG1hbmlmZXN0LiBUaGUgZ2VuZXJhdG9yIG93bnMgb25seSB0aGUgcGF0aHMgc2hvd25cbmJ5
IGBweXRob24zIHNjcmlwdHMvYm9vdHN0cmFwX2FjbXBfZG9jcy5weSAtLWxpc3RgLlxuXG4jIyBBcmNoaXRlY3R1cmVcblxuLSBb
U3lzdGVtIEFyY2hpdGVjdHVyZV0oYXJjaGl0ZWN0dXJlL0FDTVBfU3lzdGVtX0FyY2hpdGVjdHVyZS5tZClcbi0gW1RlY2huaWNh
bCBBcmNoaXRlY3R1cmVdKGFyY2hpdGVjdHVyZS9BQ01QX1RlY2huaWNhbF9BcmNoaXRlY3R1cmUubWQpXG5cbiMjIEFyY2hpdGVj
dHVyZSBEZWNpc2lvbnNcblxuQUNNUCBhbmQgS0dJIGFyZSBzZXBhcmF0ZSwgaW5kZXBlbmRlbnRseSB1c2FibGUgc3lzdGVtcy4g
QUNNUCBvd25zIG1pZ3JhdGlvblxuYW5kIGNvbnN1bWVyIGhhbmRvZmY7IEtHSSBvd25zIGdvdmVybmFuY2Ugb2YgcmVwcmVzZW50
YXRpb25zIGl0IGFjY2VwdHMuIEFcbmZ1dHVyZSBpbnRlZ3JhdGlvbiBpcyBvcHRpb25hbCBhbmQgcmVxdWlyZXMgYSBzZXBhcmF0
ZSBhcHByb3ZlZCBjb250cmFjdC5cblxuLSBbQURSLTAwMDE6IERvY3VtZW50YXRpb24tRmlyc3QgTW9kdWxhciBSZXBvc2l0b3J5
IFN0cnVjdHVyZV0oYXJjaGl0ZWN0dXJlL2RlY2lzaW9ucy9BRFItMDAwMS1yZXBvc2l0b3J5LXN0cnVjdHVyZS5tZClcbi0gW0FE
Ui0wMDAyOiBTb3VyY2UgUHJlc2VydmF0aW9uIGFuZCBMaW5lYWdlXShhcmNoaXRlY3R1cmUvZGVjaXNpb25zL0FEUi0wMDAyLXNv
dXJjZS1wcmVzZXJ2YXRpb24tYW5kLWxpbmVhZ2UubWQpXG4tIFtBRFItMDAwMzogU3lzdGVtIERvbWFpbnMgYW5kIFJ1bnRpbWUg
Qm91bmRhcmllc10oYXJjaGl0ZWN0dXJlL2RlY2lzaW9ucy9BRFItMDAwMy1zeXN0ZW0tZG9tYWlucy1hbmQtcnVudGltZS1ib3Vu
ZGFyaWVzLm1kKVxuLSBbQURSLTAwMDQ6IFZlcmlmaWNhdGlvbiBhbmQgS25vd2xlZGdlIFNlbWFudGljc10oYXJjaGl0ZWN0dXJl
L2RlY2lzaW9ucy9BRFItMDAwNC12ZXJpZmljYXRpb24tYW5kLWtub3dsZWRnZS1zZW1hbnRpY3MubWQpXG4tIFtBRFItMDAwNTog
Q29uc3VtZXIgUGFja2FnZSBTZW1hbnRpY3NdKGFyY2hpdGVjdHVyZS9kZWNpc2lvbnMvQURSLTAwMDUtY29uc3VtZXItcGFja2Fn
ZS1zZW1hbnRpY3MubWQpXG4tIFtBRFItMDAwNjogU291cmNlIGFuZCBJbnRlZ3JhdGlvbiBJbmRlcGVuZGVuY2VdKGFyY2hpdGVj
dHVyZS9kZWNpc2lvbnMvQURSLTAwMDYtc291cmNlLWFuZC1pbnRlZ3JhdGlvbi1pbmRlcGVuZGVuY2UubWQpXG4tIFtBRFItMDAw
NzogU2NoZW1hIFJlYWRpbmVzcyBHYXRlXShhcmNoaXRlY3R1cmUvZGVjaXNpb25zL0FEUi0wMDA3LXNjaGVtYS1yZWFkaW5lc3Mt
Z2F0ZS5tZClcbi0gW0FEUi0wMDA4OiBBQ01Q4oCTS0dJIFJlc3BvbnNpYmlsaXR5IEJvdW5kYXJ5XShhcmNoaXRlY3R1cmUvZGVj
aXNpb25zL0FEUi0wMDA4LWFjbXAta2dpLXJlc3BvbnNpYmlsaXR5LWJvdW5kYXJ5Lm1kKVxuXG4jIyBTcGVjaWZpY2F0aW9uc1xu
XG4tIFtQcm90b2NvbF0oc3BlY2lmaWNhdGlvbnMvMDFfcHJvdG9jb2wubWQpXG4tIFtJbmdlc3Rpb25dKHNwZWNpZmljYXRpb25z
LzAyX2luZ2VzdGlvbi5tZClcbi0gW0V4dHJhY3Rpb25dKHNwZWNpZmljYXRpb25zLzAzX2V4dHJhY3Rpb24ubWQpXG4tIFtWZXJp
ZmljYXRpb25dKHNwZWNpZmljYXRpb25zLzA0X3ZlcmlmaWNhdGlvbi5tZClcbi0gW0tub3dsZWRnZSBNb2RlbF0oc3BlY2lmaWNh
dGlvbnMvMDVfa25vd2xlZGdlX21vZGVsLm1kKVxuLSBbQXV0b21hdGlvbl0oc3BlY2lmaWNhdGlvbnMvMDZfYXV0b21hdGlvbi5t
ZClcbi0gW1JlZmVyZW5jZV0oc3BlY2lmaWNhdGlvbnMvMDdfcmVmZXJlbmNlLm1kKVxuLSBbUm9hZG1hcF0oc3BlY2lmaWNhdGlv
bnMvMDhfcm9hZG1hcC5tZClcbi0gW1BhY2thZ2luZ10oc3BlY2lmaWNhdGlvbnMvcGFja2FnaW5nLm1kKVxuXG4jIyBSZXBvc2l0
b3J5IE92ZXJ2aWV3XG5cbi0gW0FDTVAgcmVwb3NpdG9yeSBSRUFETUVdKC4uL1JFQURNRS5tZClcbi0gW1ZlcnNpb24gbWFya2Vy
XSguLi9WRVJTSU9OKVxuXG4jIyBTaGFyZWQgRGF0YSBDb250cmFjdFxuXG4tIFtBcHByb3ZlZCBzaGFyZWQgcHJvc2Ugc3BlY2lm
aWNhdGlvbl0oc3BlY2lmaWNhdGlvbnMvZGF0YV9zY2hlbWEubWQpXG4tIFtBRFItMDAwOTogU2hhcmVkIERhdGEgU2NoZW1hIEJh
c2VsaW5lXShhcmNoaXRlY3R1cmUvZGVjaXNpb25zL0FEUi0wMDA5LXNoYXJlZC1kYXRhLXNjaGVtYS1iYXNlbGluZS5tZClcbi0g
W0hpc3RvcmljYWwgZXZpZGVuY2UgYW5kIHJlY292ZXJ5IGludmVudG9yeV0oaGlzdG9yeS9SRUFETUUubWQpXG5cblRoZSBzaGFy
ZWQgcHJvc2UgYmFzZWxpbmUgd2FzIG93bmVyLWFwcHJvdmVkIGluIEF1Z3VzdCAyMDI2LiBNYWNoaW5lLXJlYWRhYmxlXG5zY2hl
bWFzLCBzdWJzeXN0ZW0gY29udHJhY3RzLCBjb25mb3JtYW5jZSBmaXh0dXJlcyBhbmQgcnVudGltZSByZW1haW4gZnV0dXJlIHdv
cmsuXG5cbiMjIFVubWFuYWdlZCBQcmVzZXJ2ZWQgRHJhZnRcblxuYGFyY2hpdGVjdHVyZS9kZWNpc2lvbnMvQUNNUF9TeXN0ZW1f
QXJjaGV0ZWN0dXJlLm1kYCBpcyBwcmVzZXJ2ZWQgb25seSBhc1xubm9uLWF1dGhvcml0YXRpdmUgZGVjaXNpb24gaW5wdXQuIEl0
IGlzIGRlbGliZXJhdGVseSBleGNsdWRlZCBmcm9tIHRoZVxuZ2VuZXJhdG9yIG1hbmlmZXN0IGFuZCByZW1haW5zIHVuY2hhbmdl
ZC5cbiIsImRvY3MvYXJjaGl0ZWN0dXJlL0FDTVBfU3lzdGVtX0FyY2hpdGVjdHVyZS5tZCI6IiMgQUNNUCBTeXN0ZW0gQXJjaGl0
ZWN0dXJlXG5cbiMjIFN0YXR1c1xuXG5BdXRob3JpdGF0aXZlIGNvbmNlcHR1YWwgYXJjaGl0ZWN0dXJlIGJhc2VsaW5lIGZvciBB
Q01QIHZlcnNpb24gYDAuMS4wYC5cbkFjY2VwdGVkIEFEUnMgZGVmaW5lIHRoZSBjdXJyZW50IGRlY2lzaW9ucy4gVGhpcyBkb2N1
bWVudCBkb2VzIG5vdCBlc3RhYmxpc2ggYVxuc2VyaWFsaXplZCBzY2hlbWEgb3IgY2xhaW0gdGhhdCBpbXBsZW1lbnRhdGlvbiBl
eGlzdHMuXG5cbiMjIFN5c3RlbSBQdXJwb3NlXG5cbkFDTVAgdHJhbnNmb3JtcyBleHRlcm5hbGx5IGF1dGhvcml6ZWQga25vd2xl
ZGdlLWJlYXJpbmcgc291cmNlIG1hdGVyaWFsIGludG9cbnByZXNlcnZlZCBldmlkZW5jZSwgcmV2aWV3YWJsZSBrbm93bGVkZ2Us
IHJlY29yZGVkIHZlcmlmaWNhdGlvbiBkZWNpc2lvbnMsIGFuZFxuaW5kZXBlbmRlbnRseSByZXF1ZXN0ZWQgY29uc3VtZXIgcGFj
a2FnZXMuXG5cbkFDTVAgbWlncmF0ZXMga25vd2xlZGdlLCBub3QgY29udmVyc2F0aW9ucy5cblxuIyMgU3BlY2lmaWNhdGlvbiBh
bmQgUmVwb3NpdG9yeSBEb21haW5zXG5cblByb3RvY29sIGFuZCBSb2FkbWFwIGFyZSBub3QgcnVudGltZSBwcm9jZXNzaW5nIGNv
bXBvbmVudHMuXG5cbi0gKipQcm90b2NvbCoqIGRlZmluZXMgc2hhcmVkIG9iamVjdCBjb250cmFjdHMsIG1pbmltdW0gbWV0YWRh
dGEsIGlkZW50aXR5LFxuICBsaWZlY3ljbGUsIHZlcnNpb25pbmcsIGNvbXBhdGliaWxpdHksIGFuZCBjcm9zcy1zdWJzeXN0ZW0g
aW52YXJpYW50cy5cbi0gKipSb2FkbWFwKiogcmVjb3JkcyBhcHByb3ZlZCBzZXF1ZW5jaW5nLCBkZXBlbmRlbmNpZXMsIGFuZCBm
dXR1cmUgd29yay5cblxuUnVudGltZSBjYXBhYmlsaXRpZXMgbXVzdCBjb25mb3JtIHRvIFByb3RvY29sLiBSb2FkbWFwIGVudHJp
ZXMgZG8gbm90IGJ5XG50aGVtc2VsdmVzIGF1dGhvcml6ZSBpbXBsZW1lbnRhdGlvbiBvciBjcmVhdGUgUHJvdG9jb2wgZGVwZW5k
ZW5jaWVzLlxuXG4jIyBSdW50aW1lIENhcGFiaWxpdHkgQm91bmRhcmllc1xuXG58IENhcGFiaWxpdHkgfCBSZXNwb25zaWJpbGl0
eSB8IFByaW1hcnkgY29uY2VwdHVhbCBvdXRwdXQgfFxufCAtLS0gfCAtLS0gfCAtLS0gfFxufCBJbmdlc3Rpb24gfCBBY2NlcHQg
ZXh0ZXJuYWxseSBhdXRob3JpemVkIHNvdXJjZXMsIHByZXNlcnZlIHJldGFpbmVkIGNvbnRlbnQsIGFuZCByZWNvcmQgYWNxdWlz
aXRpb24gcHJvdmVuYW5jZSBhbmQgbGltaXRhdGlvbnMuIHwgU291cmNlIEFydGlmYWN0IHxcbnwgRXh0cmFjdGlvbiB8IFByb2R1
Y2UgcmV2aWV3YWJsZSBjYW5kaWRhdGVzLCB2ZXJzaW9uZWQgY2xhc3NpZmljYXRpb25zLCBhbmQgdHJhY2VhYmxlIGV4Y2x1c2lv
bnMgd2l0aG91dCBjaGFuZ2luZyBzb3VyY2UgY29udGVudC4gfCBLbm93bGVkZ2UgQ2FuZGlkYXRlIHxcbnwgVmVyaWZpY2F0aW9u
IHwgUmVjb3JkIGV2YWx1YXRpb24gYWN0aXZpdHksIGV2aWRlbmNlLCB1bmNlcnRhaW50eSwgY29uZmxpY3QsIGFuZCBodW1hbiBk
ZWNpc2lvbnMgY29uY2VybmluZyBjYW5kaWRhdGVzLiB8IFZlcmlmaWNhdGlvbiBSZWNvcmQgfFxufCBLbm93bGVkZ2UgfCBDcmVh
dGUgb3IgdXBkYXRlIEtub3dsZWRnZSBPYmplY3RzIGZyb20gZWxpZ2libGUgY2FuZGlkYXRlcyB3aGlsZSByZXRhaW5pbmcgZGVj
aXNpb24gYW5kIHNvdXJjZSBsaW5lYWdlLiB8IEtub3dsZWRnZSBPYmplY3QgfFxufCBSZWZlcmVuY2UgfCBPd24gZHVyYWJsZSBp
ZGVudGlmaWVycywgcmVzb2x2YWJsZSBjaXRhdGlvbnMsIGNyb3NzLW9iamVjdCBsaW5lYWdlLCBhbmQgaGlzdG9yaWNhbCByZWxh
dGlvbnNoaXBzLiB8IFJlZmVyZW5jZSBSZWNvcmQgfFxufCBBdXRvbWF0aW9uIHwgQ29vcmRpbmF0ZSBhcHByb3ZlZCB3b3JrIHdp
dGhvdXQgZGVmaW5pbmcgcGFja2FnZSBzZW1hbnRpY3Mgb3IgYnlwYXNzaW5nIGdhdGVzLiB8IFdvcmtmbG93IGV4ZWN1dGlvbiBy
ZWNvcmQgfFxufCBQYWNrYWdpbmcgfCBTZWxlY3QgYW5kIGFzc2VtYmxlIG9uZSBvciBtb3JlIGluZGVwZW5kZW50bHkgcmVxdWVz
dGVkIGNvbnN1bWVyIHBhY2thZ2VzIHdpdGggbWFuaWZlc3RzIGFuZCBsaW5lYWdlLiB8IENvbnN1bWVyIFBhY2thZ2UgfFxuXG5T
dWJzeXN0ZW0tc3BlY2lmaWMgZmllbGRzLCBzdGF0ZXMsIHRyYW5zaXRpb25zLCB2YWxpZGF0aW9uLCBhbmQgcHJvY2Vzc2luZ1xu
YmVsb25nIGluIHN1YnN5c3RlbSBzcGVjaWZpY2F0aW9ucy4gQ29uY2VwdHVhbCBvdXRwdXQgbmFtZXMgZG8gbm90IGltcGx5IGFu
XG5hcHByb3ZlZCBwZXJzaXN0ZW5jZSBtb2RlbC5cblxuIyMgQ29uY2VwdHVhbCBQcm9jZXNzaW5nIFJlbGF0aW9uc2hpcHNcblxu
YGBgdGV4dFxuRXh0ZXJuYWxseSBhdXRob3JpemVkIHNvdXJjZXNcbiAgICB8XG4gICAgdlxuSW5nZXN0aW9uIC0+IGltbXV0YWJs
ZSByZXRhaW5lZCBTb3VyY2UgQXJ0aWZhY3RzXG4gICAgfFxuICAgIHZcbkV4dHJhY3Rpb24gLT4gS25vd2xlZGdlIENhbmRpZGF0
ZXMgYW5kIHRyYWNlYWJsZSBjbGFzc2lmaWNhdGlvbnMvZXhjbHVzaW9uc1xuICAgIHxcbiAgICB2XG5WZXJpZmljYXRpb24gLT4g
VmVyaWZpY2F0aW9uIFJlY29yZHMgYW5kIGh1bWFuIGRlY2lzaW9uc1xuICAgIHxcbiAgICB2XG5Lbm93bGVkZ2UgLT4gZWxpZ2li
bGUgS25vd2xlZGdlIE9iamVjdHNcbiAgICB8XG4gICAgdlxuUGFja2FnaW5nIC0+IGluZGVwZW5kZW50bHkgcmVxdWVzdGVkIENv
bnN1bWVyIFBhY2thZ2VzXG5cblJlZmVyZW5jZSBzdXBwbGllcyBkdXJhYmxlIGlkZW50aXR5LCBjaXRhdGlvbnMsIGxpbmVhZ2Us
IGFuZCBoaXN0b3J5LlxuQXV0b21hdGlvbiBtYXkgY29vcmRpbmF0ZSBydW50aW1lIGNhcGFiaWxpdGllcyBzdWJqZWN0IHRvIFBy
b3RvY29sIGdhdGVzLlxuYGBgXG5cblRoZXJlIGlzIG5vIHNlcGFyYXRlIHBlcnNpc3RlbnQg4oCcVmVyaWZpZWQgS25vd2xlZGdl
4oCdIG9iamVjdCBpbiB0aGlzIGJhc2VsaW5lLlxuVmVyaWZpY2F0aW9uIFJlY29yZHMgZG9jdW1lbnQgZXZhbHVhdGlvbiBhbmQg
aHVtYW4gZGVjaXNpb25zIGFib3V0IEtub3dsZWRnZVxuQ2FuZGlkYXRlcy4gQW4gZWxpZ2libGUgY2FuZGlkYXRlIG1heSBjcmVh
dGUgb3IgdXBkYXRlIGEgS25vd2xlZGdlIE9iamVjdDtcbuKAnFZlcmlmaWVkIEtub3dsZWRnZeKAnSBkZXNjcmliZXMgYSBjb25j
ZXB0dWFsIHN0YXRlIG9ubHkuXG5cbiMjIFNvdXJjZSBQcmVzZXJ2YXRpb24gYW5kIEF1dGhvcml6YXRpb25cblxuUmV0YWluZWQg
U291cmNlIEFydGlmYWN0IGNvbnRlbnQgaXMgaW1tdXRhYmxlLiBDb3JyZWN0aW9ucyBhbmQgcmVwbGFjZW1lbnRzXG5jcmVhdGUg
bGlua2VkIGFydGlmYWN0cyBvciB2ZXJzaW9ucy4gRGVsZXRpb24gb2NjdXJzIG9ubHkgdW5kZXIgYW4gZXh0ZXJuYWxseVxuYXV0
aG9yaXplZCByZXRlbnRpb24gcG9saWN5LCBhbmQgQUNNUCByZXRhaW5zIG9ubHkgZGVsZXRpb24tZXZlbnQgbWV0YWRhdGFcbnBl
cm1pdHRlZCBieSB0aGF0IHBvbGljeS5cblxuQUNNUCBhY2NlcHRzIGFueSBleHRlcm5hbGx5IGF1dGhvcml6ZWQga25vd2xlZGdl
LWJlYXJpbmcgc291cmNlLiBBdXRob3JpemF0aW9uXG5jb21lcyBmcm9tIHRoZSB1c2VyLCBvcmdhbml6YXRpb24sIG9yIGFwcGxp
Y2FibGUgZ292ZXJuYW5jZSBwb2xpY3ksIG5vdCBmcm9tXG5BQ01QLiBNaXNzaW5nIGF1dGhvcml0eSBldmlkZW5jZSBvciBzb3Vy
Y2UgbGltaXRhdGlvbnMgbXVzdCByZW1haW4gZXhwbGljaXQuXG5cbiMjIFByb3ZlbmFuY2UgYW5kIFJlZmVyZW5jZSBSZXNwb25z
aWJpbGl0aWVzXG5cbkVhY2ggb3JpZ2luYXRpbmcgY2FwYWJpbGl0eSByZWNvcmRzIHByb3ZlbmFuY2UgY3JlYXRlZCBieSBpdHMg
b3BlcmF0aW9ucy5cblJlZmVyZW5jZSBvd25zIGR1cmFibGUgaWRlbnRpZmllcnMsIHJlc29sdmFibGUgY2l0YXRpb25zLCBjcm9z
cy1vYmplY3QgbGluZWFnZVxubGlua3MsIGFuZCBoaXN0b3JpY2FsIHJlbGF0aW9uc2hpcHMuIFJlZmVyZW5jZSBtYXkgaW5kZXgg
b3Igbm9ybWFsaXplXG5vcmlnaW5hdGluZyBwcm92ZW5hbmNlIGJ1dCBjYW5ub3Qgc2lsZW50bHkgcmVwbGFjZSBpdC5cblxuQUNN
UCByZWNvcmRzIGV2ZXJ5IGtub3duIGlucHV0LCB0cmFuc2Zvcm1hdGlvbiwgdmVyc2lvbiwgdmVyaWZpY2F0aW9uIGFjdGl2aXR5
LFxuaHVtYW4gZGVjaXNpb24sIGFuZCBwYWNrYWdlLXNlbGVjdGlvbiBjb250ZXh0LiBJdCBkb2VzIG5vdCBjbGFpbSBjb21wbGV0
ZSBvclxucGVyZmVjdCBwcm92ZW5hbmNlIHdoZW4gZXZpZGVuY2UgaXMgbWlzc2luZyBvciB1bmNlcnRhaW4uXG5cbiMjIFBhY2th
Z2luZyBhbmQgQXV0b21hdGlvblxuXG5QYWNrYWdpbmcgaXMgc2VwYXJhdGUgZnJvbSBBdXRvbWF0aW9uLiBQYWNrYWdpbmcgZGVm
aW5lcyB0aGUgbWVhbmluZyxcbnNlbGVjdGlvbiBzY29wZSwgaW50ZW5kZWQgY29uc3VtZXIsIGxpbmVhZ2UsIG1hbmlmZXN0LCBk
aXNjbG9zdXJlLCBhcHByb3ZhbCxcbnJlcHJvZHVjaWJpbGl0eSwgYW5kIGhhbmRvZmYgb2JsaWdhdGlvbnMgb2YgYSBDb25zdW1l
ciBQYWNrYWdlLiBBdXRvbWF0aW9uIG1heVxuY29vcmRpbmF0ZSBQYWNrYWdpbmcgYnV0IGNhbm5vdCBkZWZpbmUgdGhvc2Ugc2Vt
YW50aWNzIG9yIGJ5cGFzcyBzZWxlY3Rpb24sXG52ZXJpZmljYXRpb24sIG9yIGh1bWFuLWFwcHJvdmFsIHJlcXVpcmVtZW50cy5c
blxuQSByZXF1ZXN0IG1heSBwcm9kdWNlIG9uZSBvciBtb3JlIENvbnN1bWVyIFBhY2thZ2VzIGluZGVwZW5kZW50bHkuIE1pZ3Jh
dGlvblxuYW5kIFJBRyBwYWNrYWdlcyBhcmUgbm90IHJlcXVpcmVkIGFzIGEgcGFpci5cblxuIyMgQXJjaGl0ZWN0dXJhbCBCb3Vu
ZGFyaWVzXG5cbkFDTVAgZW5kcyBhdCBhbiBpbnNwZWN0YWJsZSBjb25zdW1lciBoYW5kb2ZmIGZvciBlYWNoIENvbnN1bWVyIFBh
Y2thZ2UuIEFDTVBcbnJlbWFpbnMgcmVzcG9uc2libGUgZm9yIGl0cyBTb3VyY2UgQXJ0aWZhY3RzLCBtaWdyYXRpb24tc2NvcGVk
IHZlcmlmaWNhdGlvbixcbnBvcnRhYmxlIEtub3dsZWRnZSBPYmplY3RzLCBsaW5lYWdlLCBwYWNrYWdlIGNvbnN0cnVjdGlvbiwg
YW5kIGhhbmRvZmZcbmV2aWRlbmNlLiBBIHJlY2VpdmluZyBzeXN0ZW0gcmVtYWlucyByZXNwb25zaWJsZSBmb3IgaXRzIG93biBh
Y2NlcHRhbmNlLFxucmV0YWluZWQgcmVwcmVzZW50YXRpb24sIG9yZ2FuaXphdGlvbmFsIGF1dGhvcml0eSwgcmV0cmlldmFsIGF1
dGhvcml6YXRpb24sXG5hbmQgZG93bnN0cmVhbSBnb3Zlcm5hbmNlLlxuXG5LR0kgaXMgYSBzZXBhcmF0ZSwgaW5kZXBlbmRlbnRs
eSB1c2FibGUgcHJvamVjdC4gSXQgbWF5IGJlIHN1cHBvcnRlZCBpbiB0aGVcbmZ1dHVyZSBhcyBhbiBvcHRpb25hbCBkb3duc3Ry
ZWFtIGNvbnN1bWVyLCBidXQgaXQgaXMgbm90IGFuIEFDTVAgZGVwZW5kZW5jeVxuYW5kIG5vIEFDTVDigJNLR0kgaW50ZXJmYWNl
IGlzIGVzdGFibGlzaGVkIGJ5IHRoaXMgYXJjaGl0ZWN0dXJlLlxuXG5BQ01QIG93bnMgaXRzIHJlY29yZGVkIHByZXNlcnZhdGlv
biwgdHJhbnNmb3JtYXRpb24sIHZlcmlmaWNhdGlvbiwgaWRlbnRpdHksXG5saW5lYWdlLCBzZWxlY3Rpb24sIGFuZCBwYWNrYWdp
bmcgYWN0aXZpdGllcy4gSXQgZG9lcyBub3Qgb3duIHNvdXJjZS1wbGF0Zm9ybVxuYmVoYXZpb3IsIGdyYW50IHNvdXJjZSBhdXRo
b3JpemF0aW9uLCBlc3RhYmxpc2ggdHJ1dGggYmV5b25kIGV2aWRlbmNlIGFuZFxuaHVtYW4gZGVjaXNpb25zLCBvciBnb3Zlcm4g
YSBjb25zdW1lciBhZnRlciBoYW5kb2ZmLlxuXG5OYW1lZCBpbnRlZ3JhdGlvbnMgcmVtYWluIGFkYXB0ZXItYmFzZWQgUm9hZG1h
cCBjYW5kaWRhdGVzIHVudGlsIGluZGl2aWR1YWxseVxuYXBwcm92ZWQuIERpc2N1c3Npb24gYWxvbmUgZG9lcyBub3QgbWFrZSBh
IHBsYXRmb3JtIGEgUHJvdG9jb2wgZGVwZW5kZW5jeS5cblxuIyMgQXJjaGl0ZWN0dXJhbCBJbnZhcmlhbnRzXG5cbjEuIFJldGFp
bmVkIFNvdXJjZSBBcnRpZmFjdCBjb250ZW50IGlzIGltbXV0YWJsZSBleGNlcHQgZm9yIGV4dGVybmFsbHlcbiAgIGF1dGhvcml6
ZWQgcG9saWN5IGRlbGV0aW9uLCB3aXRoIG9ubHkgcGVybWl0dGVkIGRlbGV0aW9uLWV2ZW50IG1ldGFkYXRhXG4gICByZXRhaW5l
ZC5cbjIuIENvcnJlY3Rpb25zLCByZXBsYWNlbWVudHMsIHRyYW5zZm9ybWF0aW9ucywgYW5kIGV4Y2x1c2lvbnMgYXJlIGxpbmtl
ZCBhbmRcbiAgIHRyYWNlYWJsZSB3aXRob3V0IHJld3JpdGluZyBwcmVzZXJ2ZWQgc291cmNlLlxuMy4gS25vd24gcHJvdmVuYW5j
ZSBpcyByZWNvcmRlZDsgbWlzc2luZyBhbmQgdW5jZXJ0YWluIGxpbmVhZ2Ugc3RheXMgdmlzaWJsZS5cbjQuIEh1bWFuIGF1dGhv
cml0eSBpcyBleHBsaWNpdCBhbmQgZGlzdGluZ3Vpc2hhYmxlIGZyb20gYXV0b21hdGVkIGV2YWx1YXRpb24uXG41LiBQYWNrYWdp
bmcgYW5kIEF1dG9tYXRpb24gcmVtYWluIHNlcGFyYXRlIGNhcGFiaWxpdHkgYm91bmRhcmllcy5cbjYuIENvbnN1bWVyIHBhY2th
Z2VzIGFyZSBpbmRlcGVuZGVudGx5IHJlcXVlc3RlZCBhbmQgaWRlbnRpZnkgdHlwZSwgaW50ZW5kZWRcbiAgIGNvbnN1bWVyLCBz
ZWxlY3Rpb24gc2NvcGUsIGxpbmVhZ2UsIGFuZCBsaW1pdGF0aW9ucy5cbjcuIFNoYXJlZCBhcHByb3ZlZCBjb250cmFjdHMgYW5k
IHNjaGVtYXMgcHJlY2VkZSBkZXBlbmRlbnQgaW1wbGVtZW50YXRpb24uXG44LiBDb25jZXB0dWFsIGRlc2NyaXB0aW9ucywgZHJh
ZnQgcHJvcG9zYWxzLCBhbmQgYXBwcm92ZWQgbm9ybWF0aXZlIHNjaGVtYXNcbiAgIHJlbWFpbiBkaXN0aW5ndWlzaGFibGUuXG5c
biMjIFJlbGF0ZWQgU3BlY2lmaWNhdGlvbnMgYW5kIERlY2lzaW9uc1xuXG4tIFtQcm90b2NvbF0oLi4vc3BlY2lmaWNhdGlvbnMv
MDFfcHJvdG9jb2wubWQpXG4tIFtJbmdlc3Rpb25dKC4uL3NwZWNpZmljYXRpb25zLzAyX2luZ2VzdGlvbi5tZClcbi0gW0V4dHJh
Y3Rpb25dKC4uL3NwZWNpZmljYXRpb25zLzAzX2V4dHJhY3Rpb24ubWQpXG4tIFtWZXJpZmljYXRpb25dKC4uL3NwZWNpZmljYXRp
b25zLzA0X3ZlcmlmaWNhdGlvbi5tZClcbi0gW0tub3dsZWRnZSBNb2RlbF0oLi4vc3BlY2lmaWNhdGlvbnMvMDVfa25vd2xlZGdl
X21vZGVsLm1kKVxuLSBbQXV0b21hdGlvbl0oLi4vc3BlY2lmaWNhdGlvbnMvMDZfYXV0b21hdGlvbi5tZClcbi0gW1JlZmVyZW5j
ZV0oLi4vc3BlY2lmaWNhdGlvbnMvMDdfcmVmZXJlbmNlLm1kKVxuLSBbUm9hZG1hcF0oLi4vc3BlY2lmaWNhdGlvbnMvMDhfcm9h
ZG1hcC5tZClcbi0gW1BhY2thZ2luZ10oLi4vc3BlY2lmaWNhdGlvbnMvcGFja2FnaW5nLm1kKVxuLSBbQWNjZXB0ZWQgYXJjaGl0
ZWN0dXJlIGRlY2lzaW9uc10oZGVjaXNpb25zL0FEUi0wMDAyLXNvdXJjZS1wcmVzZXJ2YXRpb24tYW5kLWxpbmVhZ2UubWQpXG4t
IFtTaGFyZWQgRGF0YSBTY2hlbWEgU3BlY2lmaWNhdGlvbl0oLi4vc3BlY2lmaWNhdGlvbnMvZGF0YV9zY2hlbWEubWQpXG4iLCJk
b2NzL2FyY2hpdGVjdHVyZS9BQ01QX1RlY2huaWNhbF9BcmNoaXRlY3R1cmUubWQiOiIjIEFDTVAgVGVjaG5pY2FsIEFyY2hpdGVj
dHVyZVxuXG4jIyBTdGF0dXNcblxuQXV0aG9yaXRhdGl2ZSB0ZWNobmljYWwgYm91bmRhcnkgZm9yIEFDTVAgdmVyc2lvbiBgMC4x
LjBgLiBJdCBkZWZpbmVzIGNvbnRyYWN0XG5hbmQgY2FwYWJpbGl0eSBzZXBhcmF0aW9uIHdpdGhvdXQgc2VsZWN0aW5nIGltcGxl
bWVudGF0aW9uIHRlY2hub2xvZ2llcyBvclxuZXN0YWJsaXNoaW5nIGEgc2VyaWFsaXplZCBkYXRhIHNjaGVtYS5cblxuIyMgRG9t
YWluIFNlcGFyYXRpb25cblxuQUNNUCBkaXN0aW5ndWlzaGVzIHNwZWNpZmljYXRpb24gZG9tYWlucyBmcm9tIHJ1bnRpbWUgY2Fw
YWJpbGl0aWVzOlxuXG4tIFByb3RvY29sIGlzIHRoZSBub3JtYXRpdmUgY29udHJhY3QgZG9tYWluLlxuLSBSb2FkbWFwIGlzIHRo
ZSBzZXF1ZW5jaW5nIGFuZCBmdXR1cmUtd29yayBkb21haW4uXG4tIEluZ2VzdGlvbiwgRXh0cmFjdGlvbiwgVmVyaWZpY2F0aW9u
LCBLbm93bGVkZ2UsIFJlZmVyZW5jZSwgQXV0b21hdGlvbiwgYW5kXG4gIFBhY2thZ2luZyBhcmUgcnVudGltZSBjYXBhYmlsaXR5
IGJvdW5kYXJpZXMuXG5cblByb3RvY29sIGFuZCBSb2FkbWFwIGFyZSBub3QgZGVwbG95YWJsZSBwcm9jZXNzaW5nIGNvbXBvbmVu
dHMuIEEgcGh5c2ljYWxcbmltcGxlbWVudGF0aW9uIG1heSBjb21iaW5lIGNhcGFiaWxpdGllcywgYnV0IGl0IG11c3QgcHJlc2Vy
dmUgdGhlaXIgYXBwcm92ZWRcbnJlc3BvbnNpYmlsaXR5IGFuZCBhdXRob3JpdHkgYm91bmRhcmllcy5cblxuIyMgQ29udHJhY3Qg
UmVzcG9uc2liaWxpdGllc1xuXG5Qcm90b2NvbCBkZWZpbmVzIHNoYXJlZCBvYmplY3QgY29udHJhY3RzLCBtaW5pbXVtIG1ldGFk
YXRhIGNhdGVnb3JpZXMsXG5pZGVudGl0eSBydWxlcywgbGlmZWN5Y2xlIHNlbWFudGljcywgdmVyc2lvbmluZywgY29tcGF0aWJp
bGl0eSwgYW5kXG5jcm9zcy1zdWJzeXN0ZW0gaW52YXJpYW50cy4gRWFjaCBzdWJzeXN0ZW0gc3BlY2lmaWNhdGlvbiBvd25zIGl0
cyBwYXJ0aWN1bGFyXG5maWVsZHMsIHN0YXRlcywgdHJhbnNpdGlvbnMsIHZhbGlkYXRpb24sIGFuZCBwcm9jZXNzaW5nIHJ1bGVz
LlxuXG5Db25jZXB0dWFsIGNvbnRyYWN0cyBhcmUgbm90IHNlcmlhbGl6ZWQgc2NoZW1hcy4gRnVuY3Rpb25hbGl0eSBkZXBlbmRp
bmcgb24gYVxuc2hhcmVkIGNvbnRyYWN0IG9yIHNjaGVtYSBtYXkgYmUgaW1wbGVtZW50ZWQgb25seSBhZnRlciB0aGF0IGNvbnRy
YWN0IG9yXG5zY2hlbWEgaXMgYXBwcm92ZWQuIFRoZSBzaGFyZWQgcHJvc2UgRGF0YSBTY2hlbWEgU3BlY2lmaWNhdGlvbiB3YXMg
b3duZXItYXBwcm92ZWQgb24gMjAyNi0wOC0xMDsgZXhlY3V0YWJsZSBzY2hlbWFzIHJlbWFpbiBmdXR1cmUgd29yay5cblxuIyMg
Q29uY2VwdHVhbCBSZWNvcmRzXG5cbnwgUmVjb3JkIGNvbmNlcHQgfCBCb3VuZGFyeSB8XG58IC0tLSB8IC0tLSB8XG58IFNvdXJj
ZSBBcnRpZmFjdCB8IEltbXV0YWJsZSByZXRhaW5lZCBjb250ZW50IHBsdXMgYXV0aG9yaXplZCBhY3F1aXNpdGlvbiBjb250ZXh0
IGFuZCBrbm93biBsaW1pdGF0aW9ucyB8XG58IEtub3dsZWRnZSBDYW5kaWRhdGUgfCBQcm9wb3NlZCBrbm93bGVkZ2UgcGx1cyBl
eHRyYWN0aW9uIHByb3ZlbmFuY2UgYW5kIGNsYXNzaWZpY2F0aW9uIGNvbnRleHQgfFxufCBWZXJpZmljYXRpb24gUmVjb3JkIHwg
RXZhbHVhdGlvbiBhY3Rpdml0eSwgZXZpZGVuY2UgcmVmZXJlbmNlcywgc291cmNlIGZpZGVsaXR5LCBleHRyYWN0aW9uIHF1YWxp
dHksIGRpc2Nsb3NlZCB1bmNlcnRhaW50eSwgY29uZmxpY3QsIGh1bWFuIGRlY2lzaW9ucywgYW5kIGVsaWdpYmlsaXR5IGZvciBh
biBhdXRob3JpemVkIEFDTVAgb3V0cHV0IHxcbnwgS25vd2xlZGdlIE9iamVjdCB8IFBvcnRhYmxlIEFDTVAga25vd2xlZGdlIGNy
ZWF0ZWQgb3IgdXBkYXRlZCBmcm9tIGVsaWdpYmxlIGNhbmRpZGF0ZXM7IG5vdCBwZXJtYW5lbnQgb3JnYW5pemF0aW9uYWwgdHJ1
dGggb3IgYSBzZXBhcmF0ZSDigJxWZXJpZmllZCBLbm93bGVkZ2XigJ0gcmVjb3JkIHxcbnwgUmVmZXJlbmNlIFJlY29yZCB8IER1
cmFibGUgaWRlbnRpdHksIHJlc29sdmFibGUgY2l0YXRpb24sIGxpbmVhZ2UsIGFuZCBoaXN0b3JpY2FsIHJlbGF0aW9uc2hpcHMg
fFxufCBXb3JrZmxvdyBleGVjdXRpb24gcmVjb3JkIHwgQ29vcmRpbmF0aW9uIG9mIEFDTVAgd29yayBhbmQgZ2F0ZSBvdXRjb21l
cyB3aXRob3V0IHBhY2thZ2Ugb3duZXJzaGlwIG9yIGluZmVycmVkIEtHSSBhY2NlcHRhbmNlIHxcbnwgQ29uc3VtZXIgUGFja2Fn
ZSB8IEluZGVwZW5kZW50bHkgcmVxdWVzdGVkIHNlbGVjdGVkIGNvbnRlbnQsIG1hbmlmZXN0LCBsaW5lYWdlLCBkaXNjbG9zdXJl
cywgYW5kIHJlY29yZGVkIGhhbmRvZmYgd2l0aG91dCByZWNlaXZlciBhY2NlcHRhbmNlIG9yIGRvd25zdHJlYW0tdXNlIGRlY2lz
aW9ucyB8XG5cblNoYXJlZCBmaWVsZHMgYW5kIGludGVyY2hhbmdlIG9ibGlnYXRpb25zIGFyZSBkZWZpbmVkIGJ5IHRoZSBhcHBy
b3ZlZCBwcm9zZSBjb250cmFjdC4gRXhlY3V0YWJsZSB2YWxpZGF0aW9uLCBwZXJzaXN0ZW5jZSBhbmQgc3Vic3lzdGVtLXNwZWNp
ZmljIGRldGFpbHMgcmVtYWluIGdhdGVkLlxuXG4jIyBQcm92ZW5hbmNlIEFyY2hpdGVjdHVyZVxuXG5PcmlnaW5hdGluZyBjYXBh
YmlsaXRpZXMgcmVjb3JkIHRoZSBwcm92ZW5hbmNlIHRoZWlyIG9wZXJhdGlvbnMgY3JlYXRlLlxuUmVmZXJlbmNlIG93bnMgZHVy
YWJsZSBpZGVudGlmaWVycywgcmVzb2x2YWJsZSBjaXRhdGlvbnMsIGNyb3NzLW9iamVjdCBsaW5lYWdlXG5saW5rcywgYW5kIGhp
c3RvcmljYWwgcmVsYXRpb25zaGlwcy4gSXQgbWF5IGluZGV4IG9yIG5vcm1hbGl6ZSBvcmlnaW5hdGluZ1xucHJvdmVuYW5jZSwg
YnV0IGl0IG11c3Qgbm90IHNpbGVudGx5IHJlcGxhY2Ugb3Igb3ZlcnN0YXRlIGl0LlxuXG5FdmVyeSBrbm93biBpbnB1dCwgdHJh
bnNmb3JtYXRpb24sIHZlcnNpb24sIHZlcmlmaWNhdGlvbiBhY3Rpdml0eSwgaHVtYW5cbmRlY2lzaW9uLCBhbmQgcGFja2FnZS1z
ZWxlY3Rpb24gY29udGV4dCBpcyByZWNvcmRlZC4gTWlzc2luZyBvciB1bmNlcnRhaW5cbmxpbmVhZ2UgcmVtYWlucyBleHBsaWNp
dDsgdGhlIHN5c3RlbSBkb2VzIG5vdCBjbGFpbSBwcm92ZW5hbmNlIGJleW9uZCBldmlkZW5jZS5cblxuIyMgUHJlc2VydmF0aW9u
IGFuZCBSZXRlbnRpb24gQm91bmRhcnlcblxuUmV0YWluZWQgU291cmNlIEFydGlmYWN0IGNvbnRlbnQgaXMgaW1tdXRhYmxlLiBB
IGNvcnJlY3Rpb24gb3IgcmVwbGFjZW1lbnQgaXNcbnJlcHJlc2VudGVkIGJ5IGEgbGlua2VkIGFydGlmYWN0IG9yIHZlcnNpb24u
IERlbGV0aW9uIGlzIHBlcm1pdHRlZCBvbmx5IHVuZGVyXG5hbiBleHRlcm5hbGx5IGF1dGhvcml6ZWQgcmV0ZW50aW9uIHBvbGlj
eSwgYW5kIHJlbWFpbmluZyBkZWxldGlvbi1ldmVudFxubWV0YWRhdGEgaXMgbGltaXRlZCB0byB3aGF0IHRoYXQgcG9saWN5IHBl
cm1pdHMuXG5cblRoaXMgYm91bmRhcnkgZG9lcyBub3QgcHJlc2NyaWJlIHN0b3JhZ2UgdGVjaG5vbG9neSBvciBhIHJldGVudGlv
biBzY2hlZHVsZS5cbkFDTVAgcmVjb3JkcyB0aGUgYXV0aG9yaXphdGlvbiBhbmQgbGltaXRhdGlvbnMgYXZhaWxhYmxlIHRvIGl0
IHJhdGhlciB0aGFuXG5jcmVhdGluZyBleHRlcm5hbCBhdXRob3JpdHkuXG5cbiMjIFBhY2thZ2luZyBhbmQgQ29vcmRpbmF0aW9u
XG5cblBhY2thZ2luZyBvd25zIENvbnN1bWVyIFBhY2thZ2Ugc2VtYW50aWNzLiBBdXRvbWF0aW9uIG1heSByZXF1ZXN0IG9yIGNv
b3JkaW5hdGVcblBhY2thZ2luZyB0aHJvdWdoIGFwcHJvdmVkIGNvbnRyYWN0cywgYnV0IGNhbm5vdCByZWRlZmluZSBzZWxlY3Rp
b24sIG1hbmlmZXN0LFxubGluZWFnZSwgZGlzY2xvc3VyZSwgdmVyaWZpY2F0aW9uLCBhcHByb3ZhbCwgcmVwcm9kdWNpYmlsaXR5
LCBvciBoYW5kb2ZmXG5yZXF1aXJlbWVudHMuXG5cbkVhY2ggcmVxdWVzdGVkIHBhY2thZ2Ugc3RhbmRzIG9uIGl0cyBvd24gYW5k
IGlkZW50aWZpZXMgaXRzIHR5cGUsIGludGVuZGVkXG5jb25zdW1lciwgc2VsZWN0aW9uIHNjb3BlLCBhbmQgbGluZWFnZS4gRGlm
ZmVyZW50IHBhY2thZ2UgdHlwZXMgbWF5IGJlXG5yZXF1ZXN0ZWQgc2VwYXJhdGVseTsgbm8gcGFpcmVkIE1pZ3JhdGlvbi9SQUcg
cHJvZHVjdGlvbiBydWxlIGV4aXN0cy5cblxuIyMgQWRhcHRlciBJbmRlcGVuZGVuY2VcblxuU291cmNlcyBhbmQgaW50ZWdyYXRp
b25zIHJlbWFpbiBiZWhpbmQgYWRhcHRlciBib3VuZGFyaWVzLiBBQ01QIGFjY2VwdHMgYW55XG5leHRlcm5hbGx5IGF1dGhvcml6
ZWQga25vd2xlZGdlLWJlYXJpbmcgc291cmNlIHRoYXQgYW4gYXBwcm92ZWQgYWRhcHRlciBjYW5cbnJlcHJlc2VudCB3aXRob3V0
IGNvbmNlYWxpbmcgbGltaXRhdGlvbnMuIE5hbWVkIGludGVncmF0aW9ucyByZW1haW4gUm9hZG1hcFxuY2FuZGlkYXRlcyB1bnRp
bCBpbmRpdmlkdWFsbHkgYXBwcm92ZWQgYW5kIGRvIG5vdCBiZWNvbWUgUHJvdG9jb2wgZGVwZW5kZW5jaWVzXG50aHJvdWdoIGRp
c2N1c3Npb24uXG5cbkEgS0dJIGFkYXB0ZXIsIHBhY2thZ2UgcHJvZmlsZSwgaWRlbnRpdHkgbWFwcGluZywgYWNrbm93bGVkZ21l
bnQgbWVjaGFuaXNtLFxubGlmZWN5Y2xlLWZlZWRiYWNrIG1lY2hhbmlzbSwgb3IgY29tcGF0aWJpbGl0eSBjb250cmFjdCByZXF1
aXJlcyBhIHNlcGFyYXRlXG5hcHByb3ZlZCBkZWNpc2lvbiBhbmQgc3BlY2lmaWNhdGlvbi5cblxuIyMgVGVjaG5vbG9neSBhbmQg
RGVwbG95bWVudCBEZWZlcnJhbFxuXG5ObyBsYW5ndWFnZSwgZGF0YWJhc2UsIGZyYW1ld29yaywgcXVldWUsIHdvcmtmbG93IGVu
Z2luZSwgcHJvdmlkZXIsIHNlcmlhbGl6ZWRcbnBhY2thZ2UgZm9ybWF0LCBvciBkZXBsb3ltZW50IHBsYXRmb3JtIGlzIHNlbGVj
dGVkIGJ5IHRoaXMgYXJjaGl0ZWN0dXJlLlxuTG9jYWwtZmlyc3Qgb3BlcmF0aW9uIHJlbWFpbnMgYSBkaXJlY3Rpb24gZm9yIGN1
c3RvZHkgYW5kIGluc3BlY3RhYmlsaXR5LCBub3RcbmFuIGltcGxlbWVudGF0aW9uIGNsYWltLlxuXG4jIyBSZWFkaW5lc3MgR2F0
ZVxuXG5CZWZvcmUgZGVwZW5kZW50IGZ1bmN0aW9uYWxpdHkgYmVnaW5zOlxuXG4xLiB0aGUgbmVjZXNzYXJ5IHNoYXJlZCBjb250
cmFjdCBhbmQgc2NoZW1hIG11c3QgYmUgaWRlbnRpZmllZDtcbjIuIGNvbmNlcHR1YWwgdGV4dCwgZHJhZnQgcHJvcG9zYWxzLCBh
bmQgYXBwcm92ZWQgbm9ybWF0aXZlIGFydGlmYWN0cyBtdXN0IGJlXG4gICBsYWJlbGVkIGRpc3RpbmN0bHk7XG4zLiBodW1hbiBh
cHByb3ZhbCBtdXN0IGJlIHJlY29yZGVkO1xuNC4gbGltaXRhdGlvbnMgYW5kIHVucmVzb2x2ZWQgY29tcGF0aWJpbGl0eSBxdWVz
dGlvbnMgbXVzdCByZW1haW4gdmlzaWJsZS5cblxuVGhlIHNoYXJlZCBwcm9zZSBzcGVjaWZpY2F0aW9uIGlzIGNvbXBsZXRlIGFu
ZCBhcHByb3ZlZC4gTm8gbWFjaGluZSBzY2hlbWEgaW5cbmBkb2NzL3NjaGVtYXMvYCBpcyBjcmVhdGVkIGJ5IHRoaXMgYWRvcHRp
b24uXG5cbiMjIFJlbGF0ZWQgRG9jdW1lbnRzXG5cbi0gW1N5c3RlbSBBcmNoaXRlY3R1cmVdKEFDTVBfU3lzdGVtX0FyY2hpdGVj
dHVyZS5tZClcbi0gW1Byb3RvY29sXSguLi9zcGVjaWZpY2F0aW9ucy8wMV9wcm90b2NvbC5tZClcbi0gW1BhY2thZ2luZ10oLi4v
c3BlY2lmaWNhdGlvbnMvcGFja2FnaW5nLm1kKVxuLSBbUm9hZG1hcF0oLi4vc3BlY2lmaWNhdGlvbnMvMDhfcm9hZG1hcC5tZClc
bi0gW1NjaGVtYSBSZWFkaW5lc3MgR2F0ZV0oZGVjaXNpb25zL0FEUi0wMDA3LXNjaGVtYS1yZWFkaW5lc3MtZ2F0ZS5tZClcbi0g
W1NoYXJlZCBEYXRhIFNjaGVtYSBTcGVjaWZpY2F0aW9uXSguLi9zcGVjaWZpY2F0aW9ucy9kYXRhX3NjaGVtYS5tZClcbiIsImRv
Y3Mvc3BlY2lmaWNhdGlvbnMvMDFfcHJvdG9jb2wubWQiOiIjIEFDTVAgUHJvdG9jb2wgU3BlY2lmaWNhdGlvblxuXG4jIyBTdGF0
dXNcblxuQXV0aG9yaXRhdGl2ZSBjb25jZXB0dWFsIFByb3RvY29sIGJhc2VsaW5lIGZvciB2ZXJzaW9uIGAwLjEuMGAuIFRoZSBz
ZW1hbnRpY1xuY29udHJhY3RzIGJlbG93IGFyZSBhcHByb3ZlZC4gU2VyaWFsaXplZCBzY2hlbWFzIGFuZCBjb25mb3JtYW5jZSB0
ZXN0cyBkbyBub3RcbnlldCBleGlzdCBhbmQgbXVzdCBub3QgYmUgaW5mZXJyZWQgZnJvbSB0aGlzIGRvY3VtZW50LlxuXG4jIyBQ
cm90b2NvbCBSb2xlXG5cblByb3RvY29sIGlzIGEgc3BlY2lmaWNhdGlvbiBkb21haW4sIG5vdCBhIHJ1bnRpbWUgcHJvY2Vzc2lu
ZyBjb21wb25lbnQuIEl0XG5kZWZpbmVzIG5vcm1hdGl2ZSBjb250cmFjdHMgdGhhdCBJbmdlc3Rpb24sIEV4dHJhY3Rpb24sIFZl
cmlmaWNhdGlvbixcbktub3dsZWRnZSwgUmVmZXJlbmNlLCBBdXRvbWF0aW9uLCBhbmQgUGFja2FnaW5nIG11c3QgZm9sbG93Llxu
XG5Sb2FkbWFwIGlzIGEgc2VwYXJhdGUgcmVwb3NpdG9yeSBkb21haW4gZm9yIHNlcXVlbmNpbmcgYW5kIGZ1dHVyZSB3b3JrLiBB
XG5Sb2FkbWFwIGVudHJ5IGRvZXMgbm90IGNyZWF0ZSBhIFByb3RvY29sIHJlcXVpcmVtZW50IG9yIGltcGxlbWVudGF0aW9uXG5h
cHByb3ZhbC5cblxuIyMgU2hhcmVkIE9iamVjdCBDb250cmFjdHNcblxuUHJvdG9jb2wgcmVjb2duaXplcyB0aGVzZSBzaGFyZWQg
Y29uY2VwdHM6XG5cbi0gKipTb3VyY2UgQXJ0aWZhY3Q6KiogZXh0ZXJuYWxseSBhdXRob3JpemVkIHNvdXJjZSBjb250ZW50IHJl
dGFpbmVkIGltbXV0YWJseVxuICB3aXRoIGtub3duIGFjcXVpc2l0aW9uIGNvbnRleHQgYW5kIGxpbWl0YXRpb25zO1xuLSAqKktu
b3dsZWRnZSBDYW5kaWRhdGU6KiogcHJvcG9zZWQga25vd2xlZGdlIHByb2R1Y2VkIGJ5IEV4dHJhY3Rpb247XG4tICoqVmVyaWZp
Y2F0aW9uIFJlY29yZDoqKiByZWNvcmRlZCBldmFsdWF0aW9uIGFjdGl2aXR5LCBldmlkZW5jZSwgdW5jZXJ0YWludHksXG4gIGNv
bmZsaWN0LCBhbmQgaHVtYW4gZGVjaXNpb25zIGFib3V0IGNhbmRpZGF0ZXM7XG4tICoqS25vd2xlZGdlIE9iamVjdDoqKiBrbm93
bGVkZ2UgY3JlYXRlZCBvciB1cGRhdGVkIGZyb20gZWxpZ2libGUgY2FuZGlkYXRlcztcbi0gKipSZWZlcmVuY2UgUmVjb3JkOioq
IGR1cmFibGUgaWRlbnRpdHksIHJlc29sdmFibGUgY2l0YXRpb24sIGNyb3NzLW9iamVjdFxuICBsaW5lYWdlLCBhbmQgaGlzdG9y
aWNhbCByZWxhdGlvbnNoaXA7XG4tICoqV29ya2Zsb3cgZXhlY3V0aW9uIHJlY29yZDoqKiBjb29yZGluYXRpb24gaGlzdG9yeSBw
cm9kdWNlZCBieSBBdXRvbWF0aW9uO1xuLSAqKkNvbnN1bWVyIFBhY2thZ2U6Kiogb25lIGluZGVwZW5kZW50bHkgcmVxdWVzdGVk
IHBhY2thZ2UgZm9yIGFuIGlkZW50aWZpZWRcbiAgdHlwZSwgY29uc3VtZXIsIGFuZCBzZWxlY3Rpb24gc2NvcGUuXG5cbkFDTVAg
ZG9lcyBub3QgY3VycmVudGx5IGRlZmluZSBhIHBlcnNpc3RlbnQg4oCcVmVyaWZpZWQgS25vd2xlZGdl4oCdIG9iamVjdC4gVGhl
XG50ZXJtIGRlc2NyaWJlcyBhIGNvbmNlcHR1YWwgdmVyaWZpZWQgc3RhdGUgdW5sZXNzIGEgbGF0ZXIgYXBwcm92ZWQgc2NoZW1h
XG5kZWNpc2lvbiBlc3RhYmxpc2hlcyBhIHNlcGFyYXRlIG9iamVjdC5cblxuRWxpZ2liaWxpdHkgbWVhbnMgZWxpZ2liaWxpdHkg
Zm9yIHRoZSBpZGVudGlmaWVkIEFDTVAgYWN0aW9uIG9yIGF1dGhvcml6ZWRcbkFDTVAgb3V0cHV0LiBBbiBlbGlnaWJsZSBjYW5k
aWRhdGUgbWF5IGNyZWF0ZSBvciB1cGRhdGUgYSBwb3J0YWJsZSBBQ01QXG5Lbm93bGVkZ2UgT2JqZWN0OyBpdCBkb2VzIG5vdCB0
aGVyZWJ5IGJlY29tZSBhdXRob3JpemVkIGZvciBvcmdhbml6YXRpb25hbFxucmVsaWFuY2UsIHJldHJpZXZhbCwgb3IgYWNjZXB0
YW5jZSBieSBhIHJlY2VpdmluZyBnb3Zlcm5hbmNlIHN5c3RlbS5cblxuIyMgTWluaW11bSBTaGFyZWQgTWV0YWRhdGFcblxuV2hl
biBhcHBsaWNhYmxlIGFuZCBhdmFpbGFibGUsIGV2ZXJ5IHNoYXJlZCBvYmplY3QgY29udHJhY3QgbXVzdCBpZGVudGlmeTpcblxu
LSBkdXJhYmxlIGlkZW50aXR5IGFuZCBvYmplY3Qga2luZDtcbi0gYXBwbGljYWJsZSBjb250cmFjdCBvciBzZW1hbnRpYyB2ZXJz
aW9uO1xuLSBsaWZlY3ljbGUgc3RhdHVzIGFuZCBoaXN0b3JpY2FsIHJlbGF0aW9uc2hpcHM7XG4tIG9yaWdpbmF0aW5nIGlucHV0
cyBhbmQgb3BlcmF0aW9uIGNvbnRleHQ7XG4tIGh1bWFuIGFjdG9yLCBhdXRob3JpdHksIGFuZCBkZWNpc2lvbiBzY29wZSB3aGVy
ZSBhIGRlY2lzaW9uIGV4aXN0cztcbi0gdW5jZXJ0YWludHksIGNvbmZsaWN0LCBvbWlzc2lvbnMsIGFuZCBrbm93biBsaW1pdGF0
aW9ucztcbi0gcmVmZXJlbmNlcyBuZWVkZWQgdG8gdHJhY2UgdHJhbnNmb3JtYXRpb25zIGFuZCBwYWNrYWdlIHNlbGVjdGlvbi5c
blxuVW5hdmFpbGFibGUgaW5mb3JtYXRpb24gcmVtYWlucyBleHBsaWNpdGx5IHVuYXZhaWxhYmxlLiBQcm90b2NvbCBkb2VzIG5v
dFxucGVybWl0IGludmVudGVkIHZhbHVlcyBvciBjbGFpbXMgb2YgcHJvdmVuYW5jZSBiZXlvbmQgZXZpZGVuY2UuIFNoYXJlZCBm
aWVsZHMgYW5kIHNlcmlhbGl6YXRpb24gb2JsaWdhdGlvbnMgYXJlIGRlZmluZWQgaW4gdGhlIGFwcHJvdmVkIHByb3NlIERhdGEg
U2NoZW1hIFNwZWNpZmljYXRpb247IGV4ZWN1dGFibGUgc2NoZW1hcyByZW1haW4gcGVuZGluZy5cblxuIyMgSWRlbnRpdHkgYW5k
IExpZmVjeWNsZSBSdWxlc1xuXG5SZXRhaW5lZCBTb3VyY2UgQXJ0aWZhY3QgY29udGVudCBpcyBpbW11dGFibGUuIENvcnJlY3Rp
b25zIGFuZCByZXBsYWNlbWVudHNcbmNyZWF0ZSBsaW5rZWQgYXJ0aWZhY3RzIG9yIHZlcnNpb25zLiBEZXJpdmVkIG9iamVjdHMg
cmV0YWluIHRoZWlyIG93biBpZGVudGl0eVxuYW5kIGxpbmtzIHRvIHByaW9yIGlucHV0cyBvciBzdGF0ZXMuIFN1cGVyc2Vzc2lv
biwgcmVqZWN0aW9uLCBleGNsdXNpb24sIGFuZFxucmVwcm9jZXNzaW5nIHByZXNlcnZlIGhpc3RvcnkgcmF0aGVyIHRoYW4gc2ls
ZW50bHkgcmV3cml0aW5nIGl0LlxuXG5Qcm90b2NvbCBsaWZlY3ljbGUgcnVsZXMgZ292ZXJuIEFDTVAtbWFuYWdlZCBvYmplY3Rz
IGFuZCByZWNvcmRzLiBDb3JyZWN0aW9uLFxudmVyc2lvbmluZywgcmVqZWN0aW9uLCBleGNsdXNpb24sIHJlcHJvY2Vzc2luZywg
YW5kIHN1cGVyc2Vzc2lvbiBwcmVzZXJ2ZVxuQUNNUCBoaXN0b3J5IGJ1dCBkbyBub3QgYWx0ZXIgb3IgZ292ZXJuIGEgZG93bnN0
cmVhbSBzeXN0ZW0ncyByZXRhaW5lZFxucmVwcmVzZW50YXRpb24uXG5cbkRlbGV0aW9uIG9jY3VycyBvbmx5IHVuZGVyIGFuIGV4
dGVybmFsbHkgYXV0aG9yaXplZCByZXRlbnRpb24gcG9saWN5LiBBQ01QXG5yZXRhaW5zIG9ubHkgdGhlIGRlbGV0aW9uLWV2ZW50
IG1ldGFkYXRhIHRoYXQgcG9saWN5IHBlcm1pdHMuXG5cblJlZmVyZW5jZSBvd25zIGR1cmFibGUgaWRlbnRpZmllcnMsIHJlc29s
dmFibGUgY2l0YXRpb25zLCBjcm9zcy1vYmplY3QgbGluZWFnZVxubGlua3MsIGFuZCBoaXN0b3JpY2FsIHJlbGF0aW9uc2hpcHMu
IE9yaWdpbmF0aW5nIHN1YnN5c3RlbXMgcmV0YWluIG93bmVyc2hpcFxub2YgcHJvdmVuYW5jZSBjcmVhdGVkIGJ5IHRoZWlyIG9w
ZXJhdGlvbnMuIFJlZmVyZW5jZSBtYXkgaW5kZXggb3Igbm9ybWFsaXplXG50aGF0IHByb3ZlbmFuY2UgYnV0IGNhbm5vdCBzaWxl
bnRseSByZXBsYWNlIGl0LlxuXG4jIyBWZXJzaW9uaW5nIGFuZCBDb21wYXRpYmlsaXR5XG5cbkNvbnRyYWN0cywgY2xhc3NpZmlj
YXRpb25zLCB0cmFuc2Zvcm1hdGlvbnMsIHZlcmlmaWNhdGlvbiBhY3Rpdml0eSwgcGFja2FnZVxuc2VsZWN0aW9uLCBhbmQgcmVs
ZXZhbnQgcnVsZXMgbXVzdCBpZGVudGlmeSB0aGVpciB2ZXJzaW9ucyB3aGVuIGtub3duLlxuQ29tcGF0aWJpbGl0eSBtdXN0IGJl
IGV4cGxpY2l0OiBhIGNvbnN1bWVyIG9yIHN1YnN5c3RlbSBtdXN0IG5vdCBhc3N1bWUgdGhhdFxuZGlmZmVyZW50bHkgdmVyc2lv
bmVkIGNvbnRyYWN0cyBhcmUgaW50ZXJjaGFuZ2VhYmxlLiBEZXRhaWxlZCBjb21wYXRpYmlsaXR5XG5ydWxlcyBiZWxvbmcgdG8g
YW4gYXBwcm92ZWQgc2hhcmVkIHNjaGVtYSBvciB0aGUgYWZmZWN0ZWQgc3Vic3lzdGVtXG5zcGVjaWZpY2F0aW9uLlxuXG4jIyBD
cm9zcy1TdWJzeXN0ZW0gSW52YXJpYW50c1xuXG4xLiBTb3VyY2UgYXV0aG9yaXphdGlvbiBpcyBleHRlcm5hbCB0byBBQ01QIGFu
ZCBpdHMgYXZhaWxhYmxlIGNvbnRleHQgaXNcbiAgIHJlY29yZGVkLlxuMi4gUmV0YWluZWQgc291cmNlIGNvbnRlbnQgaXMgaW1t
dXRhYmxlIGV4Y2VwdCBmb3IgYXV0aG9yaXplZCBwb2xpY3kgZGVsZXRpb24uXG4zLiBLbm93biBpbnB1dHMsIHRyYW5zZm9ybWF0
aW9ucywgdmVyc2lvbnMsIHZlcmlmaWNhdGlvbiwgaHVtYW4gZGVjaXNpb25zLCBhbmRcbiAgIHBhY2thZ2Utc2VsZWN0aW9uIGNv
bnRleHQgcmVtYWluIHRyYWNlYWJsZS5cbjQuIE1pc3Npbmcgb3IgdW5jZXJ0YWluIGxpbmVhZ2UgaXMgdmlzaWJsZS5cbjUuIENs
YXNzaWZpY2F0aW9ucyBhcmUgZXh0ZW5zaWJsZSBhbmQgdmVyc2lvbmVkOyBleGNsdXNpb25zIGRvIG5vdCBhbHRlciBzb3VyY2Vc
biAgIGFuZCByZW1haW4gdHJhY2VhYmxlLlxuNi4gVmVyaWZpY2F0aW9uIFJlY29yZHMgZG9jdW1lbnQgZXZhbHVhdGlvbiBhbmQg
aHVtYW4gZGVjaXNpb25zOyBlbGlnaWJsZVxuICAgY2FuZGlkYXRlcyBtYXkgY3JlYXRlIG9yIHVwZGF0ZSBLbm93bGVkZ2UgT2Jq
ZWN0cy5cbjcuIEh1bWFuIGFwcHJvdmFsIGNhbm5vdCBiZSBpbmZlcnJlZCBmcm9tIGF1dG9tYXRpb24sIG1vZGVsIG91dHB1dCwg
Y29uZmlkZW5jZSxcbiAgIG9yIGV2aWRlbmNlIHByZXNlbmNlLlxuOC4gUGFja2FnaW5nIGlzIHNlcGFyYXRlIGZyb20gQXV0b21h
dGlvbiBhbmQgcGFja2FnZXMgYXJlIGluZGVwZW5kZW50bHlcbiAgIHJlcXVlc3RlZC5cbjkuIE5hbWVkIGludGVncmF0aW9ucyBh
cmUgYWRhcHRlci1iYXNlZCBSb2FkbWFwIGNhbmRpZGF0ZXMgdW50aWwgaW5kaXZpZHVhbGx5XG4gICBhcHByb3ZlZC5cbjEwLiBB
cHByb3ZlZCBzaGFyZWQgY29udHJhY3RzIGFuZCBzY2hlbWFzIHByZWNlZGUgZGVwZW5kZW50IGltcGxlbWVudGF0aW9uLlxuXG4j
IyBQcm90b2NvbCBhbmQgU3Vic3lzdGVtIFNwZWNpZmljYXRpb24gQm91bmRhcnlcblxuUHJvdG9jb2wgb3ducyBzaGFyZWQgc2Vt
YW50aWNzLCBtaW5pbXVtIG1ldGFkYXRhLCBpZGVudGl0eSwgbGlmZWN5Y2xlLFxudmVyc2lvbmluZywgY29tcGF0aWJpbGl0eSwg
YW5kIGNyb3NzLXN1YnN5c3RlbSBpbnZhcmlhbnRzLiBFYWNoIHN1YnN5c3RlbVxuc3BlY2lmaWNhdGlvbiBvd25zIGl0cyBmaWVs
ZHMsIHN0YXRlcywgdHJhbnNpdGlvbnMsIHZhbGlkYXRpb24sIGFuZCBwcm9jZXNzaW5nLlxuTmVpdGhlciBjb25jZXB0dWFsIHBy
b3NlIG5vciBhIGRyYWZ0IHNjaGVtYSBpcyBhbiBhcHByb3ZlZCBub3JtYXRpdmUgc2NoZW1hLlxuXG4jIyBJbnB1dHMgYW5kIE91
dHB1dHNcblxuQUNNUCBtYXkgYWNjZXB0IGFueSBleHRlcm5hbGx5IGF1dGhvcml6ZWQga25vd2xlZGdlLWJlYXJpbmcgc291cmNl
LiBJdCBtYXlcbnByb2R1Y2UgU291cmNlIEFydGlmYWN0cywgS25vd2xlZGdlIENhbmRpZGF0ZXMsIFZlcmlmaWNhdGlvbiBSZWNv
cmRzLFxuS25vd2xlZGdlIE9iamVjdHMsIFJlZmVyZW5jZSBSZWNvcmRzLCB3b3JrZmxvdyBleGVjdXRpb24gcmVjb3JkcywgQ29u
c3VtZXJcblBhY2thZ2VzLCBtYW5pZmVzdHMsIGFuZCBhdWRpdCBjb250ZXh0LiBQYXJ0aWN1bGFyIGZpZWxkcyBhbmQgZm9ybWF0
cyBhcmUgbm90XG5kZWZpbmVkIGhlcmUuXG5cbiMjIEh1bWFuIEF1dGhvcml0eSBhbmQgTGltaXRhdGlvbnNcblxuSHVtYW5zIG9y
IGFwcGxpY2FibGUgZXh0ZXJuYWwgZ292ZXJuYW5jZSBkZXRlcm1pbmUgc291cmNlIGF1dGhvcml6YXRpb24gYW5kXG5hcHByb3Zh
bCBzY29wZS4gQUNNUCByZWNvcmRzIGRlY2lzaW9ucyBhbmQgYXNzaXN0cyBldmFsdWF0aW9uOyBpdCBkb2VzIG5vdFxuZ3JhbnQg
YXV0aG9yaXR5LCBlc3RhYmxpc2ggdW5pdmVyc2FsIHRydXRoLCBjb25jZWFsIGNvbmZsaWN0cywgb3IgZ292ZXJuIHRoZVxuY29u
c3VtZXIgYWZ0ZXIgaGFuZG9mZi5cblxuIyMgUmVsYXRlZCBTcGVjaWZpY2F0aW9uc1xuXG4tIFtJbmdlc3Rpb25dKDAyX2luZ2Vz
dGlvbi5tZClcbi0gW0V4dHJhY3Rpb25dKDAzX2V4dHJhY3Rpb24ubWQpXG4tIFtWZXJpZmljYXRpb25dKDA0X3ZlcmlmaWNhdGlv
bi5tZClcbi0gW0tub3dsZWRnZSBNb2RlbF0oMDVfa25vd2xlZGdlX21vZGVsLm1kKVxuLSBbQXV0b21hdGlvbl0oMDZfYXV0b21h
dGlvbi5tZClcbi0gW1JlZmVyZW5jZV0oMDdfcmVmZXJlbmNlLm1kKVxuLSBbUm9hZG1hcF0oMDhfcm9hZG1hcC5tZClcbi0gW1Bh
Y2thZ2luZ10ocGFja2FnaW5nLm1kKVxuLSBbU2hhcmVkIERhdGEgU2NoZW1hIFNwZWNpZmljYXRpb25dKGRhdGFfc2NoZW1hLm1k
KVxuIiwiZG9jcy9zcGVjaWZpY2F0aW9ucy8wOF9yb2FkbWFwLm1kIjoiIyBBQ01QIFJvYWRtYXBcblxuIyMgU3RhdHVzXG5cbkF1
dGhvcml0YXRpdmUgc2VxdWVuY2luZyBhbmQgZnV0dXJlLXdvcmsgZG9tYWluIGZvciB2ZXJzaW9uIGAwLjEuMGAuIFJvYWRtYXAg
aXNcbm5vdCBhIHJ1bnRpbWUgY29tcG9uZW50LiBBbiBlbnRyeSByZWNvcmRzIGludGVudCBvciBkZXBlbmRlbmN5OyBpdCBkb2Vz
IG5vdCBieVxuaXRzZWxmIGFwcHJvdmUgaW1wbGVtZW50YXRpb24sIGEgbmFtZWQgaW50ZWdyYXRpb24sIG9yIGEgUHJvdG9jb2wg
ZGVwZW5kZW5jeS5cblxuIyMgQ29tcGxldGVkIEFyY2hpdGVjdHVyZSBXb3JrXG5cbi0gZG9jdW1lbnRhdGlvbi1maXJzdCByZXBv
c2l0b3J5IHN0cnVjdHVyZSBlc3RhYmxpc2hlZDtcbi0gb3duZXItYXBwcm92ZWQgYXJjaGl0ZWN0dXJlIGRlY2lzaW9uIGJhc2Vs
aW5lIEQxLUQxMiByZWNvcmRlZDtcbi0gUHJvdG9jb2wgYW5kIHJ1bnRpbWUgY2FwYWJpbGl0eSBib3VuZGFyaWVzIGNsYXJpZmll
ZDtcbi0gUGFja2FnaW5nIGNvbmNlcHR1YWwgYm91bmRhcnkgc3BlY2lmaWVkO1xuLSBzY2hlbWEgcmVhZGluZXNzIGdhdGUgYWNj
ZXB0ZWQ7XG4tIEFDTVDigJNLR0kgcmVzcG9uc2liaWxpdHkgYm91bmRhcnkgZXN0YWJsaXNoZWQgYnkgQURSLTAwMDguXG5cbuKA
nENvbXBsZXRlZOKAnSBoZXJlIHJlZmVycyBvbmx5IHRvIHRoZSBsaXN0ZWQgc3BlY2lmaWNhdGlvbiB3b3JrLCBub3QgcnVudGlt
ZVxuZnVuY3Rpb25hbGl0eS5cblxuIyMgUmVxdWlyZWQgU3BlY2lmaWNhdGlvbiBXb3JrXG5cbiMjIyBEYXRhIFNjaGVtYSBTcGVj
aWZpY2F0aW9uXG5cblRoZSBbc2hhcmVkIHByb3NlIERhdGEgU2NoZW1hIFNwZWNpZmljYXRpb25dKGRhdGFfc2NoZW1hLm1kKSB3
YXMgYXBwcm92ZWQgb24gMjAyNi0wOC0xMCBmb2xsb3dpbmcgRDAx4oCTRDE4IGFwcHJvdmFsLiBNYWNoaW5lLXJlYWRhYmxlIHNj
aGVtYXMgYW5kIGRlcGVuZGVudCBzdWJzeXN0ZW0gY29udHJhY3RzIHJlbWFpbiBnYXRlZC4gVGhlIGFjY2VwdGVkIG1pbmltdW0g
aW5nZXN0aW9uIHBsYW4gc2VsZWN0cyBQeXRob24sIHV2LCBhIHBpbm5lZCBEcmFmdCAyMDIwLTEyIHZhbGlkYXRvciBhbmQgb2Zm
bGluZSB0YWcgVVJJIGlkZW50aWZpZXJzOyByZWFsIHBpbG90IHNjb3BlIGFuZCByZXRlbnRpb24gcmVtYWluIHVucmVzb2x2ZWQu
XG5cbiMjIyBTdWJzeXN0ZW0gQ29udHJhY3RzXG5cbkRlZmluZSBhbmQgYXBwcm92ZSBzdWJzeXN0ZW0tc3BlY2lmaWMgZmllbGRz
LCBzdGF0ZXMsIHRyYW5zaXRpb25zLCB2YWxpZGF0aW9uLFxuYW5kIHByb2Nlc3Npbmcgd2hlcmUgaW1wbGVtZW50YXRpb24gZGVw
ZW5kcyBvbiB0aGVtLiBTaGFyZWQgaWRlbnRpdGllcyxcbm1ldGFkYXRhLCBsaWZlY3ljbGUsIHZlcnNpb25pbmcsIGNvbXBhdGli
aWxpdHksIGFuZCBjcm9zcy1zdWJzeXN0ZW0gaW52YXJpYW50c1xubXVzdCByZW1haW4gY29uc2lzdGVudCB3aXRoIFByb3RvY29s
LlxuXG4jIyMgQ29uZm9ybWFuY2UsIFNlY3VyaXR5LCBhbmQgUmV0ZW50aW9uXG5cbkRlZmluZSBjb25mb3JtYW5jZSBleHBlY3Rh
dGlvbnMsIHRocmVhdCBhbmQgZGF0YS1oYW5kbGluZyByZXF1aXJlbWVudHMsIGFuZFxuaW50ZXJmYWNlcyB0byBleHRlcm5hbGx5
IGF1dGhvcml6ZWQgcmV0ZW50aW9uIHBvbGljaWVzIHdpdGhvdXQgdHJhbnNmZXJyaW5nXG5odW1hbiBvciBnb3Zlcm5hbmNlIGF1
dGhvcml0eSB0byBBQ01QLlxuXG4jIyBJbXBsZW1lbnRhdGlvbiBTZXF1ZW5jZVxuXG5JbXBsZW1lbnRhdGlvbiBtYXkgYmVnaW4g
b25seSB3aGVuIGl0cyBkZXBlbmRlbnQgc2hhcmVkIGNvbnRyYWN0cyBhbmQgc2NoZW1hc1xuYXJlIGFwcHJvdmVkLiBDYW5kaWRh
dGUgd29yayBpbmNsdWRlcyBib3VuZGVkIEluZ2VzdGlvbiwgRXh0cmFjdGlvbixcblZlcmlmaWNhdGlvbiwgS25vd2xlZGdlLCBS
ZWZlcmVuY2UsIEF1dG9tYXRpb24sIGFuZCBQYWNrYWdpbmcgY2FwYWJpbGl0aWVzLlxuUm9hZG1hcCBvcmRlciBkb2VzIG5vdCB3
YWl2ZSB2ZXJpZmljYXRpb24sIHNlbGVjdGlvbiwgb3IgaHVtYW4tYXBwcm92YWwgZ2F0ZXMuXG5cbiMjIEludGVncmF0aW9uIENh
bmRpZGF0ZXNcblxuTmFtZWQgaW50ZWdyYXRpb25zIHJlbWFpbiBhZGFwdGVyLWJhc2VkIGNhbmRpZGF0ZXMgdW50aWwgZWFjaCBp
cyBpbmRpdmlkdWFsbHlcbmFwcHJvdmVkLiBEaXNjdXNzaW9uLCBleGFtcGxlcywgb3Igcm9hZG1hcCBwbGFjZW1lbnQgZG8gbm90
IG1ha2UgYSBwbGF0Zm9ybSBhXG5Qcm90b2NvbCBkZXBlbmRlbmN5LiBBcHByb3ZhbCBtdXN0IGlkZW50aWZ5IHNjb3BlLCBhdXRo
b3JpdHksIGxpbWl0YXRpb25zLCBhbmRcbmFwcGxpY2FibGUgY29udHJhY3RzLlxuXG5BbnkgS0dJIGludGVncmF0aW9uIHJlbWFp
bnMgb3B0aW9uYWwgZnV0dXJlIHdvcmsgcmVxdWlyaW5nIGEgc2VwYXJhdGUgYXBwcm92ZWRcbmFkYXB0ZXIsIGludGVyZmFjZSwg
Y29tcGF0aWJpbGl0eSwgYW5kIGltcGxlbWVudGF0aW9uIGRlY2lzaW9uLlxuXG4jIyBQYWNrYWdlIEV2b2x1dGlvblxuXG5GdXR1
cmUgcGFja2FnZSB0eXBlcyBtYXkgYmUgcHJvcG9zZWQgaW5kZXBlbmRlbnRseSBmb3IgcGFydGljdWxhciBjb25zdW1lcnMuXG5N
aWdyYXRpb24gYW5kIFJBRyBwYWNrYWdlcyBhcmUgbm90IHJlcXVpcmVkIGFzIGEgcGFpci4gU2VyaWFsaXplZCBmb3JtYXRzLFxu
cHJvdmlkZXItc3BlY2lmaWMgcGFja2FnZXMsIGFuZCBpbXBsZW1lbnRhdGlvbiB0ZWNobm9sb2dpZXMgcmVxdWlyZSBzZXBhcmF0
ZVxuYXBwcm92YWwgYW5kIGFyZSBub3Qgc2VsZWN0ZWQgYnkgdGhlIGN1cnJlbnQgUGFja2FnaW5nIHNwZWNpZmljYXRpb24uXG5c
biMjIFJvYWRtYXAgQ29udHJvbHNcblxuRXZlcnkgaXRlbSBtdXN0IHByZXNlcnZlIGh1bWFuIGF1dGhvcml0eSBhbmQgdHJhbnNw
YXJlbnQgbGltaXRhdGlvbnMuIFRoZVxuUm9hZG1hcCByZWNvcmRzIHNlcXVlbmNpbmcgYW5kIGZ1dHVyZSB3b3JrOyBhY2NlcHRl
ZCBBRFJzIGFuZCBhcHByb3ZlZFxuc3BlY2lmaWNhdGlvbnMgZXN0YWJsaXNoIG5vcm1hdGl2ZSByZXF1aXJlbWVudHMuXG4iLCJS
RUFETUUubWQiOiIjIEFJIENoYXQgTWlncmF0aW9uIFByb3RvY29sIChBQ01QKVxuXG5WZXJzaW9uOiBgMC4xLjBgIOKAlCBkb2N1
bWVudGF0aW9uLWZpcnN0LCBwcmUtaW1wbGVtZW50YXRpb24uXG5cbiMjIE1pc3Npb25cblxuQUNNUCBtaWdyYXRlcyBrbm93bGVk
Z2UsIG5vdCBjb252ZXJzYXRpb25zLiBJdCBpcyBhIHBsYXRmb3JtLWluZGVwZW5kZW50IGtub3dsZWRnZSBwcmVzZXJ2YXRpb24s
IG1pZ3JhdGlvbiBhbmQgdHJhbnNmb3JtYXRpb24gcHJvdG9jb2wgaW50ZW5kZWQgdG8gbWFrZSBhY2N1bXVsYXRlZCBpbnRlbGxl
Y3R1YWwgd29yayBwb3J0YWJsZSBhY3Jvc3MgQUkgZW52aXJvbm1lbnRzIHdpdGhvdXQgbG9zaW5nIGV2aWRlbmNlLCBhdXRob3Jp
dHksIHVuY2VydGFpbnR5IG9yIGhpc3RvcnkuXG5cbkEgY29udmVyc2F0aW9uIGV4cG9ydCBwcmVzZXJ2ZXMgbWVzc2FnZXMuIEFD
TVAgYWltcyB0byBwcmVzZXJ2ZSBkZWNpc2lvbnMsIHJlcXVpcmVtZW50cywgcHJvY2VkdXJlcyBhbmQgb3RoZXIga25vd2xlZGdl
IGFzIGluc3BlY3RhYmxlIHJlY29yZHMgbGlua2VkIHRvIGltbXV0YWJsZSByZXRhaW5lZCBzb3VyY2UgY29udGVudC4gSXQgYWNj
ZXB0cyBhbnkgZXh0ZXJuYWxseSBhdXRob3JpemVkIGtub3dsZWRnZS1iZWFyaW5nIHNvdXJjZSB0aGF0IGFuIGFwcHJvdmVkIGFk
YXB0ZXIgY2FuIHJlcHJlc2VudC5cblxuIyMgQXJjaGl0ZWN0dXJlXG5cblByb3RvY29sIGRlZmluZXMgc2hhcmVkIGNvbnRyYWN0
czsgUm9hZG1hcCBkZWZpbmVzIHNlcXVlbmNpbmcuIE5laXRoZXIgaXMgYSBydW50aW1lIGNvbXBvbmVudC5cblxufCBDYXBhYmls
aXR5IHwgUmVzcG9uc2liaWxpdHkgfCBDYW5vbmljYWwgcmVjb3JkIHxcbnwgLS0tIHwgLS0tIHwgLS0tIHxcbnwgSW5nZXN0aW9u
IHwgQWNxdWlyZSBhbmQgcHJlc2VydmUgYXV0aG9yaXplZCBzb3VyY2VzIHwgU291cmNlIEFydGlmYWN0IHxcbnwgRXh0cmFjdGlv
biB8IElkZW50aWZ5IHJldmlld2FibGUga25vd2xlZGdlIGFuZCBleGNsdXNpb25zIHwgS25vd2xlZGdlIENhbmRpZGF0ZSB8XG58
IFZlcmlmaWNhdGlvbiB8IFJlY29yZCBldmFsdWF0aW9uLCBldmlkZW5jZSBhbmQgc2NvcGVkIGh1bWFuIGRlY2lzaW9ucyB8IFZl
cmlmaWNhdGlvbiBSZWNvcmQgfFxufCBLbm93bGVkZ2UgfCBDcmVhdGUgb3IgdXBkYXRlIGVsaWdpYmxlIHBvcnRhYmxlIGtub3ds
ZWRnZSB8IEtub3dsZWRnZSBPYmplY3QgfFxufCBSZWZlcmVuY2UgfCBEdXJhYmxlIGlkZW50aXR5LCBjaXRhdGlvbnMsIGxpbmVh
Z2UgYW5kIGhpc3RvcnkgfCBSZWZlcmVuY2UgUmVjb3JkIHxcbnwgQXV0b21hdGlvbiB8IENvb3JkaW5hdGUgd29ya2Zsb3dzLCBn
YXRlcyBhbmQgcmV0cmllcyB8IFdvcmtmbG93IEV4ZWN1dGlvbiBSZWNvcmQgfFxufCBQYWNrYWdpbmcgfCBJbmRlcGVuZGVudGx5
IHJlcXVlc3RlZCBjb25zdW1lciBvdXRwdXRzIGFuZCBtYW5pZmVzdHMgfCBDb25zdW1lciBQYWNrYWdlIHxcblxuUmVmZXJlbmNl
IGFuZCBBdXRvbWF0aW9uIHNwYW4gdGhlIHByb2Nlc3NpbmcgY2FwYWJpbGl0aWVzLiBUaGVyZSBpcyBubyBzZXBhcmF0ZSBwZXJz
aXN0ZW50IFZlcmlmaWVkIEtub3dsZWRnZSByZWNvcmQuXG5cbiMjIFNoYXJlZCBkYXRhIGNvbnRyYWN0XG5cblRoZSBvd25lciBh
cHByb3ZlZCBEMDHigJNEMTggYW5kIHRoZSBzaGFyZWQgcHJvc2UgRGF0YSBTY2hlbWEgU3BlY2lmaWNhdGlvbiBvbiAyMDI2LTA4
LTEwLiBUaGUgb3JpZ2luYWwgc3BlY2lmaWNhdGlvbiBpcyBwcmVzZXJ2ZWQgYnl0ZS1mb3ItYnl0ZSBhdCBbZG9jcy9zcGVjaWZp
Y2F0aW9ucy9kYXRhX3NjaGVtYS5tZF0oZG9jcy9zcGVjaWZpY2F0aW9ucy9kYXRhX3NjaGVtYS5tZCk7IGl0cyBoaXN0b3JpY2Fs
IGRyYWZ0IGhlYWRlciBpcyBpbnRlcnByZXRlZCBieSBbQURSLTAwMDldKGRvY3MvYXJjaGl0ZWN0dXJlL2RlY2lzaW9ucy9BRFIt
MDAwOS1zaGFyZWQtZGF0YS1zY2hlbWEtYmFzZWxpbmUubWQpLiBSZXBvc2l0b3J5IGFkb3B0aW9uIGlzIHJlY29yZGVkIGluIEFE
Ui0wMDA5IGZvbGxvd2luZyB0aGUgRGVjZW1iZXIgMjAyNiByZWNvdmVyeSBhbmQgb3duZXItZGlyZWN0ZWQgaW50ZWdyYXRpb24u
XG5cblRoZSBjb250cmFjdCBkZWZpbmVzIFVURi04IEpTT04gaW50ZXJjaGFuZ2UsIEpTT04gU2NoZW1hIERyYWZ0IDIwMjAtMTIs
IGNhbm9uaWNhbCBvYmplY3Qga2luZHMsIHNoYXJlZCBlbnZlbG9wZXMgYW5kIHBheWxvYWRzLCBsb2dpY2FsIGFuZCBleGFjdC12
ZXJzaW9uIGlkZW50aXR5LCBhdXRob3JpdHksIHN0cnVjdHVyZWQgYWJzZW5jZSwgY2l0YXRpb24gcmVzb2x1dGlvbiwgbGlmZWN5
Y2xlLCBwcm92ZW5hbmNlLCBkZXRhY2hlZCBpbnRlZ3JpdHkgYmluZGluZ3MsIGNvbXBhdGliaWxpdHksIGRpYWdub3N0aWNzIGFu
ZCBjb25mb3JtYW5jZSBldmlkZW5jZS4gSXQgZG9lcyBub3QgZXN0YWJsaXNoIGV4ZWN1dGFibGUgc2NoZW1hcyBvciBydW50aW1l
IGZ1bmN0aW9uYWxpdHkuXG5cbiMjIEF1dGhvcml0eSBhbmQgYm91bmRhcmllc1xuXG4tIFNvdXJjZSBhdXRob3JpemF0aW9uIGNv
bWVzIGZyb20gaHVtYW5zIG9yIGV4dGVybmFsIGdvdmVybmFuY2U7IEFDTVAgcmVjb3JkcyByYXRoZXIgdGhhbiBncmFudHMgaXQu
XG4tIFJldGFpbmVkIHNvdXJjZSBjb250ZW50IGlzIGltbXV0YWJsZSBleGNlcHQgZXh0ZXJuYWxseSBhdXRob3JpemVkIHBvbGlj
eSBkZWxldGlvbi4gQ29ycmVjdGlvbnMgYW5kIHJlcGxhY2VtZW50cyBwcmVzZXJ2ZSBsaW5rZWQgaGlzdG9yeS5cbi0gS25vd24g
cHJvdmVuYW5jZSBpcyByZWNvcmRlZDsgbWlzc2luZyBldmlkZW5jZSBhbmQgdW5jZXJ0YWludHkgcmVtYWluIHZpc2libGUuXG4t
IENvbmZpZGVuY2UsIHNjaGVtYSB2YWxpZGl0eSwgaW50ZWdyaXR5IGFuZCB3b3JrZmxvdyBzdWNjZXNzIGRvIG5vdCBjb25mZXIg
aHVtYW4gYXBwcm92YWwgb3IgdHJ1dGguXG4tIFBhY2thZ2luZyBvd25zIHBhY2thZ2Ugc2VtYW50aWNzOyBBdXRvbWF0aW9uIGNv
b3JkaW5hdGVzIHdpdGhvdXQgYnlwYXNzaW5nIGdhdGVzLlxuLSBNaWdyYXRpb24gYW5kIFJBRyBwYWNrYWdlcyBhcmUgaW5kZXBl
bmRlbnRseSByZXF1ZXN0ZWQuIFJBRy1zcGVjaWZpYyBjaHVua2luZywgZW1iZWRkaW5ncywgaW5kZXhpbmcgYW5kIHJldHJpZXZh
bCBhcmUgbm90IGVzdGFibGlzaGVkLlxuLSBBQ01QIGVuZHMgYXQgaW5zcGVjdGFibGUgY29uc3VtZXIgaGFuZG9mZi4gS0dJIGlu
ZGVwZW5kZW50bHkgZ292ZXJucyByZXByZXNlbnRhdGlvbnMgaXQgYWNjZXB0cy4gR0FDUCBnb3Zlcm5zIGRldmVsb3BtZW50IGhh
bmRvZmZzLCBub3QgQUNNUCBydW50aW1lLiBOYW1lZCBpbnRlZ3JhdGlvbnMgcmVxdWlyZSBzZXBhcmF0ZSBhcHByb3ZlZCBjb250
cmFjdHMuXG5cbiMjIEltcGxlbWVudGF0aW9uIGRpcmVjdGlvblxuXG5UaGUgYWNjZXB0ZWQgbWluaW11bSBpbmdlc3Rpb24gcGxh
biB0YXJnZXRzIGEgcmVhZC1vbmx5IEdpdCBjb21taXQtdHJlZSBhZGFwdGVyLCBTb3VyY2UgQXJ0aWZhY3QgcmVjb3JkcywgZGV0
YWNoZWQgaW50ZWdyaXR5IGFuZCB2YWxpZGF0aW9uIHJlcG9ydHMsIHByaXZhdGUgc3RvcmFnZSwgaWRlbXBvdGVuY3kgYW5kIHN5
bnRoZXRpYyBjb25mb3JtYW5jZSBmaXh0dXJlcy4gUHl0aG9uLCB1diwgYSBwaW5uZWQgRHJhZnQgMjAyMC0xMiB2YWxpZGF0b3Ig
YW5kIG9mZmxpbmUgdGFnIFVSSSBpZGVudGlmaWVycyB3ZXJlIHNlbGVjdGVkIGZvciBmdXR1cmUgaW1wbGVtZW50YXRpb24uIFRo
ZSBleGFjdCByZWFsLXBpbG90IGlucHV0IHNjb3BlIGFuZCBwcml2YXRlIG91dHB1dC9yZXRlbnRpb24gYm91bmRhcnkgcmVtYWlu
IHVucmVzb2x2ZWQuIE5vIGFjdHVhbCBLaW1iZXJzIEtyZWF0aW9ucyBpbmdlc3Rpb24gaXMgYXV0aG9yaXplZCBieSB0aGlzIGRv
Y3VtZW50LlxuXG4jIyBSZXBvc2l0b3J5IGd1aWRlXG5cbi0gW0RvY3VtZW50YXRpb24gaW5kZXhdKGRvY3MvUkVBRE1FLm1kKVxu
LSBbU3lzdGVtIGFyY2hpdGVjdHVyZV0oZG9jcy9hcmNoaXRlY3R1cmUvQUNNUF9TeXN0ZW1fQXJjaGl0ZWN0dXJlLm1kKVxuLSBb
VGVjaG5pY2FsIGFyY2hpdGVjdHVyZV0oZG9jcy9hcmNoaXRlY3R1cmUvQUNNUF9UZWNobmljYWxfQXJjaGl0ZWN0dXJlLm1kKVxu
LSBbUHJvdG9jb2xdKGRvY3Mvc3BlY2lmaWNhdGlvbnMvMDFfcHJvdG9jb2wubWQpXG4tIFtTaGFyZWQgZGF0YSBjb250cmFjdF0o
ZG9jcy9zcGVjaWZpY2F0aW9ucy9kYXRhX3NjaGVtYS5tZClcbi0gW1JvYWRtYXBdKGRvY3Mvc3BlY2lmaWNhdGlvbnMvMDhfcm9h
ZG1hcC5tZClcbi0gW0hpc3RvcmljYWwgZGVjaXNpb25zLCBhcHByb3ZhbHMgYW5kIHBsYW5zXShkb2NzL2hpc3RvcnkvUkVBRE1F
Lm1kKVxuLSBbUHJvamVjdCBzdGF0dXNdKFBST0pFQ1RfU1RBVFVTLm1kKVxuLSBgZXh0cmFjdGVkX2NoYXRzL2A6IHByZXNlcnZl
ZCBoaXN0b3JpY2FsIGNvbnZlcnNhdGlvbnMgYW5kIHJhdyBhcmNoaXZlcy5cbi0gYHNjcmlwdHMvYm9vdHN0cmFwX2FjbXBfZG9j
cy5weWA6IGRldGVybWluaXN0aWMgbWFuYWdlZC1kb2N1bWVudCBnZW5lcmF0b3IuXG4tIGBkb2NzL3NjaGVtYXMvYCwgcnVudGlt
ZSBzb3VyY2UgYW5kIHRlc3RzOiBmdXR1cmUgd29yaywgbm90IGVzdGFibGlzaGVkLlxuXG4jIyBDdXJyZW50IHN0YXR1c1xuXG5D
b25jZXB0dWFsIGFyY2hpdGVjdHVyZSBhbmQgZWlnaHQgb3JpZ2luYWwgQURScyBhcmUgaW50ZWdyYXRlZC4gQXBwcm92ZWQgc2No
ZW1hIGRlY2lzaW9ucyBhbmQgcHJvc2UsIGhpc3RvcmljYWwgZXZpZGVuY2UgYW5kIGltcGxlbWVudGF0aW9uIHBsYW5uaW5nIGhh
dmUgYmVlbiByZWNvdmVyZWQgYW5kIGFkb3B0ZWQuIE1hY2hpbmUgc2NoZW1hcywgc3Vic3lzdGVtLXNwZWNpZmljIGNvbnRyYWN0
cywgY29uZm9ybWFuY2UgZml4dHVyZXMgYW5kIHJ1bnRpbWUgaW1wbGVtZW50YXRpb24gcmVtYWluIGdhdGVkLiBWZXJzaW9uIDAu
MS4wIGlzIHVuY2hhbmdlZC5cblxuUnVuIGBweXRob24zIHNjcmlwdHMvYm9vdHN0cmFwX2FjbXBfZG9jcy5weSAtLWNoZWNrYCB0
byB2ZXJpZnkgbWFuYWdlZCBkb2N1bWVudGF0aW9uLiBUaGUgb3duZXItcmVwb3J0ZWQgcmVjb3ZlcnkgdmFsaWRhdGlvbiBtYXRj
aGVkIGFsbCAyMyBtYW5hZ2VkIGRvY3VtZW50cyB3aXRoIHplcm8gZHJpZnQgYW5kIHplcm8gd3JpdGVzIG9uIGJvdGggZ2VuZXJh
dGlvbiBwYXNzZXMuXG4ifQ==
"""


def _normalize_markdown(content: str) -> str:
    normalized = content.replace("\r\n", "\n").replace("\r", "\n")
    return normalized.rstrip("\n") + "\n"


def _load_documents() -> dict[str, bytes]:
    encoded = "".join(_DOCUMENT_ARCHIVE_B85.split()).encode("ascii")
    archive = zlib.decompress(base64.b85decode(encoded))
    documents = json.loads(archive.decode("utf-8"))
    documents["docs/README.md"] = _DOCS_INDEX
    # Recovered approved prose and repository adoption overrides, independent of outputs.
    documents.update(json.loads(base64.b64decode(_RECOVERY_ARCHIVE_B64).decode("utf-8")))
    # Current README presentation; historical recovery archive remains unchanged.
    documents["README.md"] = "# AI Chat Migration Protocol (ACMP)\n\nVersion: `0.1.0` — documentation-first, pre-implementation.\n\n## Mission\n\nACMP migrates knowledge, not conversations. It is a platform-independent knowledge preservation, migration and transformation protocol intended to make accumulated intellectual work portable across AI environments without losing evidence, authority, uncertainty or history.\n\nA conversation export preserves messages. ACMP aims to preserve decisions, requirements, procedures and other knowledge as inspectable records linked to immutable retained source content. It accepts any externally authorized knowledge-bearing source that an approved adapter can represent.\n\n## Why ACMP exists\n\nYears of AI-assisted research, software development and business planning can leave valuable intellectual work scattered across conversations, documents, repositories and generated artifacts. Exporting or summarizing those sources does not establish which decisions remain current, what evidence supports them, or which proposals were actually approved.\n\nACMP is intended to preserve intellectual continuity: the ability to inspect, correct, migrate and reuse accumulated knowledge independently of the platform on which it originated. Its local-first direction supports private knowledge collections and future retrieval-augmented generation (RAG) without requiring a particular AI provider, database or retrieval engine.\n\nIntended use cases include:\n\n- Migrating knowledge between AI accounts and providers.\n- Reconstructing project context, requirements, decisions and implementation history.\n- Preparing inspectable knowledge collections for local-first business AI and RAG.\n- Preserving historical evidence, conflicting interpretations and approval context.\n- Supporting future ongoing knowledge maintenance under human governance.\n\nThese are intended applications, not claims of implemented functionality. See the [Project Description](docs/ACMP_Project_Description.md) for broader motivation.\n\n## Architecture\n\nProtocol defines shared contracts; Roadmap defines sequencing. Neither is a runtime component.\n\n| Capability | Responsibility | Canonical record |\n| --- | --- | --- |\n| Ingestion | Acquire and preserve authorized sources | Source Artifact |\n| Extraction | Identify reviewable knowledge and exclusions | Knowledge Candidate |\n| Verification | Record evaluation, evidence and scoped human decisions | Verification Record |\n| Knowledge | Create or update eligible portable knowledge | Knowledge Object |\n| Reference | Durable identity, citations, lineage and history | Reference Record |\n| Automation | Coordinate workflows, gates and retries | Workflow Execution Record |\n| Packaging | Independently requested consumer outputs and manifests | Consumer Package |\n\nThe conceptual processing path is authorized source → Ingestion → Extraction → Verification → Knowledge → independently requested Packaging. Reference and Automation span the processing capabilities; this is a logical responsibility model, not a required deployment topology. There is no separate persistent Verified Knowledge record.\n\n## Shared data contract\n\nThe owner approved D01–D18 and the shared prose Data Schema Specification on 2026-08-10. The original specification is preserved byte-for-byte at [docs/specifications/data_schema.md](docs/specifications/data_schema.md); its historical draft header is interpreted by [ADR-0009](docs/architecture/decisions/ADR-0009-shared-data-schema-baseline.md). Repository adoption is recorded in ADR-0009 following the December 2026 recovery and owner-directed integration.\n\nThe contract defines UTF-8 JSON interchange, JSON Schema Draft 2020-12, canonical object kinds, shared envelopes and payloads, logical and exact-version identity, authority, structured absence, citation resolution, lifecycle, provenance, detached integrity bindings, compatibility, diagnostics and conformance evidence. It does not establish executable schemas or runtime functionality.\n\nKey shared design choices include:\n\n- Seven canonical serialized record kinds, with a Protocol-owned envelope and subsystem-owned payload.\n- UUIDv7 identifiers, separating stable logical identity from immutable exact-version identity.\n- Structured absence distinguishing unavailable, unknown, inapplicable and redacted information.\n- Exact-version citations, detached byte-integrity bindings and traceable lifecycle events.\n- Six independently reported validation layers: representation integrity, structural schema, profile/extension, object semantics, referential lineage and subsystem constraints.\n\nPassing a structural validator does not establish truth, human approval, migration eligibility or downstream acceptance.\n\n## Authority and boundaries\n\n- Source authorization comes from humans or external governance; ACMP records rather than grants it.\n- Retained source content is immutable except externally authorized policy deletion. Corrections and replacements preserve linked history.\n- Known provenance is recorded; missing evidence and uncertainty remain visible.\n- Confidence, schema validity, integrity and workflow success do not confer human approval or truth.\n- Packaging owns package semantics; Automation coordinates without bypassing gates.\n- Migration and RAG packages are independently requested. RAG-specific chunking, embeddings, indexing and retrieval are not established.\n- ACMP ends at inspectable consumer handoff. KGI independently governs representations it accepts. GACP governs development handoffs, not ACMP runtime. Named integrations require separate approved contracts.\n\n## Consumer outputs\n\nA Migration Package is intended to support knowledge continuity in another environment. A RAG Package is intended to supply selected knowledge and evidence to an approved retrieval consumer. Each has its own selection, manifest, eligibility and limitations; neither requires the other. Future RAG profiles must separately define chunking, embeddings, indexing, retrieval metadata and deletion behavior.\n\n## Implementation direction\n\nThe accepted minimum ingestion plan targets a read-only Git commit-tree adapter, Source Artifact records, detached integrity and validation reports, private storage, idempotency and synthetic conformance fixtures. Python, uv, a pinned Draft 2020-12 validator and offline tag URI identifiers were selected for future implementation. The exact real-pilot input scope and private output/retention boundary remain unresolved. No actual Kimbers Kreations ingestion is authorized by this document.\n\nThe next bounded development sequence is to:\n\n1. Define the Source Artifact/Ingestion payload contract and Git repository source adapter contract.\n2. Finalize the offline schema identifier and catalog convention.\n3. Develop and review the minimum shared machine schemas and synthetic conformance fixtures.\n4. Implement and validate the read-only Git ingestion runner and private store.\n5. Separately authorize the real pilot inputs, destination and retention rules before ingestion.\n\nThe historical Kimbers Kreations plan recommends three pinned Markdown files, not repository-wide ingestion. The first milestone stops at validated Source Artifacts, before Extraction or RAG.\n\n## Repository guide\n\n- [Project Description](docs/ACMP_Project_Description.md)\n- [Documentation index](docs/README.md)\n- [System architecture](docs/architecture/ACMP_System_Architecture.md)\n- [Technical architecture](docs/architecture/ACMP_Technical_Architecture.md)\n- [Protocol](docs/specifications/01_protocol.md)\n- [Shared data contract](docs/specifications/data_schema.md)\n- [Roadmap](docs/specifications/08_roadmap.md)\n- [Historical decisions, approvals and plans](docs/history/README.md)\n- [Project status](PROJECT_STATUS.md)\n- `extracted_chats/`: preserved historical conversations and raw archives.\n- `scripts/bootstrap_acmp_docs.py`: deterministic managed-document generator.\n- `docs/schemas/`, runtime source and tests: future work, not established.\n\n## Current status\n\nConceptual architecture and all nine accepted ADRs are integrated. Approved schema decisions and prose, historical evidence and implementation planning have been recovered and adopted. Machine schemas, subsystem-specific contracts, conformance fixtures and runtime implementation remain gated. Version 0.1.0 is unchanged.\n\nRun `python3 scripts/bootstrap_acmp_docs.py --check` to verify managed documentation. The owner-reported recovery and final adoption validation matched all 23 managed documents with zero drift and zero writes. Recheck after subsequent documentation changes.\n"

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
