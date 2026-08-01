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
c-rlKYjYb{lI35iu)pj$09bb0?pY~fBiNR@o6&7sA-Q`#EH~sLP$X*%R$;0D%AD=}@0;(;d+QbmQucbb!xJ%{5eQV>XFg7z%>3UU
y?J%^@|#zy+s#MMKl->jJFmXJsrS`4?e$Ra+rFz_5B<Jh_uGr^qWgO@jPTj>>W62m&sNWVz|TJZ7`{B>$M~<aufKU+wPRIRKX(25
ZL_&<s#|+j-EFG<P<P{1Kiu+1<NdgAZddkO{&F+=?-y0q@2hp+-ND=GM<adxd|%b;b+g-#RrAxn8M=DAy|3!S{-z(=|7<q?gym&Z
4{di{js0O*H{+t(4b9jLckmki=%Rz+G(%f&7x=KDUc*y|=B{nt*O%KS4rXZ9{jeD;7)^WCu6<%Rhua#4wQ1HZt_HjXKiv)e<^b=k
TKLPZf&X-S80OIY$Dx6lZ*XGc;kFs7UA_LXzJ_nUZ}&GB9S)+Qmv7tKb{{4VD}Kha+~3nX-md#ygMWETld(16v90@Cc<9y8-&XsZ
raHjH7gax8*PVO=|5eqy-4<p8@4M)(`#W6D4j#4Z;nVw7MSG)D$H(OF==QK~Ree{tTN?DfuiE_!_+MC&9^Q|82s_*DvtPoiZ|ff$
*@tSqt=rpCzk{>BYy5EN0AQzSOFCH9-C++)ot`TA;Es<f|9`eo7ai<udj|`*;Qgxd?cz;Xj?K1N$EmIOl*1u{5g%Y_hJD?_^R{i*
zz<+(xA1Q`7VtEfzpPl-z}t0Fa1`zuUe?RzzQ?<O3#m(X0bg$6c&r=U<(JLaUgHgHyLG$UHY0xi*{b^Flh<;7b=lh6+ru6na=-fI
lj`e!7<lj_&1q<MTR2O%aPr1#Jv4CA;Y@WuHk*sCs;YX}w^wxFVP?8)FK}%4)uyM78=Cj988}ItG#pypEnJ&!599qDN5w*;$**n;
UmD;IO?A_b`+kr?hWiX-z@s+O($S!JUtd(?emJc6hoRXliuVy^4X&cgnEvwLaq@I*euty_Gw$;!W4Dt<gMe$)<Hg_TrPsSW!a2je
ZaX|vG$MX`b$Qt9s>pHP;l9>ec-<HHx>rBJM4C$Xl5g)QQ@(=RgvYh{X}vwjvAdOXB`1l_A-&N~+5TRRS7ky0-u5NF?JrHUt1kOP
w*d*)pd`d=-0tyxujwq~qc_bJJbW}+vy@|AjquoR->%0O^hQ|^T!q{E9=;B@t?h72{aL&Ka-;DI!g`M3NiednaAa?I#BlWXxQ5Fh
|8Q_Ds`!BFutpS4RlTWqaA08byPihX)wi%ic#3q7Nx`UMs`R<*dlH>J3~+3AH66vUJHN+K{Ruy8Z{afGb&wO&$=6sKv-Fn@L;Z57
@g3uOXm>1JXjGe_zJeF6Z(yDxJnShQ3nILq{CC~I4O{?N#6vsY$S%@Ff78I3Y4K`QFMF0F_`Ej<Skc?2`nulLm+iLQw=4o|=Jch$
-rUwZx<ca)q*<br27mH~pUii1;74C{Fk;vSI)I=kc72CZVigycj}8oYNM>d$#piWB!1Y~@hf7xIuw8d>B5Qh>4pGJTh{_K{8oU$7
cy+)FUcK*!A8A3phx;t!tJXU8`*_N6uIC--N>*R5?D8(EzXxd#8}%0#MQ@s`X22`C2<MzP&QABLdaE;7>S9(`ZL{6ru8(`POhnnV
s%YwMy9v(<3o4tA_x7e~2lzKW6ITzO6}M_E9E8`00R;&!NIS-z6q&c_*9SYr%d2)6_tgz3`>Ma9zmo>q$wtEP>tTHZQk=x;LRUS#
3otiWRG1a)?p1qz801qF+aNDsn^A0cGWC5A)<Jj8^EL_0llkF?A5d+g_Fs>mR`x$<$sp2ISmfGR#weEv7HwFEM^%3;O~EWWn#rg6
mnUW$&J+(d%4+%v?laBy)AX0yeqC>6ndKXFW=9aFyfUz2WA>vCc4llq>F(1dg_n>#vG2c(n^|2qT@!3(S%+{0aOq*BzUZHZm(s@T
5J9Qy83=ns8>E+w&1ksY@q|>DH5fr~_wl&tQA0J13LsnZnr)ej?q$8N!5qcys@|r;h!$f{LT20S-Ns4geGYQ`C;ZE@`k(1vP<{OL
zy2GYCUaT-g}(TfB~Cn9^2IoxPjOY=@ps?F@7i;|Z`L;*jCXt5qwMSDr>O*$-=`=2(`TQ((_OJ&m_(cT$>;A{{f7O<Mc>Sie)rBz
8~arhk~6>i;$6Hc_Dhqe)i?d7nVZ~~@614ZcZ=V%-@D|U`RP~hYWs@)%0&0fkADAd&~Nx}Sn16C;$Pnl{CD3k)dA&S>`X=2RN`eZ
!IdA;kK@5v+SmR?j{nyOu+_ned<l-iw%_4-uinCuKaisT<dfn{{A%jWT~+7P8|k_l^iz!zhiwtPiuWLt;5dOH0_F%j<C9N<kFPGi
IX0+Kf&dan0X&&?jaFONyZIx3gT=b&hQqcYZ?_##aaZe`8V+#<A{U+*BnuB)CkE2tqs2#$y2A`#pyVsa16gff*|X?iqG(n_uPg#_
xb*D1bah~yXDU3;UcMQ{T%yHV%huYSud46kjNOX1O{j2}2!<d4gEtH%IC+rp)OsR%o1eg>H2XoO9&861wRy*ng-R-gMbP~2(OP7`
b7TI^;wVhQhrzW#s^2fVlR=TE07SSR6N7kaY9F<zgRNYZO=Z?r=#ujzz;DQGX7)(kU`Cg(Yi|#?)h+m>csCanF6JI#3G^+t?NzhB
UvHa5xJnCpDNKaTVK$JCSlv7-nF|ccuoJzdZiO%0g=(AB^fIITO>U5*9e#Tl_i8{P;-hQeCO^!IEOv33FYm!FgF_A13c)u!ffJW(
P@rP!<+Y8Q%ejMeU;V+n1pLlF;-CHjn?J&~jjes~dT4L!;XVoga36PI;rs)Cyj(7;<iGf#scHC-FaOM?nxKu2p9pZW5FZV924p!1
Np>qDRD|D%2q3&wV7@Z}Zg^O33DCR<b&Pj&4G%&`rEzc!2ePf<L<b98AX<SQ9j7qYngn=|5Q+i8TirPLT3^Ovi}nU>15LOA*XbZP
(@;5=D*^sse+03Ug+r|_OnCc-j&7z+6GxQ1SYAsb@}a^J;gg2A-j2rXfBcTFuArx&3a;C9DXaH4?N;}dkrq+Wgd*_@39yr{5I>m*
W9AKf<Gc4TF>n&_JuDQ!{TxOVsAIpq<E_-gun++t5+))@g0+!3J2YGV{!P21W$_orH3{esEQ(`4CNWSL*f}5}hf|(lNw|`i_q&=!
<+bj`zrnAsw*7lJRL%N8uNlJI9btk4PUtIRDkD4>Ck@Ayz~UY~zDHr{pu{?ms3SuaaXY@&@4uEg{DV;RSqPwdBm!{JU4m6dIAY~O
I&=La%p}4G5igUOC>jyx2M1m^Vu$w^o`pNe_O+Um{;1ckt=`1_Pn`2t#{?I_T(~6of9@_i7ktbAVTf}OYMEG?{60u1ctAl|jG6Sw
gwv-kjq*n)_Z%Kxxc6g8a^%nPLBT`pzE9*q{xd(jxH2<`Ge2y!6MhrN14dwQ+mqW*!q4w};fmj{$ef)4ZikZIhO<ZlBdBb-rx6zz
$n^)q-q2J#cl+w%@cFaP*1XOzIa?z7+-x3#zThFjt}kwl*~C#N6a;;JiK53})_ons{aIHK(YzkHgs&%i`T{0>d`b)fU$PhD_l!gW
NT=<+8J&C&Bu3+tIg5cW-u&{-QJsp*Z})6<G_HdHYzXX>gE}j4Gq(*JSZi=kMjAFK+6|n_x(j9u$Ql<1aKRb!lV~6xJ_*R}$vLFw
Y~<m~1|dQ-ZozA42C!f74qV=|6C+_oGwL;vTX*-5^iWp$vOYH4Sxusy>`&kmcyu26v*3}3ci>s3=FLcB!&u;73(3gwc%9mIQ5Og6
R1DZx_4)?h0jC;nGut<2&#FZqj72^Kw9YN={jPCL)?d`W@5T=`GAQ!-<M@!R;V;E|NFW|A89@{1<X&`faxp@Rre@vYPK;n;i7cf9
U&&e~Az=)(-p8PD9uqdJcadShYI<IDskC`8AbcKNcy`bg+=MC8slUPn3zK?(({z4x;C9~@V#;<-OsR<Q5D8EIs{O4UT|CpF_b;vr
5kQKSHZ?hvh&AY>Mx+odD9F}rf+ZC+j#^O*jAE^~{YVJD2H4<fus!5<Bpxbw3!DDx3KRl}X1N{x6^PJW9j>zIBi`hh@S~gy!&;K~
qg$VqO%Dba_nagEZT3=!uMpL(`SfS1y6NN!jU%x_Ckj1P{VONYfH=jQe)cCfObuM%_oAT-i?XZR!8jg{M8Wt{zm|?ZUE`LBDuT7_
g32kL|F8rBaj-4+1q)}NP9R?rbiI>fkGGA*-%<m;X!G9GcWn=6ha==;ft9idpx1tYzbGZbZU^B*6OIO~J<DrW!o2?V6=)1SX|#Ob
<{@K?z)Ey^i57`NJ;9?xdkNvL4NQ1*5M?NaHz-gz`iGG{ye%FETMA;a)E4h92dK+?dv2(W5Ii1b7@(7mAOvERQG+A3!}TYtHq+4y
_KZkxyLz70;KYC6F)`UA*dmL>5Ghb`@F)c!0Z+bKDZ+GclV80{W}L82P{>gfKG8b<LV`Ys*4D4V3lppOW|ONb$<SiEccKo_Hi#n<
)O+hp3VKKuw`WOPJA1^eR_0~QiEcfFCb5g*ZDvq>J@IAhBc3n5M>IK@Socwu(+ayhpUC{grAWDEzh6~v8N-|sB!nl!AqCi^b+c*g
q~|a-JnLUqvwRBSQotK_{a9}wWK+m_JkF@t(#|9RFpv4AJAYZAZnb)3n6B`Hhk|s4pPUe)EBxxz0A1myr-kPVKYS=SSNO@%&|KmB
M+0-y?-#;y#b9=f&*}gB>DkLS%V*D?eZEu`7S!hwj>=M@B6{|GKx#G;>@lfwZ25t()ZTt1!r^{C5JhU)X<l@m*z5>0M&u6u&Y4mq
4$zWJA$WRuzwNIPFhG0O6gJ7VD#WQ!N66juus+?+xAsD_TEc}zBq9mW2t|p-YYDk{&Ue-{t1w}vtR#69ML|@_%a@Dnqa|UR;YX*?
i>i~@MJTO;LKq$(H?1CwM}d&t_V=WRX4qS2)$Zng#FKN;W!uW|(CsB!&T(ah*Rf~U)gl&5TvAbtHhvO8AvtYYGn)kCk-Qxx-*%2;
_HeumMh=!;k8c9=RV~>HW6gw-N%+j2f`<ZW$N6jIgwNo&ZiVj<b6Fp@HQbda;>A1zTD+hugUXc?Fo_YvApZ!44nDJ{jbTMhu4PA2
WnNml9tc}-bQurCWeC9G2B1~QMm3=|;aAEcAPS~g#l+ZCM`oS_q*Q`DwwMCff(df?PT~`Sw^jd8Kj?lEpu>Mo0%O(r6sA@idItt+
w2))`&G_uyMlgkl?qm_95bQ$9gpv1vSMhrSzc`ESr69Mxc^Ws<P)+sfSlp~Kbvr&PgqF=o!&BiS#g+_3-OPr?UeGD6-OhagT8(j_
X>6)`IYGn=IMw2`@E5=2NGvLv>$<%3#B0KN4|@g}Rex&q3(g2g7<dD}U>aE>Zd=K8XAK;K!j81qlpJyyQ(PsSmy7O?EnI&KR>30n
C;~77?ExeHxyv9DDjQsMyuAB92zw(8p`||;zM7(%xrOsx3BE+DLY5qra<~+%avZvpgZFD8nCJT$=rY2x#G{r8q?)t{V8UY%#Ng0@
pqZ~e7{JUkkRAXqqsx41c8fa2FW8de1CfEC(=?YnuVoS$d1Da<74J_7kDS5h3QFKK0xALDWOx$Z+X+5i=b@4iDG7lRc!%R79xg%C
dL~j)4wvu>G87v@mW$4e8h90H8NP<^QS*jii40?086(`B0^0zbAjPPR{cBeIJw-jj;P7&94&*UEkldBw0(p{G1^4uZO@&UvP&iFp
oRD!-1h$Q6FoCw|l1~JwCz|BxDvH-4dB~vS_`v<m&>yaE3Sh<};>sWg8Cec+sEOo&mPQyn#a0azuO^syZ$KrU$P9BPL(?^bF)Q})
3k<SxQ0ILY;T{yE_;C*U96@{%7R1Z;ilnNmGJMh~b|DW^6%}jq?LF#u!m8m@1GzsXe4A#=3iUwPWTYpaG58u(;X33kvZ5)0wwDb!
og2k&qn}ab;Y09KAIET{D^`aTAbrakkFyC4=Rct-T5maHE6}p$A!qU5U`vjn%wYfsI0|2`L2IK-f<q=9pXZH%(z?*!`?Y7t3q8hL
CK{uruPL4P+rHY?;EMBU1`&jy_yVjtm<k%_iwd^>0H3@!a|x+m&4Oe+oIg5T>WY94lmo;ni_ZGS-)zWuJG#w70b%qdB5-oi{WauT
m?dCZsD>G<phrLiCcp1D_i}tF$EMc%2CGQ2I&*_bRXJE#Z_oi9t3Q#%xaj`ST=heQGp`cw>au}lU@+pd6(bN0x^O6rb5F}*QZ@)K
gTb<SL121d6QE)~9S`*=zdV|dQIO5Byb4;c!SHxNm^qvL7V*;27;H{Rcp~TtK4*)HrWD-filo9M*zKq~r<Tk+gJgYZ?29(eQbQ^@
m{-WFLlfi&X5+Id`sok&yAb7O4tdUt&rx7aB~i$?m@)ETe#m2i;zt6Pk3&UeP1B=W05^ZX<fU5<`pqReGDjfI$s;~nI`4mJ3AqMu
%9oy}sXWU+(&haI)WNnMBJKLEK0%q&41Yeyd|bh9`Exis4SxFhv(LX;!bE=enS8F>P3jE45uR@2<BMllUjU?t`KE001np9D*BxXB
w`%esDns`dl%jtmz#5G2kk7TM{(!=REJ056&m_|&iyq6_%F-S^6APsBVY}hDBgMcobdI=WpxhCYBC1z?*hn}_k}$^lsu9}K_i1(q
2pv#BO|uDcumB!kHv9KY(<M@Sk>@lnvh=;hT&|(mste7b^Q=Qokt^mGQhGd}1KZ5QNaU<iUgWKu!=Z3eINTqj1%k@)28>w<3H~0k
W^})VP{da3l+CW%RaF6-$#@*fNsQ=rp!c$&aC)0K;Ne7s)4*A#sUoeuk@OABhE$7SA!FcWbtl50AQ8)82yI%{d6e5?=LFoCeM`(Y
y=pD%LZg*h_R~f8_g8P;o`3hP<be{&?#s{C_}^#G_`k`J<r~jF2R%k#{UZ6Q%ckO!GO;P&Ngtt_gtJLCP1KV<J(JUOG?PS2qe!yl
F!BNXo<rCH7LNxC%ncSILjX$U<V+%^FAL{41TFBwkMR&V$)8dU?x@ZK7`a>G&}<}HO{OGsIo4!=WXVp3MWbOil0}U2g8V!<x#&To
t%VA8s3I~nNuUjwt_+*;{*Tf3!`nv*&`BI;BDla*X4?d(c4V!VV$c$K!4Ggwyju!}fSE2sd)FxBI35w&JO~VIQ|MWoAGEN%NB}-r
E-<Y$@t28dep6#KYTKkT2Xly3hAk8OLu7K8xo~>a$hRwq%Lu1!(=5S>6pQ9O*CA-1@?J?ai?6K8i_skBcHmWJO3Rq=Z`k4++7TBO
9zR?+^t4yEJLE{D?_`s_kJ&zCuLjdO1ibW&d<!Q$3CI(&0dsXwW0Yio;Hv}=#oZQ_YG>!}o?LVj*QMZ*kf(wg<kP?W={zYkk&x>j
Wle$+_vD0Q{q4ya#_)p^Ow!Y=y;Gv$(eV5H`7Gi2uL`vOTz1~uq}q*mczR-&BodoV6`|M=cQFc50)RMhKVu=X6;xNFkgfE7nBwFV
AaLRP_Z)|HW)xav%O-@6rHD){|3VUn5WXcd+X4@36=C((NZuPYMsLBg!@@uTEr)y1S6P%cI%q7C1k7Md<zB<bL|xT&nd7R`Z4kZ`
Mn#-G?Y45sBV?pTAT}YZYpI5e8t5RUJ(8}dm&4gJI2x)a*-%5hDNL#8hkeOj`~d2G3N8Qt&b<FsOKP3(lL}ceilVWD=?1?jvZkvn
RDn1ktAALZh)RSkq%6OPO?%jhj=s%tGR>4+v0&)-28_}r-e?rGHp@bCxNL77?O{li&JT$J3)Fy-f7nYLEM+?y<^>Za17V}ZHe87K
lw*0QH11~JgGJrSSp#|SEim{mx}PKJR(a6vqI-JYz+CX{p}c`<VI#!JIW&5oBJ$?tV#4yAO}jkCgw4e~$Rk*-W(=F=Mm8FjQ}(Nz
f)GJldbDgQks%knOl?(ZG8cKOLdZ$%S@7jp9;%#(QJbY|^6I+YjVY_vYm><(i{T(xLaCz0CVKt8zLzQJ_L{?y92S%iZFj&av3iYJ
A}X?21mXnv)P_?aDGv0mKj%4QSvadqB+V$k^p;d0T2SNaim~jJYg%HLK80ZVG>++$X{H~>G<_7=G$oFn$Q?~V)dz7^b23t9rJ0uJ
sO%KjaN)}U{13SW-?$0>L-oFnp-|>b!LDP)r=)zP!_%Z$r3whTI4a3WyfvG&>Lnp2;;c!^0~P&}hj9d+$Ei93M8^nsiT)ypBQmx$
cBvPa^~mZ}hv0Wh$%YnoCiwzFVO)k#T<RA5?zt8tDOI#fvsr!~=fF-z%D~hMxX?J9$l{#Dchm_;tJIKr8{|b~sL%3Qu@ug<j!2-x
Fx3PfP3Ws2IUajkCxP+|(=iRulR1^wc@%kQc~7w};zjp14Os;QP}~Jt9+AZG!Chiec$WNz>Xm}e4QdSW7mQ|4Ij;A_7aSXlPfdbI
BxrZ_K=cUJiRP&sJP$sHAW$J}OXj|F0Q9cRC(X^~Qpd+k)6kBTLHMvlv|ppzW2wv|nFaQwX&soW9$nxUkFECjbQZAZunF@Qxfze9
{vNNP^K;gM$jd>NiF8v7Q-$WHt*?jrmL)0JnH?qPV|@wC5)zt%Ehn5TJ1nE1UTnwA)iGLD@tUxEnIQ>?0OvA=<812Nxk8|lvPtd}
KQhX({P~hbuST0)3US5!v{SVLy@8i-oSOQ_M(o!fH8mQvh7pT^^Q);~h}!;p5pI48Se7sx+uUIQT#;BeIEjg4<&^T>Tt-rJ60-?p
Il5Gero-Z<5^ZGu%r9nXX6ZgBXZ(an^%GKfP6>wpDwyhT#^MJXi(f3`H6>HgnO9ETOKrt3o~KNAe6@QQZ}nF{pQ%`?L9!@Tq*-Kx
u>vr;nfN!7rw{PlYmD3NZx~J9Gs47Tu4V?F*H>Znr{E$Sp4-dznjB)Tf#O{FP%SP=$FUOhh+pq}(Z^V2{%DC6v$wd=FA4Y<3eNO0
7H|Nuc}@N(aV$ZgC8FAc<%nXnRHSdqN#C=Pe5Vw15k<l{$;_&sP>lx0NP}KgA5?tCtBl1$L9qhOt3rjaV*Qy=!A4Hh>Y=mKW_4%o
^ox9y4&4@6Ks5*bLaitv9GF~*+YuI1R%q4;Nmeci66VX4;3@09*@2XBPKpyXC{+%?`&dXjUWSw!&MuKS1}r7GA4HFyq^c;RBCN7S
IjRc8+nAJxV{)Rbi5F5@#-0Fn971{x+gTV|BARh`C7-(~atjYbV+4&QeD%cPT4qI$r<JZfb)bb?#+4`P`SXr%nJK`ew^`1Gn=3kZ
8qfC$i_Q#j_hdTc{Q8pPh?4_hCDN<1SsZi4<$Sms_lub~zkyr7*((p&D_<^itYp?o`SSTR8Q~YOO+uR36vq)VzSjQ|BGKB-kklw~
ZojwKKp~1Y0dWKQkLJCNTI@n|%`gyyFCm@xP145++5Q~r8ohRna1y~>pbvD=9@??UZQ72&6}~}FL_fiY^_SxszY-Et_C#XSTn2Re
9nSBs7<iJUI*tb6V#r~7Vui_-WNqkVk7i|5$CENFw<MGfs-93eXsW%>s_X<Q%}8{dgcYw2+pBiFB{pH4KdfnwK^;O5VwMQgfhcoL
KX0i2&1k7Aldx~dYFt}K9DH(;ts1tp#L>z?Gg`v{VMNAlmGz%0l_T;tRFasWG%vg!V5%MoM~4!=k%Sg)i9%V%u)cn&OF2kpFqLpc
h9R_a;}XP?<%M&cYV=eM2e9PU@<Ps4eV_tDrmAsTn_o~<KNX00ijw`M(Tm@-@&{|>uatv^_(9;~g(gz#oQL+6@zC&{=YhnRXPf;z
dRj~8mgNccUzqf*8m-XFEYS>H8_W-c?L`#&SQkUH?f05;2_m=IUV&yEQ)Ma4AI=}8WVw-}O@ZbQ@0B#N(1<O`X0z8FxYBm>Q;o8N
<WcZ<u~7h~OKxgzV`S|kO9k8~j{kqDLZIYIeUTOel|}w#tIU1d%i*z{IZgzeYkLM3MYFxPUL4qT@dmLbWUt7sy6~P_2TH5#&~J4{
m<gJhUXK}%B6!<`ZKrX`6xP8bhKCT}E}7?{S_Lv^b}jY%qdFyU<CdBkT^@@upem!GTv@EsY6jMwmBbI6@T3Kub)WO3AkSNj!iNkW
H2kKw+`FB0p^BWEDpofg@1h|fIP!25Q--;oAJ6mT!pze?Ofg>KG)Un=(avz@k2PxeXW+2>7mZ^4W(Rz*9WbA~7&ZUzpI60f$e&Nw
pXt4VZKB&fwkX7}7y_gNxeOTBa;^;GRP)E$|BTqh%7`(MLRS|{E%NYCakHg=(apUPna61|F?oK%jE+rB4RS<oYs4^*6k?3YjB~lt
`@X;EC>tpzEQTbcJTv>IZ`V!M0+<$8fPjlG<Rlk*BPTY6q2M{iB_fhXv$6>K$fktm6wenl`K}j==tK1_`E^9XIIYfQLW;=?T~?Z2
ebGIbUrojBD2dWHxr+5r>d_JaHn_fMoaFHA)NXh=bLc=mp>pGbw4(pA<a23JsUsu@cQ$dpfSFT{`xxROvd9mo%Hyj%Gd@}%#_X6$
bdT%~tu>b!K>~mq;~d%2Os6oT<AjEb9{uuq;?f3WpXSu#`;u*^SAhA5{FtSNel)&yBz68bGV2H8{r^k|#&0x=U*7OJdUd>Rta*FM
eLTILq5VE-WjHAw`~8hG<|qMLv?R7KdQbY%ozu6I;*;exU@=}UI_fitJf?{Xvcv%K(nEK|P*;v8@TT83315%`;w8TALaGlQ>)VI$
2U<-J&>eq~Cex8F$-VWwKy8S~Psp6Kbw}8g)tNsE`|gFpU_wBsW5%`7OsBjv#Ug5R5QRY}v34!%nwD`z;NZH0gF)~U);chaPN2?n
Gsx4NJG8Kmb<i^)-b#3CX5PIf%}DCnTnW#hp<nP23j7Tm#;#DlljHBCGW`t5V+wqd=hkbnc~px#i8vf7(aFT0P-Qcp3hxdM;KwIb
?Ua_0SpiOb-sZFloH2)o8(BVFkyG9}TagoApHN1HtdVSt-!*w$9;wBrV0>>bt`|yIr8#@V_M{-5$L><btHz#Ape{YOe-;U5EKxDs
&b6O9N&~7g7LeD5JdFnQjWDj|_J3n}r5D}5VR~>ttm+sXTSz;eGL@U<pLQz{sgR#A@%ZS6Kf<ojz7`NNLI_23sa~V+1}ZqI$)jaH
=@&7_jFVt_5LSOoL<)Ub{28oxu!v!4Lf#Sp0W+y7m%`VcisI2@W-9ddl;UdCnMny^`mI;`RVZNJb1RKJRV}GSWG9z)`EQ-uQ*CEI
nN<9wY-RguOc{{#uF1wi9Bin@>_Nf<l-`R@-;v^=SU&(3s1Y}ei`Q#;Igz30SmuY?9RKrpbpC4F{{}s^U#s1kqy$SFQC47qJ+7yn
CrhcZxQV-=MV-uN5D)mC`Gs#o0x62%f7kMqX>9{(#iT}$A=xT9V}@o(lGU73DM)*2#`>|^r_4dc@q}!3HmQpl>$3$<f0fd|vkBC+
iy>z$J=mwEQ_nU;<0W`hCp0+xf43wTsj3<v3;`N7k7m;Ix0LB$sxK@OB=il_4C5^rI%uHbRZGRYEP>t$E-OLuY=wi0K#LY6RFU&M
_IM(eu_kAj4*?T_ztX7z-KK=5?S1TUoK(-pIL*M`7~k@jl;@FGH{`zc?EfICxlbyDidysb>=bQP<iv)V6+|-}jSi$G7EQZ9y)6Zl
TTko8;c&1N`5XJ_5qoK8>5(JlovF;E$-m63o@*vG-#se!V0vV^h;oq#8tr_gYR?O_@&;d&OIBN%fi`w{`Vyr1BWgXoi0!Hbg0Ht!
_eu(uU~er;txv}F)rXPHUzlOeZJSQzk!xZCH*LzYr<|LdI^1>ePzlWvYS1DOo5?T1H%=JP+|%i#PK0S$tw|p%Ijdre!*l<8v79c!
5KjrLS5*YFKYO;SPKyhi(A6r%DDcOAu~R%gRyOw}Jyd36mYsGi(=n!dP%h~cGaIv>CYh-6rY28Jc7&DrwrR=A2)+vZeWYeRXbgvt
2mv46d?3UOJU7a}V-B0w@vQF!Reut7gp2%BXokr4c`NI=<e*|AQOpjJYq^-TwHRYn<;>-Uzp4MKWL12bwK3O3A1vo-wRB!v`x)6Z
#)p^&sH9Payg=?WgO$l;adGCQPRV`_K@BPRG-iYuQ%Hecv1!m-rRwQ3yeJ2k#C5KcLPTky4iwsmCA!pnfhFhN>0nN0aKOB;WR`5S
(9+$3b{hIg5-0gcOUc=$auOQ}fsO}b8mELWPL5QZ7?gN0{%}0ha6GDz1rX*y?sQ!o<@V0<PlUO>w1AeF&m_8I)^A0HoA)=Hms09e
^bPyv_%9#y(@AR!&5FM0hz^t)W(spIoRk$1&Z5f^#-*J%nU5W*T1fUo5s%El+q4LU#sQOC8+F%NM!<S9$quA#@DWd8X|KXTnXuHd
Dsl<_YyN^t0P;etx0N(Qk+Nb741hn(M9X^`#5LkG=8S9Yh%5dCk|d32cBFFvOzH9Fj;YZXkuQd;d(l0vPwklvGS6xloj9kVB=_t5
upT<$nGpVrL9s2qGPXKWY(k&uYZk#MXSzrveZhc<otftL64CY$qM4N0@MgxL1Re?XGAhIZXMz>AqlY1~>q?EjQhzL5R}QO@s(zEV
B0IU*pj>puFXnKk1m6LL0A4s}=1!ZS(IT8*A(wZ(&*y_V5urCtfd3YSi^x8>OBpX`!+DILSt|4?*gREc1Cq5AKSeBs#YNsR#w(t^
W=B-9sh<(2B85)~xpqiCxz1vBq|744xU({CF?p%bUXJNV5<#MSWzR2k+e$hs-lvKw_VkIplJ}`1VcR_vZ*{;*flka}!g7arkkT@d
Dk4&-+?@ZsO8&SINyjzy6<W#w@Aoxv%oDr}6&7sIharDC<cH8?i~~^Lu5!geU)CZx2QJh+I(KeUer07!DTYFU0VyqedA|>=EXlN{
P(fTX^TWp*qSGnRhQQ(E=cN1^ICdM)^jd|{_`_IGk3tZ}Yp`b-l-S!+(pl{3cx_7;I+y?y9YBCAES|X^(#kGsP+x2!+0iYS4-6;4
r&1IcvkhJPEhg7ZprVD*Lna{tt;)^3L#~DHCjH6`SM!*ob3AFkm$&@1;y~b$({T-b_`<;}!W2hHC7GMy26rfe`oR{r=jvOdhkgB1
-@%n`(shuK4#*@<#oxA<NoOB5xNYV$miMcqnI<~yu?T+ARhO2+sjhb?z_VK{bs@pPQ7It+7)o+R4GP06y_7A8Qln5}dKlRN9MwGr
$2@AUwPb13Aum;%-EzcNE5u%NXyF{D;T5qYerIJE=us0~<Dx6qLMc`~L1}Cur&!E%TIianpIV>R&9tE&S^ap$1;)e^boPVF^qytk
4@<_15HFk^(R)EYy%L*pqSZ0ba13(|FtsLxFl0fOLeSnQFZEbWQJ)zo*K}$t>B@CQeLQuDvDdB<H?7r?!Qe?**8I_Vrp(c5tsK8~
J~f@iB|~m7eA!lwDtS%h>VcBTsbw~;i;SlzDU8g-v{>kv?HNm*LDi2PI2Kk~d1LHvOE)I%pwSu2u>Ss}YRghGS_dF$H*O<_7;H}!
Xo=WddrTP&fgeW>g$pikj;b~aapzbJMX7#E{S^hBN-}%W2tI64xGZiNX17S!t{kYOZ0%4)zG&^C7FBu4;g9S20HRoP<zu*z^4apG
W*GW`o&yUX0A=q9hMM=VMG^G4My0<%@L1H?Q#!`JDs_S8;@=NPc)c(U6@foro)I<*|Be!cRJMFit{wSq$`hh2g{#=(Bi$edT&n?o
OPLS6&v+||{d%wQFo#*m7%Ws4jk8rh5Idu9w^qR2RWITZ2bM^|{p1>X>NOVI$ufANN$z<9rq*l{Fj*=m%(PSV%2$e}R5=Z@WU7W~
vaL$fQQf`{(Si_^p1TzmN=%A}C&duR(F)9jU{ELV2&?qPg%Yhbx2tv7E(*vQ7jUBSUwC{^qyA%v$#W2<VEmpEE=sDAdTq>%xEAez
M_RuV0Nw51#OV283pj1N%|tv*3(XebqATZ*NRy+1-TX1BqIIH0oK@%2Z7*8F^)*V!eQ=mW`Q1vhFci*4Q4O(@gsbMU>wiCNu5X1>
9dK&zobIf{f|>1Q<Y$^im+VtEtP6h$4USGO=7#n)Rk5SOFXh5+VP+}%VGgvD@fO|@Big3p{8}d0+gO4Q7hxkZ!;5Ac+p~{s3_b2C
KB-z}746jzW5mtVzdS5yX1mrEpgsZZ{;+Q*f^nu?<1bpw?^h|9XZ}=R%AR!vI(3<_QBPznTcS##D*9tnXO3VBRTVFiB6+E^#i)=C
YL0w9Qw=Xfhb?<2s=n_i0VhFb_?~fhF&cZFr~cV{5JDkKe$O2iG#Z>2&Dm1_FCVy3%bYKZ@4AJ1zfr?wK{r~9BG)k=2zDFn4h#Bg
9zC4DzT+)2fz0{6aB%k06;PTXbq3GK4LCa<6pzi;LMctj3as+}>ldA*GbDb3O9^x4&~VIiJSN>cG<lPjik|d0-+6K3=x<4V#4+Lg
WGz0tl%t5l&~hs{Ue@2HV!xu^HVO2N?{R}ZDX8Qrz9Aaty++Ku2X~(h2HRj<Yr!U{As=-@Y}s1DXr<eE1?p>d^aIRJWw^W*PIgZp
cCIpY<Zf!29QsH{1!4M!!S3o*tUH_CqsgcxGdVR;%up_-%1rdN(Oe?8#;7J^sraYGTqzBCV&R6ut4?7fSG-ue%(IG<V&2Xl#Rj5}
qDTdkH#73GwR)`CTcU%w<(tt*o?`A!O0Q;Czl3~BOE3Y#$7wQQV)+KW98KTXhhaw@k2%2RBMR*%v~sc?iE--Rq`6S#vc6IpUa+Fb
-I$FxyTv=Xf{H(tty{mIlPhzSNE+?UV%pg8ip9KOhRg*-DiN!a;8A1u2eooQ6P|43_^-$-n74Fh44u_KjY;WAHHmfEQI*9k3F{~?
?`(P-ZEd(_l+)la^#V&7PO3!_UED-utoT7Ra52!7t@r1&G5R7)cak>VY?mcA=540v)A+Y`hszstf!7?m_vJ}BNlP`gfDA)Xb&jXc
kSo^qjV7fW$p=EkK@kfzA%b-jmH2pyz2N(F#8@C7ZYre^xRS3RJBjl+nUbWI&gQY!18mddLgf!w56CW3obxX+d-idrLo^wJs@F3u
w>%LYA(dcKpf`5jK_ACiZ*HE4BoNhPY4YGPAg7?#wScW(BcI5mXAjs7F`H!6`ZGs3=W~ibBY3*b4<6MAV_lY~`;fVV2*1*rEiinv
;^--uS5W+6R$f>YrN*wQnNT4W1w}Vb)VOs9gFR3p{0X&YgY{?5RY*^Mi$X9PUsn9}l&S)LW)>lUkyR2fA69&AmZb*Z2uM|+;5a6A
U3+k)kehP__W}z+6HyiCtkDm)@OcTsOmlCvMB`lO)_TBuAyG%FJmsMQEwWFX&FBVZ!J*8ka)Ulex|s9;i^UeCRz$EL31>$^nhO;~
!nH(rj#g-SWg53_c&Trg<~^s~!!XsH>M`UMqhEwCXSwIqv?&vPn|mTz+CZqg>=nKj!Z4)xwsm0wgXB6S8c({IRgY<6#+lomsCTTk
wWa`CynWwaH)s>lL#RBZrClOp!a@;p9<zQ@`RP>6o75A~tnQ@yRp8CZ%1W|bNPY}XDIGhkIaj?xW)QPA3qqjbzb4Azns7Nh7<3n1
YD%#AMuNr`S5w+p<|2oJUyE4(^*^a!IOVCUfhJJMA|p;2N;5IT(`Kk9Q&(6NUf2g#*(+w_If7NlK|}LJ4FN7Yeu^Dc*v?Zz+H>Yn
pojcFV-kibJf2FJaq&wk(ESdp8LnwR&30_49zh7&slLGA?1|w!w|9gx7nL}j!HX`hK#^E0Ct?|CN{U-FzLy_t(45=$SK~bxB|l{-
1)Ye4HgC-AzK7t82aT9QBjl56t$avgJ6vD<DXpXq={u9E3BLbJbPz8V{GjW{1&(6P5G`~uoj(E(DFIGX(WQ5fG>gaI&-Wph#}^i7
ZH{Kr)jRDb>17wF@LyJ)AzqR!V_wx&#G4<}@;t6RXGQ2CWuGFMF*x~TD9$-ws4J%ZwWlVT2|mntKMY-v^O0Om!4VK412?9mNN>5*
XK1}%6+5rb%$TNV%eATsO*-THWJ2vU8iE|-cmay-I<+(U_tvv^eV^{8QLA}fNm*{USsZ!ZLQgx!2FiRXkA6Of-r_6^EbGoS;F<DF
WVU9rB=}ES$}h@E_0ys-hR#&d^cN3PTFqn1Z;ORJ&f@JJ5@|?vZ8(XTIYwP5N+3BVS#x(`7)$ejBc;O4w6Owbp3?MZmzxoh9ZUFA
lAMDgg*)xdq!h(09gjm1)zF)+hU}c`by{~Jq)QQ(((*z)Z6!-hSvg;`0GQ=w-mEoKC>eu4jtl@rTqa9KndTE<2J6#nm?f$CWJPeM
?Q=Xox6nUFJGa=C3O6IaU0$EDz^zi*Y!~PJc+D`(t7|B0eb36v$*t&14Ml&ZWX-wA5X&FEge^sr-IK-*Y8H7IXOS_#0y^6d!LcFd
Dd1hMd>5gNTP!h9C@T<@O`&CYu}F%-TJwdfj~Ib5^EjA*{MiF0U$I=`lIkIcqKcDxm|l^QlP0~GWT+sCv=1t?XtZR5jXjexO`pO1
TxQc429hoVtnjp>fKYVi@-zv7Qua<P$4X$GSX;4r^75)3sIasZm;`No;GcLrf=jN^iCNmNrcJxl^|a!mFF#wp{OofJ>e3UE>KFx_
CA3BcTY&>AFVb$*1;bs{v3yq|ELJC;eQB+;Ov}Wv9a||0>5wl?dPl2M^`yhLOs!4vT0A#dNA;vKxaTWM;q9~ph;GNn$g1}u&Ql-e
YstBjWY<{Jng%C#YxWs-+hP^->PQiDgbyT0m(G{~nID^GN3!?f>gLsh#m$lD!y+NCXwK1GkbQJLWBu|J?xX%FKd`9aM{!MJT#k3V
99S$E0cffnfpFSL_pA*G6e?46L%eQFQr+~WgcZXMj8E?g&-O_$IJq`p28oAV;llD#e^HbQqp)5ZCNuzkazPk)UZ^!6`=TRBBWoAJ
bRsGCyQtna>w_0Rv|Qb=da*Vz*p47Rtn}Co9(82{)l2Gq6v8NESc#o()Gaa(PD<=;lQv0c1T+ITGc2`+2@R9_#5+Du_vfvY!KXyU
^iP}!bB*QUP?%6W4-FYtd&epcahjr+TK0r7z7mv_fn~{12*%97B#@9s)?*~$wDQDRJqXo>DA5O3W$$a$uPG25yxb`!tZnK-LM*RY
nlN{2Q>94}1nT;T7k#Fw(o3s`u&~}$41dc6&63wh@uXBj;=`H__VyrY<vV4%xh<C4nl!vp&!5Diesw427JmLm#+8yTjGBIBNe5|_
+bfC>Sal$41-dG=^gN}_WU0>}xzSmp!JU;ZIu`e98@C=c9usN=#l#J>@fl}Q_D49o#fp1+f=RIVTlPw*Ky7Q)1ieURN^ejGia7WC
q~i#e=hern88}~}`-OLYID7eKOf+Oxf@=&JHeL@aO2v7LIacEdrQ~gqJ{U74EuEEK7fi>i%o+_GB_RP&-jRy-F`}o|t`fBXUT}*U
A3s==(&fpy3hY;%1lJIoc7c^!5wj9cECM!{LOY*TQ>+GNvJ({@+v6f9TtpNhA7kKpk$VkGop+kJNJaYDH4eOfYANELv@w6&t51F3
H|G1QKfhEV6$-L_KzrRBCYZF>g*##PDuD+Nw#wCRhF-mtWhRDO9&V+p)BFB@=Zz&v_j-l4;~jvL$SxbQS!kEU$e2c=gi)qFas+VT
xB)#yFJqdOM;a@uWR_fKG<Xg*R#<8pkDex`q9I~-E{xJJH&60OazMsYNGTZUr&uPmh@n(2w`%o$;u#mKXXE)vDJw9hlCHw2?U-{3
oN2PJ(Yp?vxBbo1`W4>AH-4i%J-+k!_;gj&MpIP&j?zY~9|*Z!+0w~xZ9xKvWu<jX6}`(9RvjW%D>p1=p&PTyq7XY$9NF6_8?Qet
;hXX*j>Tg$GW7@=;u00Z&s^ap%mU^=o1|;yDIJI)H9#4s`Y1_B<96kf&d+&n#UdtFEHbtxnV-zLP-<H@n-DgMxWr^o#_s9z!l7up
y>fEWwpA&UQcqEza2nFI4r(A`L=vssq&YO9>6#9k#Q7w90}Y`4ek(P<%xNzXo(XLyFTqUcKNuR6o-L*3<M8kDXB=Ulh<`^uA0-=Q
eH#+H<S1!LGJ%{1K^aSfw!GE1FG7EAG$b!+_0o&DDzqub-a|>g9SifM33;UE`q}gx3U5V0AXLigc@-RQj=aoB@-#A4kQh@q-6c_G
oWxV;O$sza6-5c%Lfn}|)M&XK1<qlgv`U$N7&$Vk<QK9YSQEmV!der$X|ao&b_0{oQtZhojTE6WjqFIl<JFPY?{&<nR=!vu$7YPM
Qs4JECKhpAk6eb;49AK2e-vePwo`%W^r9-TZ`yrEs0!?$BpYa2sVrGbqi$`z4GZ~1Oy<mZSW%-6{o(pX>tD%L&?ruHTIkPBdnZOR
+dk7bWB#r(6FKG&hH^h(nxUZAhfy=wN_^t^JOFE2!Z=|?bpQ7)#^+ff=%|%;iF=;37c5j9|LFhxUk+qwum
"""

_DOCS_INDEX = """# ACMP Documentation

This index is generated by `scripts/bootstrap_acmp_docs.py` from the complete
authoritative documentation manifest. The generator owns only the paths shown
by `python3 scripts/bootstrap_acmp_docs.py --list`.

## Architecture

- [System Architecture](architecture/ACMP_System_Architecture.md)
- [Technical Architecture](architecture/ACMP_Technical_Architecture.md)

## Architecture Decisions

- [ADR-0001: Documentation-First Modular Repository Structure](architecture/decisions/ADR-0001-repository-structure.md)
- [ADR-0002: Source Preservation and Lineage](architecture/decisions/ADR-0002-source-preservation-and-lineage.md)
- [ADR-0003: System Domains and Runtime Boundaries](architecture/decisions/ADR-0003-system-domains-and-runtime-boundaries.md)
- [ADR-0004: Verification and Knowledge Semantics](architecture/decisions/ADR-0004-verification-and-knowledge-semantics.md)
- [ADR-0005: Consumer Package Semantics](architecture/decisions/ADR-0005-consumer-package-semantics.md)
- [ADR-0006: Source and Integration Independence](architecture/decisions/ADR-0006-source-and-integration-independence.md)
- [ADR-0007: Schema Readiness Gate](architecture/decisions/ADR-0007-schema-readiness-gate.md)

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
