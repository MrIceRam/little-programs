import fs from "node:fs";
import path from "node:path";
import {
  AlignmentType, Document, Footer, HeadingLevel, ImageRun,
  Math as MathEq, MathFraction, MathRadical, MathRoundBrackets, MathRun,
  MathSubScript, MathSuperScript,
  Packer, PageBreak, PageNumber, Paragraph, ShadingType, Tab, TabStopType,
  Table, TableCell, TableRow, TextRun, WidthType,
} from "docx";

const outputPath = process.argv[2];
if (!outputPath) throw new Error("Usage: node create.js /abs/out.docx");
const outputDir = path.dirname(outputPath);
const imgDir = path.join(outputDir, "img");

const font = { ascii: "Times New Roman", hAnsi: "Times New Roman", cs: "Times New Roman", eastAsia: "SimSun" };
const run = (text, options = {}) => new TextRun({ text, font, size: 28, ...options });
const para = (children, options = {}) => new Paragraph({
  spacing: { after: 100, line: 360 },
  ...options,
  children: Array.isArray(children) ? children : [children],
});
const body = (text, options = {}) =>
  para(run(text), { indent: { firstLine: 709 }, alignment: AlignmentType.JUSTIFIED, ...options });
const bodyM = (parts, options = {}) =>
  para(parts.map(([t, o]) => run(t, o || {})), { indent: { firstLine: 709 }, alignment: AlignmentType.JUSTIFIED, ...options });
const h1 = (text) => para(run(text, { bold: true, color: "000000" }), {
  heading: HeadingLevel.HEADING_1,
  alignment: AlignmentType.CENTER,
  spacing: { before: 200, after: 120, line: 360 },
});
const center = (text, options = {}) =>
  para(run(text, options), { alignment: AlignmentType.CENTER });

/* ---------- math ---------- */
const mr = (t) => new MathRun(t);
const fr = (n, d) => new MathFraction({ numerator: n, denominator: d });
const sp = (b, s) => new MathSuperScript({ children: b, superScript: s });
const sb = (b, s) => new MathSubScript({ children: b, subScript: s });
const sq = (c) => new MathRadical({ children: c });
const rb = (c) => new MathRoundBrackets({ children: c });
const E = (mant, exp) => sp([mr(`${mant}·10`)], [mr(exp)]);
const I1 = () => sb([mr("I")], [mr("1")]);
const I2 = () => sb([mr("I")], [mr("2")]);
const R1 = () => sb([mr("R")], [mr("1")]);
const R2 = () => sb([mr("R")], [mr("2")]);
const C1 = () => sb([mr("C")], [mr("1")]);
const C2 = () => sb([mr("C")], [mr("2")]);
const XC1 = () => sb([mr("X")], [mr("C1")]);
const XC2 = () => sb([mr("X")], [mr("C2")]);
const XV = () => sb([mr("x")], [mr("вых")]);
const XH = () => sb([mr("x")], [mr("вх")]);

const TEXTW = 9355;
const eq = (mathChildren, num) => new Paragraph({
  tabStops: [
    { type: TabStopType.CENTER, position: 4677 },
    { type: TabStopType.RIGHT, position: TEXTW },
  ],
  spacing: { before: 40, after: 40, line: 360 },
  children: [
    new TextRun({ children: [new Tab()] }),
    new MathEq({ children: mathChildren }),
    ...(num ? [new TextRun({ children: [new Tab()] }), run(`(${num})`)] : []),
  ],
});

const fig = (file, widthPx, natW, natH, caption) => [
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 80, after: 40 },
    children: [new ImageRun({
      type: "png",
      data: fs.readFileSync(path.join(imgDir, file)),
      transformation: { width: widthPx, height: Math.round(widthPx * natH / natW) },
    })],
  }),
  para(run(caption, { size: 24 }), { alignment: AlignmentType.CENTER, spacing: { after: 120 } }),
];

/* ---------- cover ---------- */
const coverLine = (left, right) => new Paragraph({
  tabStops: [{ type: TabStopType.RIGHT, position: TEXTW }],
  spacing: { after: 120, line: 360 },
  children: [run(left), new TextRun({ children: [new Tab()] }), run(right)],
});
const gap = (n = 1) => Array.from({ length: n }, () => para(run(""), { spacing: { after: 200 } }));

