from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
pics = folder / 'Графики'
pics.mkdir(exist_ok=True)
R1, R2 = 900, 4900
C1, C2 = 1.59e-6, 0.36e-6
A = R1*R2*C1*C2
B = R1*C1 + (R1+R2)*C2
s1, s2 = sorted(np.roots([A, B, 1]), reverse=True)
v = B**2 - 2*A
fc = np.sqrt((np.sqrt(v*v+4*A*A)-v)/(2*A*A))/(2*np.pi)
print('Полюса:', s1, s2, 'Срез, Гц:', fc)

def analog(f):
    s = 2j*np.pi*f
    return 1/(A*s**2 + B*s + 1)

def impulse(t):
    return (np.exp(s1*t)-np.exp(s2*t))/(A*(s1-s2))

def iih(F):
    u, v = np.exp(s1/F), np.exp(s2/F)
    b1 = (u-v)/(F*A*(s1-s2))
    return [0, float(b1), 0], [1, float(-u-v), float(u*v)]

def bilinear(F):
    k = 2*F
    d = A*k*k + B*k + 1
    b = [1/d, 2/d, 1/d]
    a = [1, (2-2*A*k*k)/d, (A*k*k-B*k+1)/d]
    return b, a

def response(f, F, b, a):
    q = np.exp(-2j*np.pi*f/F)
    return (b[0]+b[1]*q+b[2]*q*q)/(1+a[1]*q+a[2]*q*q)

def save(name, y, x='Частота, Гц'):
    plt.xlabel(x)
    plt.ylabel(y)
    plt.grid(alpha=0.4)
    plt.legend()
    plt.tight_layout()
    plt.savefig(pics / (name+'.png'), dpi=180)
    plt.close()

plt.rcParams.update({'figure.figsize': (7.2, 4.3), 'font.size': 12})
plt.axhline(0, color='gray', lw=1)
plt.axvline(0, color='gray', lw=1)
plt.plot([s1, s2], [0, 0], 'rx', ms=12, mew=2, label='Полюса')
for s in (s1, s2):
    plt.annotate(f'{s:.2f}', (s, 0), xytext=(0, 12),
                 textcoords='offset points', ha='center')
plt.xlim(-1100, 80)
save('poles', 'Im s, 1/с', 'Re s, 1/с')

f = np.linspace(0, 350, 1401)
H = analog(f)
plt.plot(f, abs(H), 'r', label='Аналоговая цепь')
save('amp', 'Модуль')
plt.plot(f, np.angle(H, deg=True), 'r', label='Аналоговая цепь')
save('phase', 'Фаза, град')
plt.plot(f, abs(H), 'r', label='АЧХ')
plt.plot([0, fc, fc], [2**-0.5, 2**-0.5, 0], 'k--',
         label=f'Срез {fc:.3f} Гц')
plt.plot(fc, 2**-0.5, 'ko')
plt.xlim(0, 115)
save('cut', 'Модуль')

t = np.linspace(0, 0.022, 501)
plt.plot(t*1000, impulse(t), 'r', label='Обратное преобразование')
# Независимая проверка по свободному движению конденсаторов
M = np.array([[-(1/R1+1/R2)/C1, 1/(R2*C1)],
              [1/(R2*C2), -1/(R2*C2)]])
p, V = np.linalg.eig(M)
c = np.linalg.solve(V, [1/(R1*C1), 0])
h = (V @ (c[:, None]*np.exp(np.outer(p, t))))[1].real
plt.plot(t[::20]*1000, h[::20], 'bo', ms=4, label='По состояниям')
save('imp', 'Импульсный отклик, 1/с', 'Время, мс')

modes = [('ИИХ', 280, iih)]
for F in (280, 560, 840):
    modes.append(('Билинейный', F, bilinear))

f = np.linspace(0, 139.999, 1200)
curves = {}
for i, (name, F, method) in enumerate(modes):
    b, a = method(F)
    title = f'{name}, {F} Гц'
    print(title, 'b =', b, 'a =', a, 'полюса', np.roots(a))
    G = response(f, F, b, a)
    curves[title] = G
    plt.plot(f, abs(analog(f)), 'r', label='Прототип')
    plt.plot(f, abs(G), 'b--', label=title)
    save('a'+str(i), 'Модуль')
    plt.plot(f, np.angle(analog(f), deg=True), 'r', label='Прототип')
    plt.plot(f, np.angle(G, deg=True), 'b--', label=title)
    save('p'+str(i), 'Фаза, град')
    n = np.arange(int(0.022*F)+1)
    y = np.zeros(len(n)+2)
    for k in n:
        x = b[k] if k < 3 else 0
        y[k+2] = x - a[1]*y[k+1] - a[2]*y[k]
    plt.plot(t*1000, impulse(t), 'r', label='Прототип')
    plt.stem(n*1000/F, F*y[2:], basefmt=' ', label=title)
    save('h'+str(i), 'Отклик, 1/с', 'Время, мс')
    lo, hi = 0, F/2
    for j in range(50):
        mid = (lo+hi)/2
        if abs(response(mid, F, b, a)) > abs(G[0])/np.sqrt(2):
            lo = mid
        else:
            hi = mid
    print('Срез:', mid, 'Гц')

plt.plot(f, abs(analog(f)), 'k', label='Прототип')
for title, G in curves.items():
    plt.plot(f, abs(G), '--', label=title)
save('all', 'Модуль')

# Измерения по записям SimInTech на интервале от 4 до 5 с
F = 560
for freq in (10, 55, 120):
    root = folder / 'SimInTech' / ('F'+str(freq))
    def read(key):
        data = np.loadtxt(root / ('Bilinear19_'+key+'.dat'))
        return data[4*F:5*F, 1]

    x, y, w, r = [read(key) for key in 'xywr']
    n = np.arange(F)
    basis = 2j*np.exp(-2j*np.pi*freq*n/F)/F
    X, Y = x @ basis, y @ basis
    H = response(freq, F, *bilinear(F))
    print(freq, 'Гц. Амплитуды:', abs(X), abs(Y))
    print('Фазы:', np.angle(X, deg=True), np.angle(Y, deg=True))
    for z in (Y/X, H):
        print('K и сдвиг фазы:', abs(z), np.angle(z, deg=True))
    print('Разности:', max(abs(y-w)), max(abs(y-r)))
    u = np.linspace(0, 2/freq, 501)
    for z, label in [(X, 'Вход'), (Y, 'Выход')]:
        wave = np.imag(z*np.exp(2j*np.pi*freq*u))
        plt.plot(u*1000, wave, label=label)
    save('sin'+str(freq), 'Напряжение, В', 'Время, мс')

