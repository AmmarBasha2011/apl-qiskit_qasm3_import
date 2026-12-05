"""مولّد تلقائياً — مكتبة qiskit_qasm3_import لـ APL.

مكتبة qiskit_qasm3_import للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qiskit_qasm3_import، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QISKIT_QASM3_IMPORT_FUNCS = {
    "قيسكيت_قاسم_3_يمبورت_أنواع_أبداً": "qiskit_qasm3_import.types.Never",
    "قيسكيت_قاسم_3_يمبورت_أنواع_أبداً_بريتي": "qiskit_qasm3_import.types.Never.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_انجل": "qiskit_qasm3_import.types.Angle",
    "قيسكيت_قاسم_3_يمبورت_أنواع_انجل_بريتي": "qiskit_qasm3_import.types.Angle.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_بيت": "qiskit_qasm3_import.types.Bit",
    "قيسكيت_قاسم_3_يمبورت_أنواع_بيت_اري": "qiskit_qasm3_import.types.BitArray",
    "قيسكيت_قاسم_3_يمبورت_أنواع_بيت_اري_بريتي": "qiskit_qasm3_import.types.BitArray.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_بيت_بريتي": "qiskit_qasm3_import.types.Bit.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_تسلسل": "qiskit_qasm3_import.types.Sequence",
    "قيسكيت_قاسم_3_يمبورت_أنواع_تسلسل_بريتي": "qiskit_qasm3_import.types.Sequence.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_جات": "qiskit_qasm3_import.types.Gate",
    "قيسكيت_قاسم_3_يمبورت_أنواع_جات_بريتي": "qiskit_qasm3_import.types.Gate.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_خطأ": "qiskit_qasm3_import.types.Error",
    "قيسكيت_قاسم_3_يمبورت_أنواع_خطأ_بريتي": "qiskit_qasm3_import.types.Error.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_دوراتيون": "qiskit_qasm3_import.types.Duration",
    "قيسكيت_قاسم_3_يمبورت_أنواع_دوراتيون_بريتي": "qiskit_qasm3_import.types.Duration.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_صحيح": "qiskit_qasm3_import.types.Int",
    "قيسكيت_قاسم_3_يمبورت_أنواع_صحيح_بريتي": "qiskit_qasm3_import.types.Int.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_عشري": "qiskit_qasm3_import.types.Float",
    "قيسكيت_قاسم_3_يمبورت_أنواع_عشري_بريتي": "qiskit_qasm3_import.types.Float.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_كوبيت": "qiskit_qasm3_import.types.Qubit",
    "قيسكيت_قاسم_3_يمبورت_أنواع_كوبيت_اري": "qiskit_qasm3_import.types.QubitArray",
    "قيسكيت_قاسم_3_يمبورت_أنواع_كوبيت_اري_بريتي": "qiskit_qasm3_import.types.QubitArray.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_كوبيت_بريتي": "qiskit_qasm3_import.types.Qubit.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_مدى": "qiskit_qasm3_import.types.Range",
    "قيسكيت_قاسم_3_يمبورت_أنواع_مدى_بريتي": "qiskit_qasm3_import.types.Range.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_منطقي": "qiskit_qasm3_import.types.Bool",
    "قيسكيت_قاسم_3_يمبورت_أنواع_منطقي_بريتي": "qiskit_qasm3_import.types.Bool.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_نوع": "qiskit_qasm3_import.types.Type",
    "قيسكيت_قاسم_3_يمبورت_أنواع_نوع_بريتي": "qiskit_qasm3_import.types.Type.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_هاردوار_كوبيت": "qiskit_qasm3_import.types.HardwareQubit",
    "قيسكيت_قاسم_3_يمبورت_أنواع_هاردوار_كوبيت_بريتي": "qiskit_qasm3_import.types.HardwareQubit.pretty",
    "قيسكيت_قاسم_3_يمبورت_أنواع_وينت": "qiskit_qasm3_import.types.Uint",
    "قيسكيت_قاسم_3_يمبورت_أنواع_وينت_بريتي": "qiskit_qasm3_import.types.Uint.pretty",
    "قيسكيت_قاسم_3_يمبورت_ابي_بارس": "qiskit_qasm3_import.api.parse",
    "قيسكيت_قاسم_3_يمبورت_ابي_كونفيرت": "qiskit_qasm3_import.api.convert",
    "قيسكيت_قاسم_3_يمبورت_بيانات_سكوب": "qiskit_qasm3_import.data.Scope",
    "قيسكيت_قاسم_3_يمبورت_بيانات_سيمبول": "qiskit_qasm3_import.data.Symbol",
    "قيسكيت_قاسم_3_يمبورت_حالة_أضف_دومي_باراميتير_ريفيرينك": "qiskit_qasm3_import.state.add_dummy_parameter_reference",
    "قيسكيت_قاسم_3_يمبورت_حالة_ادريسينج_نمط": "qiskit_qasm3_import.state.AddressingMode",
    "قيسكيت_قاسم_3_يمبورت_حالة_ادريسينج_نمط_ضبط_فيرتوال_نمط": "qiskit_qasm3_import.state.AddressingMode.set_virtual_mode",
    "قيسكيت_قاسم_3_يمبورت_حالة_ادريسينج_نمط_ضبط_فيسيكال_نمط": "qiskit_qasm3_import.state.AddressingMode.set_physical_mode",
    "قيسكيت_قاسم_3_يمبورت_حالة_ادريسينج_نمط_هل_فيسيكال": "qiskit_qasm3_import.state.AddressingMode.is_physical",
    "قيسكيت_قاسم_3_يمبورت_حالة_جات_سكوب": "qiskit_qasm3_import.state.GateScope",
    "قيسكيت_قاسم_3_يمبورت_حالة_حالة": "qiskit_qasm3_import.state.State",
    "قيسكيت_قاسم_3_يمبورت_حالة_حالة_جديد_ويث_جات_سكوب": "qiskit_qasm3_import.state.State.new_with_gate_scope",
    "قيسكيت_قاسم_3_يمبورت_حالة_حالة_جديد_ويث_لوكال_سكوب": "qiskit_qasm3_import.state.State.new_with_local_scope",
    "قيسكيت_قاسم_3_يمبورت_حالة_حالة_فريد_اسم": "qiskit_qasm3_import.state.State.unique_name",
    "قيسكيت_قاسم_3_يمبورت_حالة_سيمبول_تابل": "qiskit_qasm3_import.state.SymbolTable",
    "قيسكيت_قاسم_3_يمبورت_حالة_سيمبول_تابليس": "qiskit_qasm3_import.state.SymbolTables",
    "قيسكيت_قاسم_3_يمبورت_حالة_سيمبول_تابليس_أدرج": "qiskit_qasm3_import.state.SymbolTables.insert",
    "قيسكيت_قاسم_3_يمبورت_حالة_سيمبول_تابليس_اسحب": "qiskit_qasm3_import.state.SymbolTables.pop",
    "قيسكيت_قاسم_3_يمبورت_حالة_سيمبول_تابليس_بوش": "qiskit_qasm3_import.state.SymbolTables.push",
    "قيسكيت_قاسم_3_يمبورت_حالة_سيمبول_تابليس_جلب": "qiskit_qasm3_import.state.SymbolTables.get",
    "قيسكيت_قاسم_3_يمبورت_حالة_سيمبول_تابليس_جلوبالس": "qiskit_qasm3_import.state.SymbolTables.globals",
    "قيسكيت_قاسم_3_يمبورت_حالة_فيسيكال_كوبيت_فهرس": "qiskit_qasm3_import.state.physical_qubit_index",
    "قيسكيت_قاسم_3_يمبورت_حالة_لوكال_سكوب": "qiskit_qasm3_import.state.LocalScope",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_جات_بويلدير": "qiskit_qasm3_import.converter.GateBuilder",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور": "qiskit_qasm3_import.converter.ConvertVisitor",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_جينيريك_فيسيت": "qiskit_qasm3_import.converter.ConvertVisitor.generic_visit",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_IO_ديكلاراتيون": "qiskit_qasm3_import.converter.ConvertVisitor.visit_IODeclaration",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_الياس_ستاتيمينت": "qiskit_qasm3_import.converter.ConvertVisitor.visit_AliasStatement",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_برانتشينج_ستاتيمينت": "qiskit_qasm3_import.converter.ConvertVisitor.visit_BranchingStatement",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_بروجرام": "qiskit_qasm3_import.converter.ConvertVisitor.visit_Program",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_بريك_ستاتيمينت": "qiskit_qasm3_import.converter.ConvertVisitor.visit_BreakStatement",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_بوكس": "qiskit_qasm3_import.converter.ConvertVisitor.visit_Box",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_تأخير_ينستروكتيون": "qiskit_qasm3_import.converter.ConvertVisitor.visit_DelayInstruction",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_تضمين": "qiskit_qasm3_import.converter.ConvertVisitor.visit_Include",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_فور_ين_لوب": "qiskit_qasm3_import.converter.ConvertVisitor.visit_ForInLoop",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كلاسيكال_ديكلاراتيون": "qiskit_qasm3_import.converter.ConvertVisitor.visit_ClassicalDeclaration",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كوانتوم_بارير": "qiskit_qasm3_import.converter.ConvertVisitor.visit_QuantumBarrier",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كوانتوم_جات": "qiskit_qasm3_import.converter.ConvertVisitor.visit_QuantumGate",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كوانتوم_جات_ديفينيتيون": "qiskit_qasm3_import.converter.ConvertVisitor.visit_QuantumGateDefinition",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كوانتوم_ريسيت": "qiskit_qasm3_import.converter.ConvertVisitor.visit_QuantumReset",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كوانتوم_فاس": "qiskit_qasm3_import.converter.ConvertVisitor.visit_QuantumPhase",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كوانتوم_ميسوريمينت_ستاتيمينت": "qiskit_qasm3_import.converter.ConvertVisitor.visit_QuantumMeasurementStatement",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كوبيت_ديكلاراتيون": "qiskit_qasm3_import.converter.ConvertVisitor.visit_QubitDeclaration",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_كونتينوي_ستاتيمينت": "qiskit_qasm3_import.converter.ConvertVisitor.visit_ContinueStatement",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_فيسيت_وهيل_لوب": "qiskit_qasm3_import.converter.ConvertVisitor.visit_WhileLoop",
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_كونفيرت_فيسيتور_كونفيرت": "qiskit_qasm3_import.converter.ConvertVisitor.convert",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_اربط_نوميريك_أنواع": "qiskit_qasm3_import.expression.join_numeric_types",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_اربط_ينتيجير_أنواع": "qiskit_qasm3_import.expression.join_integer_types",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_ريسولف_شرط": "qiskit_qasm3_import.expression.resolve_condition",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير": "qiskit_qasm3_import.expression.ValueResolver",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_جينيريك_فيسيت": "qiskit_qasm3_import.expression.ValueResolver.generic_visit",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_ريسولف": "qiskit_qasm3_import.expression.ValueResolver.resolve",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت": "qiskit_qasm3_import.expression.ValueResolver.visit",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_بولين_ليتيرال": "qiskit_qasm3_import.expression.ValueResolver.visit_BooleanLiteral",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_بيتسترينج_ليتيرال": "qiskit_qasm3_import.expression.ValueResolver.visit_BitstringLiteral",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_بيناري_يكسبريسيون": "qiskit_qasm3_import.expression.ValueResolver.visit_BinaryExpression",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_دوراتيون_ليتيرال": "qiskit_qasm3_import.expression.ValueResolver.visit_DurationLiteral",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_ديسكريت_ضبط": "qiskit_qasm3_import.expression.ValueResolver.visit_DiscreteSet",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_عشري_ليتيرال": "qiskit_qasm3_import.expression.ValueResolver.visit_FloatLiteral",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_فهرس_يكسبريسيون": "qiskit_qasm3_import.expression.ValueResolver.visit_IndexExpression",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_كونكاتيناتيون": "qiskit_qasm3_import.expression.ValueResolver.visit_Concatenation",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_مدى_ديفينيتيون": "qiskit_qasm3_import.expression.ValueResolver.visit_RangeDefinition",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_وناري_يكسبريسيون": "qiskit_qasm3_import.expression.ValueResolver.visit_UnaryExpression",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_يدينتيفير": "qiskit_qasm3_import.expression.ValueResolver.visit_Identifier",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_ينتيجير_ليتيرال": "qiskit_qasm3_import.expression.ValueResolver.visit_IntegerLiteral",
    "قيسكيت_قاسم_3_يمبورت_يكسبريسيون_قيمة_ريسولفير_فيسيت_ينديكسيد_يدينتيفير": "qiskit_qasm3_import.expression.ValueResolver.visit_IndexedIdentifier",
    "قيسكيت_قاسم_3_يمبورت_يكسيبتيونس_ريس_فروم_نود": "qiskit_qasm3_import.exceptions.raise_from_node",
    "قيسكيت_قاسم_3_يمبورت_يكسيبتيونس_كونفيرسيون_خطأ": "qiskit_qasm3_import.exceptions.ConversionError",
}

QISKIT_QASM3_IMPORT_CONSTS = {
    "قيسكيت_قاسم_3_يمبورت_كونفيرتير_TYPE_تشيكينج": "qiskit_qasm3_import.converter.TYPE_CHECKING",
}

IMPORT_MODULES = ['qiskit_qasm3_import', 'qiskit_qasm3_import.api', 'qiskit_qasm3_import.converter', 'qiskit_qasm3_import.data', 'qiskit_qasm3_import.exceptions', 'qiskit_qasm3_import.expression', 'qiskit_qasm3_import.state', 'qiskit_qasm3_import.types']
IMPORT_CHECK = r"(?<![\w.])(?:qiskit_qasm3_import)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QISKIT_QASM3_IMPORT_HELP = [
    "# qiskit_qasm3_import - مكتبة qiskit_qasm3_import للغة APL",
]

_QISKIT_QASM3_IMPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qiskit_qasm3_import_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QISKIT_QASM3_IMPORT_CONSTS:
        return QISKIT_QASM3_IMPORT_CONSTS[word]
    if word in QISKIT_QASM3_IMPORT_FUNCS:
        return QISKIT_QASM3_IMPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QISKIT_QASM3_IMPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QISKIT_QASM3_IMPORT_TOKEN.sub(_qiskit_qasm3_import_replace, text)
