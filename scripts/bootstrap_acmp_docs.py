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
    "docs/specifications/01_protocol.md",
    "docs/specifications/02_ingestion.md",
    "docs/specifications/03_extraction.md",
    "docs/specifications/04_verification.md",
    "docs/specifications/05_knowledge_model.md",
    "docs/specifications/06_automation.md",
    "docs/specifications/07_reference.md",
    "docs/specifications/08_roadmap.md",
)

# Compressed UTF-8 JSON keeps the recovered authoritative prose byte-stable and
# independent from the output files that this script verifies and regenerates.
_DOCUMENT_ARCHIVE_B85 = """
c-p01*^b=SnSK?*zDOcemE=9JuG*4pH)7d>+T*#H9>{F+R23r@S>e*H@_2wC&tT+go@6jjlP8&fKmQ?FZCMV2L|r5g&+;$dzw*D{d-?3*>GNlsL;2q4@4cU0TxL)9`H(%Yc3nPHZIiv|+MzAl`ntJpeh6I;zkQzl_-OON=FyM%+xzds%{~5%e_cFz{vxaTEYDsy?Oh$pUC0hLR^F7^(B)0PZMy^i)Svnx95(hW-yHh*{3>hOAuHPE7T!(|^>q8?&}YZ7JGOnmHx6x9HM`IcxQ66zdTl%GL+2*dw_{g?es$d(yU>U3He_vA?W!iPGniWFs=Quh;SEf;7_vji8yI~%)_z{_ifVhhhAXz76}{}(wdGjAONMSNhOrB!d-E|bUgt2;3?54N=DO*^&{g3!uh;pwJA`I{CwHL<a?c-MUVQZ@*)rY)*!>s02l&@t>?L_ojEAw#ae%71Z%cS1bWq&Mb~^+ZtgN=%su=45xAxH9+JaYjh6Vfy^Y6mghfPLDSB7oX1U&nr&<wpMzitk&9d+KxOR}4GY|6Yl(GD0r!2V_f(w=TVOdQ_4gEx0gDB+~&wfRl$Nva)(;|P>+R}FjkHw+ix0t}V&$VFEjhb#yB*oSOO$2&IFaNV@qcqSW9x<C#`*rE#GLlfNl_Z{<LpKZJLkSX1ix`j6Hp~aKDt->8mc7F7m>~hG;7WN8B`;fm5a6)T2XdG~W|HI?&ubX^?g>@DDQsEJF;aI~iWc%@uH`!mulE{S4g7=^1%bS)rIIFe{HJmA)L)qRnJ?_xKPYS36_h0GhY3QpR@_p45)v*pe{{F!xd+^|ea>`AB2SRdmn+FfF@05Y28`6bCUNtaKmSy>EUe&ZONE}rOv#+)l{s0sB5MRTxCrl*(P($dpwDzhW+U|s}e3DW%OsZ;-9v;)XBHON(d9msz$J^fgH59nhFqw~VGGF69BT)>nf=myC-hD9+?Salq#Dt2tzJPmx1X(W7Oqd+9n-R~QmIH5WfH051E5PsYx{vX7-y?}<0oHUvLIm!^H$}cya+mqkaNs~t$f3OFyu}@CDa@x|B{Rcy!PJF~tHKK`B1}BS>*f=j$4fdfqm6adl;Ic}JT08i6(4Y3=0`Y`-i<*#1G_?pL9^+@F=w(Sw#l1Q*29}>q<NGSw?G3O((jOWyD&tJ@Tt(;HXv=odw|a1<f{Vq2kE8=IF+ySeh+dSh^?u%ApUz=AL=7`V>i}#jbtlKCA>M-RZ$JhU_Eo59X?EXEP>IKHi6YZmI!5jhLd^99F}**z8V5ilk!4!09HX(q@i$PsyJ2LRiU?ul%c44BiXVAVa>u`Mk|16aZCDQ4+o)yJ+N9Sl~Z2^5d0Ogf>#3H?@5T+C82SB3C(Z4tvb+@`}Pn}G~jg-e=4{^*!o4Tvh7HVO;-tufHxd;%eLB$o&1X236yZ%kj`mnZ{gmy1#;an!NpCd#r*i=j{}e@N~ofLnAv|Wl1cPO*fu3x7}0i-$CNqBo?SP6SGb|FFPD~JY(pz~IKA0(3cUkYiu8?=l^%iD@M<5XPu6V#TAa68?#S-i?sX4r!aD;y)=wU4;AHwx0CT5XdM$cvdcQm6WK(IcVQO)gAG)XLq;*a}WTvg-?Q|k|FyFS*4Ku1l!h#(D{-}ThfpkwmNAMdk>3~B2rfmlhy7|!*i>JWs5`@Vcyt2;z<BD;CKkfhgBawoq!iPBVSA6d)e=mU7KhZefhhpEran)}(l-<5Onli9FpHkn$M<2Y>jk6~%34p@oGmm`us?s~`nP(=U&ph<et0=_nsUI9+o_X%$SDt$9$*4=76Eb*#aAM!qAcW5h^vNqzn6C&;*jS<g$xQgwVLpA8+wC^OOO);?%HLvu&t7$UcYMCh%R_!V^TeNDb$mU}`02~_qeqWE_}mN6D}@G2lwv~Wp+38gY_~R4!EYcse=>G3$pL`WZK&HLl03X3A4Wn_4<2}86VO%yB23u~A;Kw;rs_a3fI@KwnA%^C|5(T??<K+>G%_k6+V|}HeeiYy(Ey@KJ%$7S5RVFGh<K2MJW3`Lun5SJf!ey=ow8!zR)y%=smNgXr}7!4;3l<JzKU@5ve|aI?P~VNzkGH1CpIV*N2nFig};pz;VeM5Xz6r@3)VMzA5d5y;E}55b;BSgk{tLB06JJC;>_W7B%F%?(iUZ1-V+)&qoAr`hvC_qFx-XE;I1Q9d2jXJZ<1GRY~x!OWS`Jcq?t=O)_g`el^k%#gWaa|A<I^30QD*+nr-1^Riff>^<(al3q$Z6<}z0YC4wZ_a3Ks8_p&gDOy1QwfYuV5uW%+8mx3$qGw;_oAt%xhGoMXKv)H^Xxnfgl%?N$jQtwBBg{jF7e}F+w)9J^<kr?cZOXTg{8o;1>Jckj$!+q`vv7S!L{t0p?I4c1F)Ob9$-Eh_b2x5=GE==rdz!Ldu;<aW9+wV0hVPJTlK+L1LlE6R;wpICGVU(-!MqCj1^Uv|`>}L?wj!aMR1K6eq^dC4<<@shm<Fo7aI!pc+e>B|;KVB60*xYX4ckQ^_n_07pn_q#6UBIu%cn8>3q<P*s6TxJl?#MWVSBQmlA*LA5A?kX#<5CZ=ta=ix@P-=24O_#`2|$=jMPjc`5?Vf;FFIjTPXo>%iq|JF&#FYxNwe_S0XL)X+oHm&Dn4ml>|lt73K9Zrfs6!uQ#C~m_7czpVpXuKhF;7jGNDoEPTuu0z`2(^i8wnvU)twJ2{U2Bl;!UBRUO3ojr>jTO|ZI<e7X<ck#W!OkHF(+bRsl(!P(7zp}H+A&%BOldLx_?@cIqSPX_NdnSYhv0EeA$2JkyD_Yj=b8G$+Q!LhfsBg!Ec7ax(j5S+BexBfe**=^n4fzca^QS@+p{R_4DnF7LrNG{YcwBP<!6drL=V#2AxO-Ga~lF3*ah7Kp;+{hweSZ2CI(F;F|@B=;4<OkSPz#U-p+_-H}y-X;k>cpJ~^ir2hdOh)R^;0O(Vv43SKpGeb1#o@Bc?JMzW<@`VLIe;$EDyaC*_W_&iDi0~_({o%&;IqxKja_({6EyvDq;Th%ir<8|NLL)B%BC@#Sxr*h(j#!@#4b?tHsCfW9p@0;_KoV#+FlFnvL+w|HxDG|H3$t6L2!>ykfHK-5eru#%G^T)b5;wqSfkni{+$o7g?yt7Ax|_Rn852b2@_bO~pvtT{psI=J`{2V+!hJs9AsSt7Fes-*@T;ml_Y2;hbKZ;`c}{c5Lb_-+1jIJl4nPMH!`+4?*-!l9`V@uTkNVyIlhzu&S3~?YxDAJp{M|eq(p|-5wCHyNTRucphXmz`OQ&vs1<XzMn8o$rC8v;x5B%5hV7H)9uGd$cR(lAeU}sN6@_*n6VkO0kZ=}&uc}g>Qha%53LBq35ixfgRG}kEDt1@frQA;8PsRCVXzN?cVxp1huO}OerEPoy`x+3!_<LfRI6Aol5uYorN=uV#&H0P1~=nk#)yE=WO*@20&B$ib|BPm(bsJA^(rk&1yAAMTd-v6E~uDUyyIsC7*jL()_H>}K&&XWzVIRZs|Ju`JCn+Si@MIfBMhGc!FU&-uUr5i4%Y!qu0gM%A|wMr8KD<cJe<6cxo&cLWMW}Np16UtKXBZrhkrI6f}pP~PTUC>d;tXr@JHUfiTLTkNF|*~X75U6T~x{fBGIcz+$wHAjQbJcW1MpmDjFL@>2Z!pn8@ZD1u4GeiD+ip*?6hIkQu+5F0a*%VnzTv?)9aN63Af5E<gf_0%tr())EE|E5vh(5fXXt!lf2qW8eRELs47;I3R3t640<^0oGJ%lu`Er%ntXcDCR%(Ae7+r4{+ix2$pZrJpj_FY`0sL;LhX*LjS_hlNoJj*nG||O2wJQ-$qcK>|<5XC%8wghR1lnP-7$$GY*XR=sqV*$wYNw!zj4v&O{X4DY#?6jWmTbP$HxUCbl#UZ$KK%-Ml<S`k^QEfOt@2Jg_pVX4GL_I2z2l)O<&^Y%xyTMt@?mol)^bOA#oc0$OW`g2|}>6WWI2RMbHh1nWbG4Wc;U*L>`Q*rOshL4SviLf!*C!6MAj0nip~K7!RHqm@VDcM(yo%}*j>d0^nYc}-Ca#JoogC-L%c!al#P+K!$E`Iq`?NV&{BNE}3Uax;od8s=u~(Oc7l0*3dTfbqM)A$@<85g+RumI?f_xrMQF3Mx}T_r=)&HVS!+L1sNz9L-RlH0(@X{(M4
O9JhT&G0PGLz!5oiDTZ3_<CJ*D9HUj7qL3R24fug0uV1IO4aOQYc!!Ub7zk{3z>Ir#%#eh#fUHDdIjZ`^%u~TLw-v(~R$MUEwkDT
Hml_H=c?rl+_+(=sQ*a04tIFQ3fo$8&l?ETvC>5bxanqqm2h<FEfFhuvDDbCvF6>;1a##;m1L^of)kKlQ@yVxR*eDv~P;|6{D2NV
PxZ-1U&J!}YVpNf7>?(1lOQa^oL^hk>7!g@`;Md|I3y-`-G-TnacZr284D;I~Aq#{2mN>}5<FhEpdDrvV_*V2jFGtMII-m!;y{tM
00rxqdV|c(Y!%8i4iz_Sy3?$smq2s(>FxsC>M$vTE>SAuY9YBwtP${Cnd6Iy1x5uP0lbbWq%xnfTrH}*gxTviv8g*XTt0r?gf2!O
=vqMpSUX$~ssEbk&OBcIE>lt5(kr%opPq8UrO0X=4E{>sKEoyPv(FnS;9^i0Is^~D{QIpZkNJk~G&#*wD-I3J^!+|sd2nR3=M#(!
e4P0&mIW(hqWBDXu=n@r0je@OiK^3rk!^}F#`GI-0i4Qp|C{H49$mW4XQlgtBsnlkte?x)zFDVdzf$AhL_G)`sxXg$dNXJF)Q}8#
#bj~dar%00l@EOhQ49INIJwms4Mw*_{41kx;@^}g`-dez8fT$E{Ce}Rd!y%Lvdk9gtD$X?ZN!zPCA|M*+A0EGfQ^(Ud^5SYna!nX
$-l*sLex_pU>QD*Ra8`+>{2<p~(vsvng#!5%5uvKex@E66zzW#qtp)>Shm?q62B6sK=)Q3Y6fRnav_;uNYurE-J_uAeq0aITfeh;
Qgzvj<FfvtB)($F6!j)^?Zu6}OtvG@8R7rwpWftdTZ-T^AgiO*LCG|x{a@prSQ1y<sNj=59S;7S>9fY++PKMjI9*uz+wBmUqUdD(
liOt$m0!ri>0j!3<=t+Q;tk^AhlL)baP5KZ|F8Y&2n&Dd6F>P4L`+@1M_Gs2YLqdci$P@^NH&O=7;G$jMVpOgLHagInfID_0d7CY
$$dYpfC<{Oe8_@t(`rPpPioA4u<P>W+ivlRxJldL_qVi~yJy*0F?OBYNVNe;)h2qH<Pha*6ZsIEuS_B$Q>&T-hKz3EZT8mI>5i@{
5DCTTZ{%oV*Zy3{(ROV>}i*99^@bet9r((jJry8Z=5nKpJ-ExWhz<CMDACb5k5tT27j-HttN%9*>2CZU1XtfwhngxJ<Q2%n2s4hp
7&3q9UQ^+<8=3I*R$3-qEs!a|fiGajVh7X3|(_dK*ZVYcoQ2dN<ga-IdslNA-7ugM<2Q&k!eAl!n8e~@}*^uNRkAfnP2uCv=DEUG
qpAx2JK`4Xtpi%dyo*u086HLn>R*&Z*C~8I8@r@<m5x$Tkb_t4NA;I6U%#!eyW%Z`C7A-yYXpul9KYHNv&xZ)tz(hB-e{s`$XZXe
C8iStwB#)Mc8yTgg(u$%#6CA*x1=*K;MIh%JgiaI+qOF62d?+wa0}dQVMSZDZbdlpn4^TLLT7<Hy+{1A|@f)YRMq4kri%eYGGDmU
ViGtW5I+2N>9w##}CT>DN56_ltK(#&D8_M1qWIq<uUDtMW^4qZ|pEv^ub-*foprf%vk?=VP$g$CA&jw3D8gdbuj(5&}J8)PD=64{
IDkudU6Y>r$%?=Tf$<V7%jGfN;DX!~l_!nk{PV{Z$_lafT)h_#pP~jd#&8{MX5pV<g-{r7KZY66%cD^$95roG6hGR!C3vdr>XN&a
%U*+3CZbX_htn%0rf04BBLxZyS)?8a@az~6{na|X1qIgfE4+iGw{amo5ySx_*L>TLdW@G_C5113+?0(&8Sy^ua1jvX`eJKW5%*TQ
Qk_^$OQJI>K!!t>IT4E?15%UbJ#Swp??=C*BSh!G18ZiHC7Sa7&TvEK@2peD#Yl3a$mFZs(?Qz|96<ZP!>pUjklb|RDk+coUDH=-
mX4Xd=06Y0%I!(1%M3p(~<T1IC+9O+|q}99XX2hA`xWX0!W!cf2CiL{A<=MSADBrS+QDauL=xX3|sVj1(p|OC$9%h9E<D{uUynY5
~PVY_PIzq!HT%x&DgsJmKb9MXsGIW16ANRL<i!7US;r4gP<@_y~n~PqQw;zE$DmI}c)me;Bby+M;mUsEV1NOLlj>RS7eB|FjRtEg
_!$%)}x_<Q8`lAozcbOnMJdbpT8$D)GvP7Ur6!1(0w4B+XDQYQ6xmdu2jxq_QnKy*f>72V_bx($w^E_l<1ds`o$Ab(w%PkZS`EjX
`A}yP^BT+=rv0+cyhBKc|QqIQMi+~-4tTPns;xqVupC;DVeM{=sna2*GX&z`&E^*yVOBK@Egw?r13K2LfEf9z$6`cRSSUf>BTTBO
bn4mJq5MC(yP+wTLKq(xw@lsxV^pb~^tcngHsQ}>fa$%9TNEhYsBay>$g$7^}jy-@bXSa6@lsk%W)F2jvKayzf`K;xY%z?Mn$`Yf
cqDnI_%Sxob*@WJK6j`leU1n)RR$hDE{P67M)#Z2JN|DQTW63hfOzFZuD3|6Jxg5oie`q2g@sd6uWcHA2V6?a;ma4@1lUP}jREt<
94XK2@7g)xr1rc^8c%T5Hq6-usp?xdQR7YJmPZtO?N+{ywKDA3UE=oz6Y&0RnJmFeO3Btr6eo+vppX5wibuKDE1WK;r3rMm8ZO6V
7H2y7gvQ+ltyaE>Dx1f8=Fp!1%i?d#4an)Jk@wvTP$H<PSOfu9|B++eG5_p=JX7@;Ao`hOWYFnaL&-}VHvT!EtG+B>i81M62Job<
Z69gkFoYo0q5Mk?9E`e)xFgt(C`x#JM8P@G~D;VT*svLF{S;VuVH(gF@A9~9DQVzylCQS(^nxw?Vm@8bMY5*GT8Q6HIsVHJUaVzq
MfE(pRfOu~Tkq<FXMQP+)pzx<L<xVQ}V6D-*XBQMYPt5`5{9P(BqquS@*q|%SW2e5d1!ouqtWh;Q#Nf08scbd86aE8~_Rb|)`s`c
RV8H`#0U{N~-FsgQe;IQo!OpYcFH?k*+KXA_>sv-b#8aA*8VeH_C5jRh7X3soIEoW}>9nRG`nzM!msm#g%KCGq5t!KT%k9%*h@@<
KR&@U^T^mSd0zanZ<s>$Jc*QQ`)w6Zwn)4QuAg7h-f-Ii0L?j0hd8^Qcz?|)JQ6A&JPkIp3+=r|hOg6cKY)q5zRp{x|FMJmQ^hfg
wV*VYzDYhn<7NT>`({&@Brrv4=e56p_SU1562=L_M84`JvYW}h0pG3>FM8lFBW3|2NH(UH9<1JmV)XTH`5c3--sn4f;VF8e)k|oL
gn^;i~N?lf>N~^H^Psx~58E&~b8M_hZrS{hiXSmIBcuB`ZM3bx|O=l7Jm?Xtg$j)WC`Ro=g>cBJ?Nd);d>nO&?6GJJc!w}b8QqGJ
x?N}g48V#yBaUY2XlRW`2?`hu;aZQ#L>>frkB$6W0gJH;vJxP6zQK=3fD%G@qClG|0=w|a&5@%JKDKts)qFY(Si2f=qzyPEG!-*G
ALQZ<fBbM`(BgrkldHiZ)8r#XVsR2eqY1Sr%E*f>vvQwE)cH!{Y-clzW5M_19kPg{{!x@S|UwM-x#p;=T$8s_`G>sd~PwjlI04J3
#)B(_ig&G^5Xt0#FPnV~4DZS4tpgU&e8}i^{_C23P5;bu#Nw&C!V$6PGsTZv$mO_2(bAb^%1;6N!Wn?}vLz`IcF;kjpTIVEkfQ*r
Z^?k#PDVt81__|5rOH1wzpSjD*I!P#4Tc9#Y9$ZXKj5&-hJ#jGsk#h}ICQ7;@XB;#YNrGB3DV+i!hyA=z#Dx_QHTt?(m?Vs~ua0K
*JJ0eYk1>z-pa-rF*E+CE{@xjUot^7fZC+0k8E5!_+`9A3TS-`y-cIxCIrCcA?L0B@Ij3M3p+hwwhOku(ID72ljn;edX3ly^cy;s
%4qS0L9~{YgXxAY!Bj*KPN!TN;5Hkj2r`$x~N^0N>X-Fk$A(I|T3#q$*hG*EZpLnj8lC>;9;f%9C%Q!}NG{pB-nT9TN@K^H$-zF>
YopJ!*A>;2i<@cS>=DR;tGFmXPmgwzF7?<^#yaK?NsKS`h#V#I+V7g4w>qZR~?OtFQMJMBI6;}yWNQT7R7>PB_u8t#yj~I*3ft14
eii8qE*I6EfFt64uzNUe}2D3I)pjMp7bs=ag2VQK0G)o>*r7dA<N~>czKhNXkG&gjiyRh~}6X6Je0}3-rf_qx>Zjl~EXt2oIFr))
$<om*|VHYnhNwT(_q8Cd!wD^l4k-mN21kGhQap@^ZY4Z5RB3wQft;OwQ+G1Y1y9gxexdKZ8-Xe%L$j!Ji{9$Y)%*&bChrGt|6)!e
}z>VY4jcp*5OxYv}z>|cYoUhb~qr~I#R*MV3GYAn;8dq6Rk>SpEk@IM@_EuBAd9O8zF2>LgH%b1(6nw<?SP|87RltP&ycNy3(^=J
RQH-5c9`wM^4YkvXvQu&^6o__OnJwd~!R?Hnp%voLyoA7+X<WoZ-PK|nIIiSjm=iPjqt$tHLMH<Ga^2aH6-Mq9F-(XIy^~iQi<}`
B)nwF;gakyDO$!+1{J6new1F5%)dpzVhJK|QNKxHCiRioBBAbRcBq#YC(w*bP3X?gjjFTk})sWOCs(%7^p0a5(N~R^5o!3#$&TEO
$(=cs0Q1#P{SrYw3!|{mO4ze>MFpc7LL532dWv8kZ?8Bx2h{qM-za;a`<P-b`!p63gi)I?`)j>=c6WOpS<Hnq$&c9{|IyPF!V+@I
*Oslov^8#>77+2Bogu6JTnn{zM`PxbjIq6gwk37u^*3u*5b|O3$8jn5DS6kPrL^NAAP1xJFoUe=ZYp~kGk#BMW#SYU;Sdoa?a5|!
o80M%|g+*J&Mua{K92*p^K{?bUT;mZj#cMJ1;u>snnsYd`vYNZR!(eU?=X_xO->Y%d5f?^^XE{hH0kyv#jwTBq_`>6uZtN0eF!&R
lant}%D;zHs>!-&{4<iqcLvT^is7xp~cfuGfi?~83$JiN%iB7|exyfA%3LIw=A&EK@C=^-m5b5s^%wPBuON+@!I1OQQ?rW&llCxq
c`EF#xFRVo+6Al;a24(muiBBMK0`gr65#!metRfdH%$PH$CGIcOKD~6AA`50TMTVqe*@^9`luBe8m-$^cW&;C6!Bj@e-Hn{W$Sox
i$D9JwP<F-!73}>pRM*G)1|uYm458psoAeL8Ffp9>K0k&zuoZv8guq~LL^DiH(6ec|c^8s~L~}EhaTx0ZN!r}Uj9>Dj+9qt1bVQi
;l`41gSqZCZHC+rNO1(vNt=L9w&f6jrYbzQfuA=|<S|c%G*>Wa^{7u_{WHC=97x|(4t*&mmSURNE3F!n=(rH5iXP~%Wjq3WOckF_
T0NWx={B@W);WK1`k}xBVEt%ZMuor!KvDFeCnYBa4L-*;~)|N7^Yq>=TVuGb6K$Wy;#&q+N6mRC6A)C{iU|35jc-X=jL(|hDM_AK
N3c+0_t7y}kKzYO+NKRlGD*kAgQ?1Z>5`>s`_o1bWd)Qn^i0p6Ms>FnaK9!%G6&V+*jR1Tz3(LvplF{={Qfi4It&FI{!+3<X1R@)
UN;-le`xI6Z*IK+Q31v(u4&jvan2Q^Tik$H0&>pLTdYc=n1qu;ur%k3elQ$@u6r5rOC0dgf*sjwe@w8inMUdE$h-uB}e4j%0Sads
u2Oy6^t(f|@V!m1O49yy7&$4RLE`}3VDjXeSzBE##QsU$?G_-NZl?n_>o!v$$n<sTt)JsI$4@u86cevVU0FW&*cYhH7X+;Ib)Up}
4ftr*ogcStkX&SYXHwT4%4m}0nju`8s8b%Z=qq%M|-83nXmc4`bqiac0AKGz9L<i@@BFV6Vq-dwT)8d`n2xr##Mxl@^$yT1UT004
ZVOZ_8?DR80mX5T22+c|uy)`+_#-9|r5Ku|tBG%s|5lO_c8V;IPV<K6vB$0omEichMLS-D{hxgT+X2v_`h92EQvxS~L^DL~?Do*6
M&OEIF5DcN96cfIC7-t}`c7vWa@sAt+<E__y=g=zpkK3kpKmw>!ZD@2RaKbUFdXSDtBhrP#cN20fN%b4+3oX)c!t3QI@%wv<I5f4
J_cnO1n$=mviV)7{riAyXYoy|0R*oUb+?u{bYmR2x6pC>cH;~@gHGazxOnTky5UhkOKiO!>$h^1$__6VcRj$xNVpxyKd2e+)vGn6
k97ZHYIkm|01Kt$C{PgT+8&-E{W>eLH*hU!x4RUM%h#uKj7oB5&-l)cdgQmWBK#Q{&#DWw_agxWo&wM>|sqa=G;aldVGP(ERd)KV
Vg&Q|kOQubqct>SoE8h^1QJqHNe07#{j*+V?15Ff2Y~6!qXK{guXOqb4??tp<N~{x!fEq4HNU@5ZC|Hj1tij$`--8RppiG~n0E$;
@p_(I^z5~2JEcV!12BrB94f0v9OiXcRM1q?g(^(cP|MV*r>Ui|uUw{?Y)vlU1SM{GHn6Ks=?F^%s!R@<sjnQOWkUmiXq21s0(<}l
II%x;5b7hd+nm~%HS^ju?E!Sq6rDUn_=9Vmc-0rvtq9%1GT~H*AmaRXQLAm!kT7*_2_h!?vxJmmV6C4=2YPZ9JtRU%KGf=B24KXc
g?<})#ZK!0>5fc?3b8#fQiVc8?CQlR~&;nCV+@M8Wk9f61#&HQhV&*@#K`AYRnl+Qt*#ZYE31*d5F^KMz?HyUdTeV$~K2giTBSW*
qgX}7iPBWTtN2Z!PeX<CArzhw8@?~eJ`Ko3xJ{K$#oot(AhuPY}Fp8pK0F|NMQc(6Z6XX{P)~*J%2|d7e9WW#^=fxL)BZC&^o%Qf
%9dc`q@ZiA<PzG=jt54MO*4(qle8(l`rQk1k4}FJ(OWWoY@ZiC>RBG`ALrcn^_!RJ5M2RkC2zw$){~oIHwA`Tw4=yCi#V_S@8p=v
q;3MrrMvE@FoJNLWBanw7<fKC-@=9*LVty+5_Oxpf^Q5JFON%77d4<i?0qP3J*q#!1QOilp{^)MoBEP|cj*|jAb9;cS8xLF^KWWh
&34>OerXyHdrHUW(w9;1bNlp@Lz9a0lu(2q4CZD>=X6-pCcp0_Gbz>%zN=y#*9uAlkAtvyOzg>a2DmeKUGZ!^n!QpCP5IC8Zx`5^
hGaGhyC`BTOo}Ip~cKdZ#^{?5q&{|K|%G{-!yMhsY6}OYOPIuO?&b22KVS*l9YEXj#K3A0u>!$W){xchsQX_BmQbLLr*s9TsKa!e
>D!%oK!g)%hO%}%lZ<FSo0*AE(RICOs=K%zV!P=6<q{1Z2NOdiFFTqaaD1zjSit~q;QJDpdwNeKV@A$7M%vY%_Fx8N@9$*=p^T7a
GskY?bs?c68qdti|!G+md5rQ%bhj1<9%M56Zi8+yE^G8cA3`3nXT`-4V9t%0N*PApsE9$l%W3TiC19@nkT(BmSey^i<e<3d|rXVk
T9K!k0Bdw}3W!&vL&z*zWOPMqgX-{4{gV!!=hUxK4U(zW1s%Dm!KmTCf_vaf++=02JyR&caGU@RlhuoXraODc8rd<{1Io1o6;c1<
weoer)nwWf9D@mV{P#qd~Kg>LtOsKO3N*{Du;mxAIHzRki8)xFCj-@+iI@Deci=H0*GTyXviSI_cRI%(pQR-yb%xxJmB{-Yg^>tQ
^qz!r;xn~sSF^$7*L&SU_5_i%WzoEC}C6>bw_cSI-KC%4Ad6(Z``__r8q_U31FwxUbTmUIOBT-~2-N!Hoa7I43>`NXYE?Y$_7Zte
fFP7K|bF1?spRrH*TyZ;A$}yB))vUm*!GatXz?ovNL2(ou&K$$*Za=35akQ2HCe4K5Wz?L?wGLjT9em~;;;0&?X{95)Z-auWAH7r
V3pa4K(@H4Ke7i@AO_KYf0E?LBe%a-_2m8{v-z~p<(_yQRB^EChKQ2JCwzde@&CEp~KjLY?5Hr`vIUK(}AR!2~H!$Q_9XYELwJ84
nW#XWqfJa$kWK8fvY-a2BW?Eu?Pi~ZS)ij5}q$uE69jO5r`@bh?CoyqOk{y6z%CQcvVQ>2CR-H^??K<HKaErM_+;0R1D_$R4w(mf
~9H?DLA*`~^t9leGAFEBcW$h>pV_oMy-3@N@fDYh!2MTdnr=NPjxc&{Lf3Z+prD0(0Fil72(S)O=NIb4=hn!3ajF3yd{)-beC`uR
ol`Cu8JcAi1Y{^g%X>FE28_U`*Y*y^3N7k*-0vyxw$H?rCxL7QJ%wOmac67{oUJRsZyHN_nG+*nec)vJsUC^gh_tVy`OQPYrc`Ml
v-!c&m2hBOxesqH`h?3q0rm|y_u0jTP+);_otBuX)9XsFrE{S1qLYz>_ApG6b`&wuA@l&ajepZw0y`6~!c-iaty|3jD!_1eQcGfm
qAt{fMj817wKJ5_|+t~Bsd_LpK#enRU-j^qZUbB=E4gt!0N;}a-Au#`NjsILl(q-RgjV*lKIG3CTjFz}>7@z%uGBGR_^HcsaeXpX
S!t{yMpn0=nJ$6SG_3u-N5(Kc~md~T}yT@<8EjEEz_<Y?t$>7`6IJv;TosAmEGxzk;eX-ByU&hhWOv&2h&`(mtYW|pP)?4L-A33n
#54tS#-a-fbx(~8{{r#70)(<3U-hdCtcX4s%e~{!oBuYaNvGilL*t}yE8w=xi$2(sRIr-+D97;OR4{4sR_01Rhp+9n-TH@%r@8B-
ALa`>dK$WOrr%helR~04Oa;am0`zBK|<Bw>@QVA`)lr}gZ@;LY+W$JV`9wwQ09QCB{8>Fo+;%6Ftt$BDu1wcbg&U7DfOg~Gkgptn
tW14yV`ptc_ek=IqbcpfrioSc^9+o~)9Xl*k?$cX}>!`a;@cC{b=_8yj<`X9HOGzA!OVDpETabFKL252y<7hYSDA`J}Ybyt<`{Z-
=5(!=<vCUbFw$-fiE}iVBG}-5~vMu|Pht!$Uyx~QprpkpnuZ1rh(jwv~v|VvyjIDMpW_nws!gauRNZ2e2GmJ&FJ&{%7&tEKcI?0Z
>%AOm0tg_gXO1x>Y5Onbaq}V&eZK^n8rG8nHC*22X5^nKdtHJCYcGc5_lBAr03dy;txQflm2Pvqy=m=(3*K;Ex%##t70BYmE{~x5
y^1=
"""