const cover = [
  center("МИНОБРНАУКИ РОССИИ", { size: 24 }),
  center("Федеральное государственное бюджетное образовательное учреждение", { size: 24 }),
  center("высшего образования", { size: 24 }),
  center("«МИРЭА – Российский технологический университет»", { size: 24 }),
  center("РТУ МИРЭА", { bold: true, size: 32 }),
  ...gap(1),
  center("Институт искусственного интеллекта", { size: 24 }),
  center("(наименование института, филиала)", { size: 20, italics: true }),
  center("Кафедра автоматических систем", { size: 24 }),
  center("(наименование кафедры)", { size: 20, italics: true }),
  ...gap(3),
  center("ПРАКТИЧЕСКОЕ ЗАДАНИЕ № 1", { bold: true, size: 32 }),
  center("по дисциплине «Основы цифровой фильтрации в автоматических системах»", { size: 24 }),
  center("Вариант № 19", { size: 24 }),
  ...gap(3),
  coverLine("Выполнил:", "Оськин Владислав Андреевич"),
  coverLine("Группа:", "КВБО-11-24"),
  coverLine("Проверил:", "Гурьянова Е.О.   ___________"),
  para(run("Работа представлена к защите   «____»___________ 2026 г.")),
  para(run("Работа сдана   «____»___________ 2026 г.")),
  ...gap(2),
  center("Москва 2026", { size: 24 }),
  new Paragraph({ children: [new PageBreak()] }),
];

/* ---------- intro table ---------- */
const widths = [1871, 1871, 1871, 1871, 1871];
const tcell = (children, options = {}) => new TableCell({
  children: [new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { after: 0 },
    children: Array.isArray(children) ? children : [children],
  })],
  margins: { top: 40, bottom: 40, left: 80, right: 80 },
  width: { size: widths[0], type: WidthType.DXA },
  ...options,
});
const th = (main, sub, unit) => tcell(
  [run(main), ...(main ? [new TextRun({ text: sub, font, size: 28, subScript: true })] : []), run(", " + unit)],
  { shading: { type: ShadingType.CLEAR, fill: "F2F2F2" } },
);
const paramTable = new Table({
  width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA },
  columnWidths: widths,
  rows: [
    new TableRow({ children: [
      tcell(run("Параметр"), { shading: { type: ShadingType.CLEAR, fill: "F2F2F2" } }),
      th("R", "1", "Ом"), th("R", "2", "Ом"), th("C", "1", "мкФ"), th("C", "2", "мкФ"),
    ] }),
    new TableRow({ children: [
      tcell(run("Значение")),
      tcell(run("900")), tcell(run("4900")), tcell(run("1,59")), tcell(run("0,36")),
    ] }),
  ],
});

const intro = [
  body("По варианту № 19 задана схема 1 — пассивная двухзвенная RC-цепь (рис. 1). Номиналы элементов приведены в таблице 1. Нагрузка и внутреннее сопротивление генератора не учитываются (холостой ход, идеальный источник напряжения); выходное напряжение V снимается с конденсатора C2.".replace("C2", "C₂")),
  ...fig("scheme1_orig.png", 400, 800, 370, "Рис. 1. Заданная аналоговая пассивная цепь (схема 1)"),
  para(run("Таблица 1 — Параметры элементов схемы 1", { size: 24 }), { alignment: AlignmentType.CENTER, spacing: { after: 60 } }),
  paramTable,
  para(run(""), { spacing: { after: 40 } }),
];

