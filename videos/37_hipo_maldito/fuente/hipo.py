"""Video 37: el hipo de 68 años. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.10
# (texto, desde, hasta en la grabación, pausa después)
CORTES = [("¡Un chancho le arruinó la vida!", .02, 2.03, .06), ("¡Sesenta y ocho AÑOS de HIPO!", 2.20, 4.33, .05), ("¡Lo quiso levantar, se cayó", 4.37, 5.56, .04), ("y HIP!", 5.60, 5.96, .30), ("¡Hasta cuarenta por minuto! ¡De día y de NOCHE!", 6.20, 9.20, .14),
    ("Vos con tres hipos ya estás llamando a tu mamá.", 9.66, 11.43, .16), ("Entonces le revientan un escopetazo atrás.", 11.72, 13.45, .08), ("¡PUM!", 13.55, 13.98, .22), ("¡Casi se muere del susto!", 14.22, 15.27, .08), ("Pero...", 15.32, 15.71, .16), ("¡HIP!", 15.79, 16.03, .34),
    ("Entonces le mandan cuatro mil cartas con remedios.", 16.53, 18.61, .12), ("¡CUATRO MIL!", 18.86, 19.91, .12), ("Pero...", 20.15, 20.44, .16), ("¡HIP!", 20.49, 20.77, .34), ("Entonces le dan un gas VENENOSO, ¡y el hipo se va!", 21.24, 23.53, .16), ("¡Pero si lo sigue respirando, se muere ÉL!", 23.90, 25.42, .16),
    ("¡Ya ni puede tragar!", 25.73, 26.83, .10), ("¡Almuerza pollo LICUADO con leche!", 27.00, 29.27, .12), ("¡Un asco!", 29.48, 30.98, .08), ("¡Más de cuatrocientos MILLONES de hipos!", 31.15, 33.42, .10), ("Entonces, ¿¡quién demonios frena a este monstruo!?", 33.60, 36.24, .28), ("¡NADIE!", 36.63, 37.50, .22),
    ("¡Un día el hipo se aburre y se va SOLO!", 37.81, 39.93, .12), ("¡El muy caradura!", 40.08, 41.50, .12), ("¿Por qué se fue?", 41.68, 42.23, .16), ("¡Nadie tiene ni la más pálida idea!", 42.54, 44.36, .14), ("¿Y el tipo, libre al fin?", 44.70, 46.07, .20), ("¡Al año se MUERE!", 46.54, 47.45, .30), ("Y todo porque...", 47.91, 48.62, 0)]
VOZ, T, F = [], [], []; _t = .06
for s, a, b, q in CORTES: T.append(round(_t, 3)); F.append(round(_t + (b - a) / VEL, 3)); VOZ.append((s, a, b, T[-1])); _t = F[-1] + q
FIN = round((F[-1] + .22) * 12) / 12
LIBH = open(AQ + "/hipo.glsl").read(); GENTE = open(AQ + "/gente.glsl").read()
S = lambda cuerpo, antes="": LIBH + antes + "float escena(vec3 p){ INI " + cuerpo + " FINN }"

# ---------------------------------------------------------------- decorados
CAMPO = S("d=campo(p,a0.x); YA if(a1.w>.02) J(humo(p,a1.xyz,a1.w)) if(a2.w>.02) J(lapida(p,a2.xyz,a2.w))")
RAYF = S("u(d,rayos(p,-3.2),50,p); u(d,p.y+.04*vn(p*2.),50,vec3(9)); YA")
FIESTA = S("u(d,rayos(p,-3.2),50,p); u(d,p.y+.04*vn(p*2.),22,p); YA J(confeti(p))")
PANZA = S("d=panza(p,a0.x,a0.y); YA")
CAMA = S("""d=pieza(p,-3.2); YA J(cama(p-vec3(0,0,-.4),a0.x)) { float x=9.; vec3 v=p-vec3(-1.35,4.7,-3.1); u(x,caja(v,vec3(.95,1.05,.14),.08),17,p); u(x,caja(v-vec3(0,0,.08),vec3(.78,.88,.10),.03),a0.y>.5?1:35,p); u(x,min(caja(v,vec3(.06,.9,.24),.03),caja(v,vec3(.8,.06,.24),.03)),17,p);
 if(a0.y<.5) u(x,cilz(v-vec3(.32,.36,.25),.30,.08,.05),80,p); else { u(x,max(cilz(v-vec3(.32,.36,.25),.32,.08,.05),-cilz(v-vec3(.48,.44,.25),.26,.3,.05)),70,p); } J(x) }""")
PIBE = S("""u(d,rayos(p,-3.2),50,p); u(d,p.y+.04*vn(p*2.),50,vec3(9)); YA J(persona(p,a0.xyz,a0.w,a1.w,0,a2,1.)) if(a1.x<20.) J(persona(p,a1.xyz,.62,-.12,1,vec4(-.8,.8,-.9,.1),1.))
 { float x=9e3; for(int i=0;i<10;i++){ float f=float(i); float g=i<5?-1.:1.; float k=fract(t*1.9+f*.2); vec3 q=p-a0.xyz-vec3(g*(.62+1.15*k),.02+1.1*k-2.9*k*k,.85)*a0.w; u(x,esf(q,(.17+.07*k)*a0.w),35,q); } J(x*.9) }""")
ESCO = S("""d=pieza(p,-3.2); YA J(gente(p,a0.xyz,vec4(a0.w,.05*sin(t*9.),a2.w,0),3,a1,vec3(-.55,-1.9,.95),vec3(1.05,-1.35,.75))) J(escopeta(p,a0.xyz+vec3(1.10,-1.15,.95)*a0.w,a2.x,a2.y)) J(humo(p,vec3(a0.x+.8,4.9,.2),a2.z))""", GENTE)
CARTAS = S("d=pieza(p,-3.6); YA if(a0.x>.02) J(cartas(p)) J(voladoras(p))")
GAS = S("d=pieza(p,-3.2); YA J(tubo(p)) J(gas(p))")
COME = S("""d=pieza(p,-3.2); YA { vec3 q=p-a1.xyz; q.xy=R(a1.w)*q.xy; J(pollo(q/.72)*.72) } { float x=9.; vec3 h=p-a2.xyz; u(x,caja(p-vec3(0,.72,1.5),vec3(2.6,.10,.55),.06),32,p); J(x) }""")
LICUA = S("u(d,rayos(p,-3.2),50,p); u(d,max(p.y+.0,-p.z-9.),15,p); YA J(licuadora(p)) { vec3 q=p-a1.xyz-vec3(.18*sin(t*17.),a2.x,.15); q.xz=R(a2.y)*q.xz; q.xy=R(a2.z)*q.xy; J(pollo(q/a2.w)*a2.w) }")
TOMA = S("u(d,rayos(p,-3.2),50,p); u(d,p.y+.04*vn(p*2.),50,vec3(9)); YA J(vasote(p))")
LLUVIA = S("u(d,rayos(p,-4.4),50,p); u(d,p.y+.04*vn(p*2.),50,vec3(9)); YA J(lluvia(p,a0.x)) if(a0.y>.02) J((M=1,L=p,caja(p-vec3(0,4.95,.72),vec3(2.32,.62,.12)*a0.y,.10*a0.y)))")
CIENCIA = S("""d=pieza(p,-3.2); YA J(gente(p,vec3(-1.08,2.42+a0.x,0),vec4(.55,a0.y,0,0),1,vec4(-.7,-.5,a0.z,.3),vec3(-1.55,-1.05+a0.w,.5),vec3(1.40,-1.05+a0.w,.5))) J(gente(p,vec3(1.12,2.25+a0.x,.1),vec4(.52,-a0.y,0,0),4,vec4(.15,-.7,-a0.z,.3),vec3(-1.40,-1.05+a0.w,.5),vec3(1.55,-1.05+a0.w,.5)))""", GENTE)

# ---------------------------------------------------------------- dirección
FDO = lambda a, b: dict(f1=a, f2=b)
CIELO, MORA, FUEGO, VERDE, ORO, ROJO, TURQ = FDO((.05, .30, .66), (.16, .52, .86)), FDO((.20, .10, .52), (.45, .16, .62)), FDO((.80, .16, .10), (.95, .45, .08)), FDO((.04, .42, .40), (.10, .62, .50)), FDO((.80, .30, .04), (.96, .58, .08)), FDO((.55, .04, .12), (.80, .12, .20)), FDO((.02, .45, .55), (.10, .70, .72))
SOL = dict(kl=norm((.55, .80, .65)), kc=(1.75, 1.35, .90), fc=(.16, .27, .38), rl=norm((-.75, .5, -.55)), rc=(1.3, 1.0, .6)), dict(c1=(.12, .50, .92), c2=(.72, .90, 1.))
OCASO = dict(kl=norm((-.5, .62, .7)), kc=(1.85, 1.10, .72), fc=(.28, .20, .46), rl=norm((.8, .3, -.5)), rc=(1.8, .6, .6)), dict(c1=(.42, .16, .50), c2=(1., .52, .20))
LUNA = NOCHE, dict(c1=(.05, .05, .22), c2=(.20, .16, .46)); MAL = dict(kl=norm((.2, .75, .75)), kc=(1.9, .85, .75), fc=(.30, .10, .36), rl=norm((-.8, .3, -.5)), rc=(2.2, .5, 1.4)), {}
CAIDOS = ((-1.05, -2.45, .35), (1.05, -2.45, .35)); ARRIBA = ((-1.15, .35, .3), (1.15, .35, .3)); lerp = lambda a, b, k: tuple(mez(x, y, k) for x, y in zip(a, b)); O4 = (0, 0, 0, 0)
BASE = dict(gp=(0, -90, 0), ge=(0, 0, 0, 1), ga=O4, gz=CAIDOS[0], gr=CAIDOS[1], vi=O4, go=0., cp=O4, ce=O4, cg=O4, mp=O4, mc=O4, ms=O4, mz=(-1.4, -.6, .3), mr=(1.4, -.6, .3), fg=O4, a0=O4, a1=O4, a2=O4, a3=(0, 2.6, 0, 0), c1=(0, 0, 0), c2=(0, 0, 0), **MORA)
ANCHO = {}
def D(gl, t, cam, mir, cl=SOL, foc=2.45, foco=None, ab=.6, tex=(), **k):
    """Un cuadro. Cada cartel se achica si no entra en el ancho que ve la cámara a su altura."""
    s = []
    for q in tex:
        if not q[0]: continue
        an = ANCHO.setdefault(q[0], min(1, P.skia.Font(P.FU, 190).measureText(q[0]) / 698) * 5.1); s.append((*q[:4], min(q[4], 1.02 * (cam[2] - q[3]) / foc / an), *q[5:]))
    return dibuja(gl, t, cam, mir, foc, foco=foco or cam[2] - .8, ab=ab, luz=cl[0], tex=s, **{**BASE, **cl[1], **k})
def tipo(x=0, z=0, e=.60, y=0., gi=0., paso=0., est=1., boca=.5, enojo=-.3, mx=0., my=0., mi=CAIDOS[0], md=CAIDOS[1], cana=0., barba=0., verde=0., ojos=0., gorro=0.):
    """Parado con los pies en y; gi lo inclina apoyado en los pies; est lo estira o lo aplasta."""
    return dict(gp=(x + sin(gi) * 4.3 * e, y + cos(gi) * 4.3 * e, z), ge=(e, gi, paso, est), ga=(boca, enojo, mx, my), gz=mi, gr=md, vi=(cana, barba, verde, ojos), go=gorro)
def chancho(x, y, z=0, e=1., boca=.6, enojo=0., mx=0., my=0., gi=0., perfil=0., aplaste=0., patas=0.): return dict(cp=(x, y, z, e), ce=(boca, enojo, mx, my), cg=(gi, perfil, aplaste, patas))
def monstruo(x, y, z=0, e=1., boca=.6, enojo=.6, mx=0., my=0., est=0., gi=0., lentes=0., valija=0., mi=(-1.4, -.6, .3), md=(1.4, -.6, .3)): return dict(mp=(x, y, z, e), mc=(boca, enojo, mx, my), ms=(est, gi, lentes, valija), mz=mi, mr=md)
def hip(e, h=.9, d=.46):
    """El salto del hipo: cuánto sube, cuánto se estira y cuánto abre la boca."""
    if e < 0: return 0., 1., 0.
    return h * sin(pi * min(1, e / d)), 1 + .34 * exp(e + .001, 9) - (.24 * exp(e - d, 11) if e > d else 0), 1. if e < d * .8 else .3
letrero = lambda s, y, e, k=.72, c=22, z=.5, x=0., v=13: (s, x, y, z, k * pop(e, v), c)
CAIDA = lambda t: 4.75 - 5.2 * t - 8.5 * t * t                 # altura del chancho en el gancho; el último cuadro del video cae en el mismo lugar
CAM0 = (.35, 2.3, 10.4), (0, 2.75, 0)

def cuadro(t):
    i = max(k for k in range(len(T)) if t >= T[k] - .05 or k == 0); d = t - T[i] + .05; dur = (T[i + 1] if i + 1 < len(T) else FIN) - T[i]
    if i == 0:                                      # el chancho le cae encima
        g = t - .22; sx, sy = sac(t, g, 5, .26); q = g > 0; b = .20 * exp(g, 5) * cos(g * 22) if q else 0; ho = max((x for x in (.62, 1.12, 1.55) if g >= x), default=0); hh = hip(g - ho, .75, .40) if ho else (0, 1, 0); r = hh[0]
        return D(CAMPO, t, (CAM0[0][0] - .15 * t + sx, 2.3 + sy, 10.4 - .55 * t), (0, 2.75, 0), a0=(1.0, 0, 0, 0), a1=(0, .5, .6, min(1, g / .7) if q else 0), tex=[letrero("¡PUM!", 6.0, g + .05, .62, 32, v=20) if not ho else letrero("¡HIP!", 5.72, g - ho + .06, .60, 22, 1.2, v=20)],
            **chancho(0, CAIDA(t) if not q else 3.2 + r, -.75, 1.12, boca=.9 if not q else .55 + .4 * abs(sin(t * 11)), enojo=-.4 if not q else -.1, my=-.9 if not q else -.2, gi=.10 * sin(t * 24) if not q else .05 * sin(t * 6), aplaste=.0 if not q else .35 * exp(g, 7) * cos(g * 20), patas=float(not q)),
            **tipo(0, .55 if q else 0, .62, est=1. if not q else .60 + b + .16 * hh[0], boca=1., enojo=-1., my=1. if not q else 0, mx=0 if not q else .5 * sin(t * 13), ojos=.5 if not q else 1., mi=ARRIBA[0] if not q else (-1.75, -2.6 + .7 * abs(sin(t * 12)), .6), md=ARRIBA[1] if not q else (1.75, -2.6 + .7 * abs(cos(t * 12)), .6)))
    if i == 1:                                      # 68 años a los saltos: cada hipo le suma canas
        n = 5; p = (dur + .02) / n; k = min(n - 1, int(d / p)); e = d - k * p; h, es, bo = hip(e, .75, p * .92); v = (k + min(1, e / .12) * (k > 0) - (k > 0)) / (n - 1); sx, sy = sac(t, e, 9, .07)
        return D(RAYF, t, (sx, 2.4 + sy, 10.1 - .4 * d), (0, 2.75, 0), a3=(0, 2.6, t * .5, 0), tex=[letrero(("AÑO 1", "AÑO 17", "AÑO 34", "AÑO 51", "¡68 AÑOS!")[k], 5.75, e + .06, .95, 22 if k < 4 else 32, v=20)], **(CIELO, VERDE, ORO, FUEGO, MORA)[k],
            **tipo(0, 0, .66, y=h, est=es, gi=.10 * (-1) ** k * sin(pi * min(1, e / p)), boca=bo, enojo=-.9, ojos=.8 * bo, cana=v, barba=v, mi=lerp(CAIDOS[0], ARRIBA[0], h), md=lerp(CAIDOS[1], ARRIBA[1], h)))
    if i == 2:                                      # lo levanta, y se cae
        q = d - .62; gi = -1.25 * ss(0, .34, q) if q > 0 else .07 * sin(t * 26); f = max(0, q); px = 4.3 * .56 * sin(gi)
        return D(CAMPO, t, (-.2, 2.4, 10.8), (0, 2.8, 0), a0=(1.6, 0, 0, 0), a1=(-1.5, .4, .5, min(1, max(0, (q - .30) / .5))), tex=[letrero("160 KILOS", 6.35, d - .08, .62, 4) if q < 0 else letrero("¡UY!", 6.2, q, .8, 32)],
            **chancho(.05 * sin(t * 30) if q < 0 else -.4 - 2.2 * f, 4.62 + .06 * sin(t * 21) if q < 0 else 4.62 + 1.0 * f - 9 * f * f, -.1, .84, boca=.3 if q < 0 else 1., enojo=-.6, my=-.8, gi=.08 * sin(t * 17) if q < 0 else 1.6 * f, patas=1.),
            **tipo(.35, 0, .56, gi=gi, est=.94 if q < 0 else 1., boca=-.9 if q < 0 else 1., enojo=.9 if q < 0 else -1., my=.9, ojos=.3 if q < 0 else .9, mi=(-.95, 1.35, .15), md=(.95, 1.35, .15)))
    if i == 3:                                      # el primer hipo
        e = d - .05; h, es, bo = hip(e, 1.25, .62); sx, sy = sac(t, e, 6, .22); return D(CAMPO, t, (sx, 2.3 + sy, 10.4), (0, 2.8, 0), a0=(1.6, 0, 0, 0), a1=(0, .3, .5, min(1, max(0, e / .5))), tex=[letrero("¡HIP!", 6.0, e + .05, 1.15, 22, v=20)],
            **chancho(-1.55, 1.60, -1.2, .80, boca=.8, enojo=-1., mx=.9, my=.5, gi=.1 * sin(t * 30), perfil=.35), **tipo(.55, .3, .58, y=h, est=es, boca=1., enojo=-1., ojos=1., gi=.12 * sin(t * 20), mi=ARRIBA[0], md=ARRIBA[1]))
    if i == 4:                                      # adentro, el hipo usa el diafragma de cama elástica; afuera, no duerme nadie
        c1, c2 = dur * .53, dur * .75
        if d < c1:
            p = .33; e = d % p; a = sin(pi * e / p); b = exp(e, 16) + .6 * exp(p - e, 22); sx, sy = sac(t, e, 12, .08); return D(PANZA, t, (.3 * sin(t) + sx, 3.0 + sy, 9.4 - .5 * d), (0, 3.0, 0), MAL, a0=(.55 * b, 0, 0, 0), tex=[letrero("40 POR MINUTO", 6.15, d - .15, .9)],
                **monstruo(.12 * sin(t * 4), 2.05 + 1.75 * a - .35 * b, 0, .98, boca=.95, enojo=.5, my=-.5 + a, est=.32 * a - .30 * b, gi=.16 * sin(t * 9), mi=(-1.45, .2 + .8 * a, .3), md=(1.45, .2 + .8 * a, .3)))
        no = d >= c2; p = .30; e = (d - c1) % p; h, es, bo = hip(e, .85, .27)
        return D(CAMA, t, (.25, 3.0, 10.4), (0, 3.0, 0), LUNA if no else SOL, pared=VIOL if no else AMAR, a0=(.35 * exp(e, 14), float(no), 0, 0), tex=[letrero("¡DE NOCHE!" if no else "¡DE DÍA!", 6.35, d - (c2 if no else c1), .72, 4 if no else 22, v=20)], **tipo(.35, -.2, .50, y=1.12 + h, est=es, gi=.12 * sin(t * 13), boca=bo, enojo=-.9 if not no else .9, ojos=1. if no else .6, gorro=1., mi=lerp(CAIDOS[0], ARRIBA[0], h), md=lerp(CAIDOS[1], ARRIBA[1], h)))
    if i == 5:                                      # vos, con tres
        p = .30; k = int(d / p); e = d % p; h, es, _ = hip(e, .40, .26) if k < 3 else (.05 * abs(sin(t * 17)), 1, 1); m = ss(.98, 1.15, d); n = ("1", "2", "3")[min(2, k)]
        return D(PIBE, t, (0, 2.4, 10.2 - .3 * d), (0, 2.8, 0), a3=(0, 2.6, t * .4, 0), a0=(mez(0, -.72, m), 2.62 + h, .2, .62), a1=(mez(5, 1.30, m) if m > 0 else 99, 2.70, -.5, .06 * sin(t * 22)), a2=(1. if k >= 3 else .3 + .7 * (e < .18), -1., .9 * m, .5 * m), tex=[letrero(n, 5.6, e + .04, 1.1, 22, v=20) if k < 3 else letrero("¡MAMÁÁÁ!", 5.95, d - 3 * p, .9, 32)], **TURQ)
    if i in (6, 7, 8, 9, 10):                       # el escopetazo
        g = t - T[7]; j = t - T[10]; fu = i == 6; x = .75; cam = (sac(t, max(g, 0) if j < 0 else j, 5, .30 if g > 0 else 0)); f = exp(g, 7) if g > 0 else 0
        al = 0 if fu else 1.35 * ss(0, .10, g) if j < 0 else 1.35 * (1 - ss(0, .25, j)); alma = ss(.35, .8, g) * (1 - ss(-.02, .10, j)); h, es, bo = hip(j - .1, .9) if j > .1 else (0, 1, 1); q = ss(0, 1.1, d) if fu else 1
        tx = [letrero("SHHH...", 5.95, d - .55, .6, 4, x=-.6)] if fu else [letrero("¡PUM!", 5.9, g + .05, 1.15, 32, 1.2, v=20)] if g < .62 else [letrero("¡PERO...!", 6.3, d, .5, 4)] if i == 9 else [letrero("¡HIP!", 5.7, j + .05, 1.1, 22, 1.2, v=20)] if i == 10 else []
        return D(ESCO, t, (.2 + cam[0], 2.6 + cam[1], 10.3), (0, 2.95, 0), SOL, pared=VERD, tex=tx, a0=(mez(-3.4, -1.25, q), 2.42 + .10 * abs(sin(t * 9)) * fu, -.9, .56), a1=(-.8, .8, .9, .1) if fu else (.9, -.8, .9, .4), a2=(.05 * sin(t * 9) if fu else -.15 * f, 1.3 * f if g > 0 and g < .5 else 0, g / .9 if g > 0 else 0, t * 9 if fu and q < 1 else 0),
            fg=(x + .25 * sin(t * 3), mez(3.4, 5.35, alma), .75, .60 * alma) if alma > .05 else O4, a3=(0, 2.4, 0, 1.),
            **tipo(x, 0, .58, y=al * .62 + h, est=1.22 if 0 < g < .25 else es, gi=.05 * sin(t * 40) if g > 0 and j < 0 else .03 * sin(t * 5), boca=-.7 if fu else 1. if g < .5 or j > 0 else -.9, enojo=-.1 if fu else -1., mx=.4 if fu else 0, my=.5 if fu or alma > .5 else 0, ojos=0 if fu else 1. if g < .5 or j > 0 else .55, mi=CAIDOS[0] if fu else (-1.45, .15, .4), md=CAIDOS[1] if fu else (1.45, .15, .4)))
    if i in (11, 12, 13, 14):                       # cuatro mil cartas
        g = t - T[11]; j = t - T[14]; al = 3.0 * ss(.35, 2.2, g); h, es, bo = hip(j, 1.1); sx, sy = sac(t, j, 6, .22); bu = j < 0
        return D(CARTAS, t, (.2 + sx, 2.7 + sy, 10.4), (0, 2.9, 0), SOL, pared=ROSA, a0=(al * (1 if bu else 1 - .72 * ss(0, .15, j)), 1. if i < 13 else 0., max(0, j), 0),
            tex=[letrero("¡4.000 CARTAS!", 6.2, t - T[12] + .05, .95)] if i in (12, 13) else [letrero("¡HIP!", 5.75, j + .05, 1.1, 22, 1., v=20)] if i == 14 else [letrero("¡PROBÁ ESTO!", 6.2, g - .5, .7, 4)],
            **tipo(0, -.35, .64, y=(.30 * ss(1.2, 2.2, g)) * bu + h, est=es, gi=.04 * sin(t * 8), boca=.6 + .4 * sin(t * 9) if i < 13 else -.9 if bu else 1., enojo=-.8 if i < 13 else -.2, mx=.8 * sin(t * 6) * (i < 13), my=.7 * (i < 12), ojos=.3 if i < 13 else .1 if bu else 1., mi=lerp((-1.3, -.2 + .5 * sin(t * 12), .7), ARRIBA[0], float(not bu)), md=lerp((1.3, -.2 - .5 * sin(t * 12), .7), ARRIBA[1], float(not bu))))
    if i in (15, 16):                               # el gas: se va el hipo, pero también se va él
        g = t - T[15]; hu = t - (T[15] + (F[15] - T[15]) * .62); m = t - T[16]; z = ss(0, .8, m); cae = ss(.95, 1.25, m); vuela = max(0, hu)
        return D(GAS, t, (.1, 2.6, 10.5), (0, 2.85, 0), SOL if m < 0 else MAL, pared=AZUL if m < 0 else VIOL, a1=(-1.55, 0, -.2, 0), a2=(-.1, 2.6, .5, 1.) if g > .5 else O4, tex=[letrero("¡GAS!", 6.1, g - .7, .85, 33) if hu < 0 else letrero("¡FUNCIONA!", 6.1, hu, .8)] if m < 0 else [letrero("¡LO MATA!", 6.1, m - .25, .85, 32)],
            **(monstruo(1.45 + 5.2 * vuela ** 1.4, 4.35 + 1.4 * sin(pi * min(1, vuela / .7)), .4, .62, boca=.5 + .5 * abs(sin(t * 12)), enojo=-.9, mx=-.8 if hu < 0 else .9, est=.12 * sin(t * 22), gi=.16 * sin(t * 18) if hu < 0 else .5, mi=(-1.3, .5 + .4 * sin(t * 25), .3), md=(1.3, .5 - .4 * sin(t * 25), .3)) if m < 0 and vuela < .9 else {}),
            **tipo(.55, 0, .60, gi=.05 * sin(t * 5) + 1.35 * cae + .10 * sin(t * 13) * z * (1 - cae), boca=.2, enojo=-.6 - .4 * z, mx=.7 if m < 0 else .8 * sin(t * 14), my=.4, verde=.15 * ss(.6, 1.2, g) + .85 * z, ojos=.2 + .8 * z, mi=CAIDOS[0] if m < 0 else (-.45, -.95, .85), md=CAIDOS[1] if hu < 0 or m > 0 else (1.25, .2 + .25 * sin(t * 18), .5)) if m < 0 else tipo(.45, 0, .60, gi=.10 * sin(t * 13) * (1 - cae) + .16 * cae, est=1 - .45 * cae, boca=.2, enojo=-1., mx=.8 * sin(t * 14), my=.4, verde=z, ojos=1. * z, mi=(-.45, -.95, .85), md=(.45, -.95, .85)))
    if i == 17:                                     # el bocado no entra
        e = d - .52; h, es, bo = hip(e, .55, .4); f = max(0, e); a = ss(.05, .42, d); return D(COME, t, (0, 2.9, 8.9), (0, 3.1, 0), SOL, pared=AMAR, a1=(mez(1.6, .85, a) + 2.6 * f, mez(1.9, 2.55, a) + 5.0 * f - 5 * f * f, 1.6, -7 * f), tex=[letrero("¡NO PASA!", 5.75, e, .75, 32)],
            **tipo(0, 0, .74, y=h, est=es, boca=.9 if e < 0 else 1., enojo=.2 if e < 0 else -1., mx=.4 if e < 0 else .9, my=-.4 if e < 0 else .9, ojos=0 if e < 0 else 1., cana=.35, barba=.2, md=lerp((1.2, -1.9, 1.), (.95, -.95, 1.4), a) if e < 0 else ARRIBA[1]))
    if i == 18:                                     # pollo licuado con leche
        k = ss(0, .35, d); r = max(0, d - .55); return D(LICUA, t, (.03 * sin(t * 60) * (r > 0), 3.0, 9.6 - .3 * d), (0, 3.0, 0), SOL, a3=(0, 2.8, t * (1.2 if r else .2), 0), a1=(.05 * sin(t * 47) * (r > 0), .35 + .04 * abs(sin(t * 53)) * (r > 0), 0, mez(.25, 1.35, ss(.5, 1.3, d))), a2=(mez(4.6, 2.45, k) + .25 * sin(t * 13) * (r > 0), r * 15, .3 * sin(t * 11) * (r > 0), .70), tex=[letrero("POLLO", 5.75, d - .02, .9, 22) if d < 1.15 else letrero("¡Y LECHE!", 5.75, d - 1.15, .85, 4)], **FUEGO)
    if i == 19:                                     # puaj
        q = d - .42; ar = q > 0; return D(TOMA, t, (sac(t, q, 4, .15)[0], 2.8, 8.9), (0, 3.0, 0), SOL, a3=(0, 2.8, -t * .3, 0), a2=(.55, 2.05 if not ar else 1.7, 1.45, 0), tex=[letrero("¡PUAJ!", 5.75, q, 1.0, 33)], **MORA,
            **tipo(0, 0, .74, gi=.05 * sin(t * 6) + .10 * sin(t * 31) * ar, est=1 + .05 * sin(t * 25) * ar, boca=.1 if not ar else .75 + .25 * sin(t * 19), enojo=.4 if not ar else -1., mx=.3, my=-.8 if not ar else .8, verde=.95 * ss(-.05, .3, q), ojos=.9 * ar, cana=.5, barba=.35, md=(.75, -1.9, 1.35), mi=CAIDOS[0] if not ar else (-.7, -.75, 1.15)))
    if i == 20:                                     # la lluvia de hipos y el contador
        n = int(420 * ss(0, 1.25, d) ** 1.5 / 7) * 7; h, es, bo = hip(d % .34, .4, .3); return D(LLUVIA, t, (0, 2.9, 10.3), (0, 3.0, 0), SOL, a3=(0, 3., t * .2, 0), a0=(3.4, pop(d), 0, 0), tex=[(f"{n} MILLONES" if n < 420 else "¡420 MILLONES!", 0, 4.95, 1.1, .95 * pop(d) * (1 + .10 * exp(d - 1.25, 6)), 22)], **ORO,
            **tipo(0, 1.0, .46, y=h, est=es, boca=bo, enojo=-1., my=.9, ojos=1., cana=.8, barba=.7, mi=ARRIBA[0], md=ARRIBA[1]))
    if i == 21:                                     # el monstruo gigante
        a = abs(sin(t * 5.2)); sx, sy = .07 * sin(t * 47), .06 * sin(t * 39); z = ss(0, .3, d); return D(RAYF, t, (sx, 2.2 + sy, 10.6 - .25 * d), (0, 3.05, 0), MAL, a3=(0, 3.4, t * .25, 0), tex=[letrero("¿QUIÉN LO FRENA?", 5.95, t - T[21] - .75, .95, 22, 1.3)], **ROJO,
            **monstruo(0, mez(-2, 3.75, pop(d, 9)) + .15 * a, -1.0, 1.62, boca=.65 + .35 * a, enojo=1., my=-.9, est=.08 * sin(t * 10.4), gi=.05 * sin(t * 5), mi=(-1.45, .55 + .3 * sin(t * 6), .5), md=(1.45, .55 + .3 * cos(t * 6), .5)),
            **tipo(.9 * sin(t * 3.4), 2.2, .33, y=.08 * abs(sin(t * 15)), gi=.18 * cos(t * 3.4), paso=t * 16, boca=1., enojo=-1., my=.6, ojos=1., cana=.9, barba=.8, mi=(-1.3, .4 + .4 * sin(t * 20), .3), md=(1.3, .4 - .4 * sin(t * 20), .3)))
    if i == 22:                                     # nadie
        a = abs(sin(t * 13)); sx, sy = sac(t, d, 4, .2); return D(RAYF, t, (sx, 3.0 + sy, 8.6 - .8 * d), (0, 3.0, 0), MAL, a3=(0, 3.0, -t * .6, 0), tex=[letrero("¡NADIE!", 5.05, d, 1.15, 22, 1.4, v=20)], **FUEGO, **monstruo(0, 2.45 + .12 * a, .2, 1.42, boca=.75 + .25 * a, enojo=.8, est=.10 * sin(t * 26), gi=.10 * sin(t * 8), mi=(-1.35, .3 + .2 * a, .5), md=(1.35, .3 + .2 * a, .5)))
    if i == 23:                                     # se aburre y se va
        c = dur * .52
        if d < c: b = ss(.25, .6, d) * (1 - ss(.85, 1.0, d) * .4); return D(PANZA, t, (0, 2.9, 9.0 - .4 * d), (0, 2.8, 0), MAL, a0=(.35, 0, 0, 0), tex=[letrero("QUÉ EMBOLE...", 5.45, d - .12, .8, 22)], **monstruo(0, 1.95, 0, 1.12, boca=.05 + .85 * b, enojo=-.7, mx=.5, my=.8, est=-.12 + .10 * b, gi=.16 + .06 * sin(t * 2), mi=(-.55, -.45 + .3 * b, 1.15), md=(1.35, -.9, .4)))
        u_ = d - c; return D(CAMPO, t, (0, 2.4, 10.4), (0, 2.8, 0), SOL, a0=(.6, 0, 0, 0), tex=[letrero("¡ME VOY!", 5.95, u_, .85)], **monstruo(mez(-.4, 1.35, u_ / max(.1, dur - c)), 1.62 + .16 * abs(sin(t * 11)), .7, .84, boca=.35, enojo=.2, mx=.9, est=.08 * sin(t * 22), gi=.08 * sin(t * 11), lentes=1., valija=1., mi=(-1.35, .3, .3), md=(1.45, -.35, .4)),
            **tipo(-1.25, -.5, .58, boca=1., enojo=-1., mx=.9, my=-.3, ojos=.9, cana=1., barba=1., mi=(-1.05, -2.2, .4), md=(1.25, -1.0, .5)))
    if i == 24:                                     # caradura
        l_ = pop(d - .25, 11); return D(CAMPO, t, (.3 - .4 * d, 2.5, 8.8 - .3 * d), (0, 2.7, 0), SOL, a0=(.6 + 1.2 * d, 0, 0, 0), tex=[letrero("¡CHAU, LOCO!", 5.45, d - .3, .85, 22)], **monstruo(0, 2.35 + .12 * abs(sin(t * 9)), .3, 1.18, boca=.0 if d < .25 else .55 + .2 * sin(t * 10), enojo=.3, mx=0, est=.07 * sin(t * 18), gi=.10 * sin(t * 9), lentes=l_, valija=1., mi=(-1.40, .55 + .30 * sin(t * 17), .4), md=(1.35, -.40, .4)))
    if i in (25, 26):                               # ni idea
        g = t - T[25]; k = pop(t - T[26] + .05, 12) if i == 26 else 0; return D(CIENCIA, t, (.2 - .1 * g, 2.5, 10.2), (0, 2.8, 0), SOL, pared=TURQ_P, a0=(.18 * k + .03 * sin(t * 7), .06 * sin(t * 5), .8 * sin(t * 4), .35 * k - .5 * (1 - k)), tex=[letrero("¿¿¿???", 5.7, g, .9, 22) if i == 25 else letrero("NI IDEA", 5.7, t - T[26] + .05, .95, 32)])
    if i == 27:                                     # libre
        a = abs(sin(t * 8)); return D(FIESTA, t, (0, 2.5, 10.2 - .5 * d), (0, 2.85, 0), SOL, a3=(0, 2.6, t * .6, 0), tex=[letrero("¡LIBRE!", 5.95, d - .25, 1.0, 22)], **CIELO, **tipo(.35 * sin(t * 4), 0, .64, y=.35 * a, gi=.14 * sin(t * 8), paso=t * 8, boca=.9, enojo=-.1, my=.3, cana=1., barba=1., mi=(-1.2, .3 + .3 * sin(t * 16), .3), md=(1.2, .3 - .3 * sin(t * 16), .3)))
    g = t - T[28]; e = t - FIN; w = pop(g - .10, 10); al = ss(.45, .9, g); k = i == 29                              # la lápida, y otra vez el chancho
    c0 = lerp((0, 2.5, 9.6), CAM0[0], ss(-.65, 0, e)); return D(CAMPO, t, (c0[0] + sac(t, g - .12, 6, .2)[0], c0[1], c0[2]), (0, 2.75, 0), OCASO if not k else SOL, a0=(1.0, 0, 0, 0), a1=(0, .2, .6, min(1, max(0, (g - .1) / .6))), a2=(0, 0, .1, 1.12 * w), a3=(0, 2.4, 0, 1. if k else .2),
        tex=[("Q.E.P.D.", 0, 1.75, .50, .36 * w, 71), letrero("SIN HIPO", 5.75, g - .5, .62, 4) if not k else ("", 0, 0, 0, 0)], fg=(.0 + .2 * sin(t * 3), mez(1.6, 3.75, al), -.1 if al < .5 else .3, .62 * al) if al > .04 else O4,
        **(chancho(0, 4.75 - 5.2 * min(0, e), -.75, 1.12, boca=.9, enojo=-.4, my=-.9, gi=.10 * sin((t - FIN) * 24), patas=1.) if k and e > -.55 else {}))
TURQ_P = ((.04, .38, .46), (.10, .55, .60))

# ---------------------------------------------------------------- sonido
def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt, nota = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt, R.nota
    voz = lambda f, d, t, g=.25, sube=1.2, pan=0.: pon(p, vocecita(f, d, r, sube), t, g, pan)
    globo = lambda t, f=420, g=.45: pon(p, plop(f, .15), t, g)
    def hipo(t, g=1., f=330): voz(f, .10, t, .5 * g, 1.9); pon(p, plop(f * 1.6, .09), t + .08, .5 * g); pon(p, desliza(260, 900, .16), t + .02, .22 * g)
    def oinc(t, g=.7, d=.4): x = tt(d); pon(p, R.S.fil(2 * ((np.cumsum(120 * (1 + .35 * np.sin(2 * pi * 24 * x))) / R.SR) % 1) - 1, [200, 1800], "band") * np.sin(pi * x / d) * 1.4, t, g)
    [(hipo(.22 + x, .8), oinc(.30 + x, .4, .2)) for x in (.62, 1.12, 1.55)]
    risa = lambda t, n=5, f=170, g=.3: [voz(f * (1 - .03 * i), .12, t + .15 * i, g, 1.25) for i in range(n)]
    pon(p, desliza(1500, 500, .22), 0, .3); oinc(0, .6, .22); R.golpe(p, .22, 1.2); pon(p, R.splat(200), .23, .9); pon(p, R.crac(), .24, .5); pon(p, boing(120, .6), .3, .5);
    n = 5; q = (T[2] - T[1] + .02) / n; [(hipo(T[1] - .05 + q * k, .7, 300 + 25 * k), pon(p, campana(nota(67 + 3 * k), .3), T[1] + q * k, .16)) for k in range(n)]
    pon(p, desliza(200, 420, .5), T[2], .2); oinc(T[2] + .1, .5); pon(p, desliza(900, 200, .32), T[2] + .57, .3); R.golpe(p, T[2] + .92, .8); hipo(T[3], 1.1); pon(p, boing(200, .6), T[3] + .06, .5); oinc(T[3] + .3, .5, .3)
    m = T[5] - T[4]; [(pon(p, boing(150 + 20 * (k % 2), .3), T[4] - .05 + .33 * k, .5), hipo(T[4] + .33 * k, .45, 260)) for k in range(int(m * .53 / .33) + 1)]; [(hipo(T[4] - .05 + m * .53 + .30 * k, .55), pon(p, boing(260, .2), T[4] + m * .53 + .30 * k + .2, .25)) for k in range(int(m * .47 / .3))]
    [(hipo(T[5] - .05 + .3 * k, .6, 520), globo(T[5] + .3 * k, 500 + 90 * k, .3)) for k in range(3)]; voz(620, .75, T[5] + .85, .3, 1.3)
    [pon(p, bum(.15, 160, 90), T[6] + .30 * k, .35, -.5) for k in range(5)]; pon(p, tic(1), T[7] - .16, .6); pon(p, R.S.trueno(1.2, 1., 7), T[7] - .02, 1.3); R.golpe(p, T[7] - .02, 1.4); pon(p, soplo(.5, 5000, 400, .1), T[7], .5); voz(480, .5, T[7] + .1, .3, 1.5)
    pon(p, desliza(500, 1300, .8), T[7] + .35, .14); pon(p, desliza(1500, 300, .14), T[10] - .10, .35); hipo(T[10], 1.2); pon(p, boing(190, .6), T[10] + .1, .5)
    [pon(p, soplo(.10, 1500, 5000, .4), T[11] + .3 + .11 * k, .28, r.uniform(-.7, .7)) for k in range(26)]; globo(T[11] + .5, 400); R.golpe(p, T[12], .6); R.tada(p, T[12], (72, 76, 79), .13); hipo(T[14], 1.2); pon(p, soplo(.6, 400, 4500, .3), T[14] + .03, .7); pon(p, boing(190, .6), T[14] + .1, .5)
    pon(p, R.S.fil(R.S.ruido(1.9), [3000, 8000], "band") * np.minimum(1, tt(1.9) / .2), T[15] + .5, .16); hu = T[15] + (F[15] - T[15]) * .62; voz(560, .5, hu, .3, 1.6, .5); pon(p, desliza(400, 1500, .45), hu, .22, .6); R.tada(p, hu + .1, (72, 76, 79), .13); [pon(p, bum(.35, 80, 45), T[16] + .28 * k, .6) for k in range(4)]; R.golpe(p, T[16] + 1.2, .8)
    hipo(T[17] + .47, 1.); pon(p, desliza(500, 1500, .35), T[17] + .5, .25); globo(T[17] + .55, 260)
    mo = 1.5; x = tt(mo); pon(p, bum(.2, 300, 150), T[18] + .3, .7); pon(p, R.S.fil(np.sign(np.sin(2 * pi * np.cumsum(np.interp(x, [0, .3, mo], [90, 230, 250])) / R.SR)) + .6 * r.normal(size=len(x)), [150, 3500], "band") * np.minimum(1, x / .05) * np.minimum(1, (mo - x) / .1), T[18] + .5, .32); R.glu(p, T[18] + 1.0, 8, r, .25)
    R.glu(p, T[19], 5, r, .35); pon(p, R.splat(180), T[19] + .4, .7); voz(170, .5, T[19] + .75, .3, .7)
    [hipo(T[20] + .11 * k, .28, r.uniform(240, 620)) for k in range(19)]; pon(p, desliza(200, 1400, 1.2), T[20], .14); R.golpe(p, T[20] + 1.22, .7); R.tada(p, T[20] + 1.22, (67, 72, 76, 79), .16)
    [R.golpe(p, T[21] + .6 * k, .8) for k in range(4)]; x = tt(1.6); pon(p, R.S.fil(2 * ((np.cumsum(62 * (1 + .3 * np.sin(2 * pi * 21 * x))) / R.SR) % 1) - 1, [60, 900], "band") * np.sin(pi * x / 1.6) * 1.5, T[21] + .1, .7); [voz(560, .2, T[21] + .5 + .4 * k, .16, 1.4) for k in range(4)]
    R.golpe(p, T[22], 1.3); risa(T[22] + .15, 6, 150, .35); voz(230, .75, T[23] + .25, .28, .6); c = T[23] - .05 + (T[24] - T[23]) * .52; R.pasos(p, c + .1, 6, .16, .4); globo(c, 480); globo(T[24] + .2, 700, .5); pon(p, campana(nota(88), .5), T[24] + .3, .18); risa(T[24] + .5, 4, 230, .25)
    globo(T[25], 300); [globo(T[25] + .1 + .09 * k, 380 + 60 * k, .3) for k in range(4)]; voz(300, .3, T[26], .25, .7, -.5); voz(240, .3, T[26] + .15, .25, .7, .5); [pon(p, tic(k % 2), T[26] + .5 + .25 * k, .3) for k in range(4)]
    R.tada(p, T[27], (72, 76, 79, 84), .2); [pon(p, plop(r.uniform(500, 1100), .1), T[27] + .13 * k, .3, r.uniform(-.7, .7)) for k in range(9)]; R.golpe(p, T[28] + .08, 1.2); pon(p, campana(nota(52), 1.4), T[28] + .10, .5); pon(p, desliza(600, 1100, .5), T[28] + .5, .12); pon(p, desliza(2200, 1450, .55), FIN - .55, .30); oinc(FIN - .3, .5, .28)

def junta_subs():                                  # que ninguna palabra quede sola en su propio subtítulo
    f = f"{B}/hipo_tiempos.json"; g = json.load(open(f)); o = []
    for x in g:
        if o and len(x) == 1 and not o[-1][-1][0].endswith((".", "!", "?")):
            if len(" ".join(w[0] for w in o[-1] + x)) <= 32: o[-1] += x; continue
            k = 2 if len(o[-1]) > 4 else 1; x = o[-1][-k:] + x; o[-1] = o[-1][:-k]
        o.append(x)
    json.dump(o, open(f, "w"), ensure_ascii=False)
if __name__ == "__main__":
    correr("hipo", cuadro, FIN, VEL, VOZ, efectos, calla=[(T[7] - .15, T[8]), (T[9], T[10] + .3), (T[13], T[14] + .3), (T[22] - .2, T[22] + .1), (T[28] - .1, T[29])])
    if MODO == "voz": junta_subs()