_DOCS_INDEX = """# ACMP Documentation

This index is generated by `scripts/bootstrap_acmp_docs.py` from the
authoritative documentation manifest. The generator owns only the paths shown
by `python3 scripts/bootstrap_acmp_docs.py --list`.

## Architecture

- [System Architecture](architecture/ACMP_System_Architecture.md)
- [Technical Architecture](architecture/ACMP_Technical_Architecture.md)
- [ADR-0001: Documentation-First Modular Repository Structure](architecture/decisions/ADR-0001-repository-structure.md)

## Specifications

- [Protocol](specifications/01_protocol.md)
- [Ingestion](specifications/02_ingestion.md)
- [Extraction](specifications/03_extraction.md)
- [Verification](specifications/04_verification.md)
- [Knowledge Model Placeholder](specifications/05_knowledge_model.md)
- [Automation Placeholder](specifications/06_automation.md)
- [Reference Placeholder](specifications/07_reference.md)
- [Roadmap](specifications/08_roadmap.md)

## Repository Overview

- [ACMP repository README](../README.md)
- [Version marker](../VERSION)

## Unresolved Documentation Gaps

### Data Schema

No authoritative data-schema content is recoverable from this repository.
The indexed architecture explicitly defers concrete schemas, so no schema
document is generated and `docs/schemas/` remains reserved for future
approved work.

### Packaging Specification

The indexed architecture defines Packaging as a subsystem, but this repository
contains no authoritative Packaging specification content. The generator does
not invent one. A Packaging specification remains an explicit documentation
gap requiring an approved architecture decision or recovered authoritative
source.

## Unmanaged Draft

`architecture/decisions/ACMP_System_Archetecture.md` is an unindexed draft
whose relationship to the indexed System Architecture is not established by
repository evidence. It is deliberately excluded from the generated manifest
and preserved without modification.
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