/* ---------- 1.1 ---------- */
const s11 = [
  h1("1.1. УРАВНЕНИЯ ЦЕПИ И ПЕРЕДАТОЧНАЯ ФУНКЦИЯ"),
  bodyM([
    ["Составим уравнения методом контурных токов. Контурные токи I"],
    ["1", { subScript: true }], [" и I"], ["2", { subScript: true }],
    [" направим по часовой стрелке (рис. 2), сопротивления конденсаторов запишем в операторной форме:"],
  ]),
  eq([XC1(), mr(" = "), fr([mr("1")], [C1(), mr("·p")]), mr(";   "), XC2(), mr(" = "), fr([mr("1")], [C2(), mr("·p")])], "1.1"),
  ...fig("scheme.png", 420, 1659, 881, "Рис. 2. Схема цепи с контурными токами"),
  body("По второму закону Кирхгофа для двух контуров:"),
  eq([mr("U = "), I1(), mr("·"), R1(), mr(" + "), rb([I1(), mr(" − "), I2()]), mr("·"), XC1()], "1.2"),
  eq([mr("0 = "), I2(), mr("·"), R2(), mr(" + "), I2(), mr("·"), XC2(), mr(" + "), rb([I2(), mr(" − "), I1()]), mr("·"), XC1()], "1.3"),
  eq([mr("V = "), I2(), mr("·"), XC2()], "1.4"),
  bodyM([
    ["Решая систему (1.2)–(1.4) относительно V (из (1.4) ток I"],
    ["2", { subScript: true }],
    [" = V·p·C"], ["2", { subScript: true }],
    ["), получаем передаточную функцию:"],
  ]),
  eq([mr("W(p) = "), fr([mr("V(p)")], [mr("U(p)")]), mr(" = "), fr([mr("1")], [sp([mr("p")], [mr("2")]), mr("·"), R1(), mr("·"), R2(), mr("·"), C1(), mr("·"), C2(), mr(" + p·"), rb([R1(), mr("·"), C1(), mr(" + "), rb([R1(), mr(" + "), R2()]), mr("·"), C2()]), mr(" + 1")])], "1.5"),
  bodyM([
    ["Подставив номиналы (R"], ["1", { subScript: true }], ["·R"], ["2", { subScript: true }],
    ["·C"], ["1", { subScript: true }], ["·C"], ["2", { subScript: true }],
    [" = 2,5243·10⁻⁶ с²; R"], ["1", { subScript: true }], ["·C"], ["1", { subScript: true }],
    [" + (R"], ["1", { subScript: true }], [" + R"], ["2", { subScript: true }],
    [")·C"], ["2", { subScript: true }], [" = 3,519·10⁻³ с), получаем:"],
  ]),
  eq([mr("W(p) = "), fr([mr("1")], [E("2,5243", "−6"), mr("·"), sp([mr("p")], [mr("2")]), mr(" + "), E("3,519", "−3"), mr("·p + 1")])], "1.6"),
];

/* ---------- 1.2 ---------- */
const s12 = [
  h1("1.2. ДИФФЕРЕНЦИАЛЬНОЕ УРАВНЕНИЕ"),
  bodyM([
    ["По определению W(p) = x"], ["вых", { subScript: true }], ["/x"], ["вх", { subScript: true }],
    [". Домножая на знаменатель и выполняя замену p = d/dt, получаем:"],
  ]),
  eq([E("2,5243", "−6"), mr("·"), fr([sp([mr("d")], [mr("2")]), XV()], [mr("d"), sp([mr("t")], [mr("2")])]), mr(" + "), E("3,519", "−3"), mr("·"), fr([mr("d"), XV()], [mr("dt")]), mr(" + "), XV(), mr("(t) = "), XH(), mr("(t)")], "1.7"),
];

/* ---------- 1.3 ---------- */
const s13 = [
  h1("1.3. ПОЛЮСЫ ПЕРЕДАТОЧНОЙ ФУНКЦИИ"),
  body("Приравняв знаменатель (1.6) к нулю, получим характеристическое уравнение. Его дискриминант:"),
  eq([mr("D = "), sp([rb([E("3,519", "−3")])], [mr("2")]), mr(" − 4·"), E("2,5243", "−6"), mr(" = "), E("2,2862", "−6"), mr(" > 0")], "1.8"),
  eq([sb([mr("p")], [mr("1,2")]), mr(" = "), fr([mr("−"), E("3,519", "−3"), mr(" ± "), sp([mr("D")], [mr("1/2")])], [mr("2·"), E("2,5243", "−6")]), mr("   ⇒   "), sb([mr("p")], [mr("1")]), mr(" ≈ −397,53 "), sp([mr("с")], [mr("−1")]), mr(";  "), sb([mr("p")], [mr("2")]), mr(" ≈ −996,53 "), sp([mr("с")], [mr("−1")])], "1.9"),
  body("Оба полюса вещественные, отрицательные и лежат в левой полуплоскости, поэтому цепь асимптотически устойчива, переходный процесс апериодический. Нулей передаточная функция не имеет. Карта нулей и полюсов — на рис. 3."),
  ...fig("pzmap.png", 390, 1254, 654, "Рис. 3. Карта нулей и полюсов передаточной функции"),
];

/* ---------- 1.4 ---------- */
const DW = () => [sp([rb([mr("1 − "), E("2,5243", "−6"), mr("·"), sp([mr("ω")], [mr("2")])])], [mr("2")]), mr(" + "), sp([rb([E("3,519", "−3"), mr("·ω")])], [mr("2")])];
const s14 = [
  h1("1.4. РАСЧЁТ АЧХ, ФЧХ И ИПФ"),
  body("Комплексная частотная характеристика получается заменой p = jω в (1.6):"),
  eq([mr("W(jω) = "), fr([mr("1")], [rb([mr("1 − "), E("2,5243", "−6"), mr("·"), sp([mr("ω")], [mr("2")])]), mr(" + j·"), E("3,519", "−3"), mr("·ω")])], "1.10"),
  body("АЧХ — модуль, ФЧХ — аргумент КЧХ (с учётом квадранта):"),
  eq([mr("A(ω) = "), fr([mr("1")], [sq(DW())])], "1.11"),
  eq([mr("φ(ω) = −arctg "), rb([fr([E("3,519", "−3"), mr("·ω")], [mr("1 − "), E("2,5243", "−6"), mr("·"), sp([mr("ω")], [mr("2")])])])], "1.12"),
  bodyM([
    ["Для ИПФ разложим W(p) на простые дроби по полюсам p"],
    ["1", { subScript: true }], [" и p"], ["2", { subScript: true }],
    [" и применим обратное преобразование Лапласа:"],
  ]),
  eq([mr("W(p) = "), fr([mr("661,36")], [mr("p + 397,53")]), mr(" − "), fr([mr("661,36")], [mr("p + 996,53")])], "1.13"),
  eq([mr("h(t) = 661,36·"), sp([mr("e")], [mr("−397,53·t")]), mr(" − 661,36·"), sp([mr("e")], [mr("−996,53·t")]), mr(",  t ≥ 0")], "1.14"),
  body("Графики, построенные по аналитическим выражениям (1.11), (1.12), (1.14) и встроенными функциями bode и impulse, приведены на рис. 4–6; кривые полностью совпадают, что подтверждает правильность расчётов."),
  ...fig("achh2.png", 440, 1100, 479, "Рис. 4. АЧХ цепи"),
  ...fig("fchh2.png", 440, 1100, 480, "Рис. 5. ФЧХ цепи"),
  ...fig("ipf2.png", 440, 1100, 480, "Рис. 6. Импульсная переходная функция"),
];

/* ---------- 1.5 ---------- */
const s15 = [
  h1("1.5. ТИП ФИЛЬТРА ПО ЧАСТОТНОЙ ИЗБИРАТЕЛЬНОСТИ"),
  body("АЧХ максимальна на нулевой частоте (A(0) = 1) и монотонно убывает до нуля с ростом частоты со спадом −40 дБ/дек. Следовательно, цепь является фильтром нижних частот (ФНЧ) второго порядка апериодического типа с частотой среза ωс ≈ 351 рад/с (fс ≈ 56 Гц) по уровню 0,707."),
];

/* ---------- sources ---------- */
const sources = [
  h1("СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ"),
  body("Основы компьютерного моделирования радиоэлектронных систем и сигналов : учебное пособие / С. А. Кудряков, Е. В. Соболев, Е. А. Рубцов [и др.]. — Санкт-Петербург : СПБГУ ГА им. А.А. Новикова, 2020. — 301 с. — Текст : электронный // Лань : электронно-библиотечная система. — URL: https://e.lanbook.com/book/179209 (дата обращения: 30.11.2026).", { indent: { firstLine: 0 } }),
];

/* ---------- document ---------- */
const doc = new Document({
  features: { updateFields: false },
  sections: [{
    properties: {
      titlePage: true,
      page: { margin: { top: 1134, bottom: 1134, left: 1701, right: 850 } },
    },
    footers: {
      default: new Footer({
        children: [new Paragraph({
          alignment: AlignmentType.CENTER,
          children: [new TextRun({ children: [PageNumber.CURRENT], font, size: 24 })],
        })],
      }),
      first: new Footer({ children: [para(run(""))] }),
    },
    children: [...cover, ...intro, ...s11, ...s12, ...s13, ...s14, ...s15, ...sources],
  }],
});

fs.writeFileSync(outputPath, await Packer.toBuffer(doc));
