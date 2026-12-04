"""مولّد تلقائياً — مكتبة beniget لـ APL.

مكتبة beniget للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية beniget، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BENIGET_FUNCS = {
    "بينيجيت_بينيجيت_انسيستورس": "beniget.beniget.Ancestors",
    "بينيجيت_بينيجيت_انسيستورس_بارينت": "beniget.beniget.Ancestors.parent",
    "بينيجيت_بينيجيت_انسيستورس_بارينت_ستمت": "beniget.beniget.Ancestors.parentStmt",
    "بينيجيت_بينيجيت_انسيستورس_بارينت_فونكتيون": "beniget.beniget.Ancestors.parentFunction",
    "بينيجيت_بينيجيت_انسيستورس_بارينت_ينستانك": "beniget.beniget.Ancestors.parentInstance",
    "بينيجيت_بينيجيت_انسيستورس_بارينتس": "beniget.beniget.Ancestors.parents",
    "بينيجيت_بينيجيت_انسيستورس_جينيريك_فيسيت": "beniget.beniget.Ancestors.generic_visit",
    "بينيجيت_بينيجيت_بكج": "beniget.beniget.pkg",
    "بينيجيت_بينيجيت_ديف": "beniget.beniget.Def",
    "بينيجيت_بينيجيت_ديف_أضف_وسير": "beniget.beniget.Def.add_user",
    "بينيجيت_بينيجيت_ديف_اسم": "beniget.beniget.Def.name",
    "بينيجيت_بينيجيت_ديف_وس_تشينس": "beniget.beniget.DefUseChains",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_أضف_إلى_ديفينيتيون": "beniget.beniget.DefUseChains.add_to_definition",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_أضف_إلى_لوكالس": "beniget.beniget.DefUseChains.add_to_locals",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_أضف_كلاس_ماجيك": "beniget.beniget.DefUseChains.add_class_magic",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_بروسيس_انوتاتيونس": "beniget.beniget.DefUseChains.process_annotations",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_بروسيس_بودي": "beniget.beniget.DefUseChains.process_body",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_بروسيس_فونكتيونس_بوديس": "beniget.beniget.DefUseChains.process_functions_bodies",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_بروسيس_ونديفس": "beniget.beniget.DefUseChains.process_undefs",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_جلب_انوتاتيون_كونتيكست": "beniget.beniget.DefUseChains.get_annotation_context",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_ديفس": "beniget.beniget.DefUseChains.defs",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_ديفينيتيون_كونتيكست": "beniget.beniget.DefUseChains.DefinitionContext",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_سكوب_كونتيكست": "beniget.beniget.DefUseChains.ScopeContext",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_سويتش_سكوب_كونتيكست": "beniget.beniget.DefUseChains.SwitchScopeContext",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_ضبط_ديفينيتيون": "beniget.beniget.DefUseChains.set_definition",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_ضبط_ور_مدّد_جلوبال": "beniget.beniget.DefUseChains.set_or_extend_global",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فرّغ_تشينس": "beniget.beniget.DefUseChains.dump_chains",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فرّغ_ديفينيتيونس": "beniget.beniget.DefUseChains.dump_definitions",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اتريبوت": "beniget.beniget.DefUseChains.visit_Attribute",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_احذف": "beniget.beniget.DefUseChains.visit_Delete",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_استدعاء": "beniget.beniget.DefUseChains.visit_Call",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اسم": "beniget.beniget.DefUseChains.visit_Name",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اسيجن": "beniget.beniget.DefUseChains.visit_Assign",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اسيرت": "beniget.beniget.DefUseChains.visit_Assert",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اسينك_فور": "beniget.beniget.DefUseChains.visit_AsyncFor",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اسينك_فونكتيون_ديف": "beniget.beniget.DefUseChains.visit_AsyncFunctionDef",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اسينك_ويث": "beniget.beniget.DefUseChains.visit_AsyncWith",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ان_اسيجن": "beniget.beniget.DefUseChains.visit_AnnAssign",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_انوتاتيون": "beniget.beniget.DefUseChains.visit_annotation",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اوج_اسيجن": "beniget.beniget.DefUseChains.visit_AugAssign",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_اويت": "beniget.beniget.DefUseChains.visit_Await",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_بارام_سبيك": "beniget.beniget.DefUseChains.visit_ParamSpec",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_بريك": "beniget.beniget.DefUseChains.visit_Break",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_بين_وب": "beniget.beniget.DefUseChains.visit_BinOp",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_تري": "beniget.beniget.DefUseChains.visit_Try",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_تري_ستار": "beniget.beniget.DefUseChains.visit_TryStar",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_تيمبلات_نص": "beniget.beniget.DefUseChains.visit_TemplateStr",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_جلوبال": "beniget.beniget.DefUseChains.visit_Global",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_جوينيد_نص": "beniget.beniget.DefUseChains.visit_JoinedStr",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_جينيراتور_يكسب": "beniget.beniget.DefUseChains.visit_GeneratorExp",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ديستروكتوريد": "beniget.beniget.DefUseChains.visit_Destructured",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ريبر": "beniget.beniget.DefUseChains.visit_Repr",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ريتورن": "beniget.beniget.DefUseChains.visit_Return",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ريس": "beniget.beniget.DefUseChains.visit_Raise",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ستاريد": "beniget.beniget.DefUseChains.visit_Starred",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_سكيب_انوتاتيون": "beniget.beniget.DefUseChains.visit_skip_annotation",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_سوبسكريبت": "beniget.beniget.DefUseChains.visit_Subscript",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_شريحة": "beniget.beniget.DefUseChains.visit_Slice",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_صف": "beniget.beniget.DefUseChains.visit_Tuple",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ضبط": "beniget.beniget.DefUseChains.visit_Set",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ضبط_كومب": "beniget.beniget.DefUseChains.visit_SetComp",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق": "beniget.beniget.DefUseChains.visit_Match",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق_اس": "beniget.beniget.DefUseChains.visit_MatchAs",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق_تسلسل": "beniget.beniget.DefUseChains.visit_MatchSequence",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق_ستار": "beniget.beniget.DefUseChains.visit_MatchStar",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق_سينجليتون": "beniget.beniget.DefUseChains.visit_MatchSingleton",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق_قيمة": "beniget.beniget.DefUseChains.visit_MatchValue",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق_كلاس": "beniget.beniget.DefUseChains.visit_MatchClass",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق_مابينج": "beniget.beniget.DefUseChains.visit_MatchMapping",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_طابق_ور": "beniget.beniget.DefUseChains.visit_MatchOr",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_فور": "beniget.beniget.DefUseChains.visit_For",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_فورماتيد_قيمة": "beniget.beniget.DefUseChains.visit_FormattedValue",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_فونكتيون_ديف": "beniget.beniget.DefUseChains.visit_FunctionDef",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_قائمة": "beniget.beniget.DefUseChains.visit_List",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_قائمة_كومب": "beniget.beniget.DefUseChains.visit_ListComp",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_قاموس": "beniget.beniget.DefUseChains.visit_Dict",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_قاموس_كومب": "beniget.beniget.DefUseChains.visit_DictComp",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_كلاس_ديف": "beniget.beniget.DefUseChains.visit_ClassDef",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_كومبار": "beniget.beniget.DefUseChains.visit_Compare",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_كومبريهينسيون": "beniget.beniget.DefUseChains.visit_comprehension",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_كونتينوي": "beniget.beniget.DefUseChains.visit_Continue",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_كونستانت": "beniget.beniget.DefUseChains.visit_Constant",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_لامبدا": "beniget.beniget.DefUseChains.visit_Lambda",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_منطقي_وب": "beniget.beniget.DefUseChains.visit_BoolOp",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_مودول": "beniget.beniget.DefUseChains.visit_Module",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ناميد_يكسبر": "beniget.beniget.DefUseChains.visit_NamedExpr",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_نوع_الياس": "beniget.beniget.DefUseChains.visit_TypeAlias",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_نوع_بارامس": "beniget.beniget.DefUseChains.visit_type_params",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_نوع_فار": "beniget.beniget.DefUseChains.visit_TypeVar",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_نوع_فار_صف": "beniget.beniget.DefUseChains.visit_TypeVarTuple",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_نونلوكال": "beniget.beniget.DefUseChains.visit_Nonlocal",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_وناري_وب": "beniget.beniget.DefUseChains.visit_UnaryOp",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_وهيل": "beniget.beniget.DefUseChains.visit_While",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ويث": "beniget.beniget.DefUseChains.visit_With",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ويثيتيم": "beniget.beniget.DefUseChains.visit_withitem",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_يف": "beniget.beniget.DefUseChains.visit_If",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_يف_يكسب": "beniget.beniget.DefUseChains.visit_IfExp",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_يكسبر": "beniget.beniget.DefUseChains.visit_Expr",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_يكسيبت_هاندلير": "beniget.beniget.DefUseChains.visit_ExceptHandler",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_يلد": "beniget.beniget.DefUseChains.visit_Yield",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_يلد_فروم": "beniget.beniget.DefUseChains.visit_YieldFrom",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_يمبورت": "beniget.beniget.DefUseChains.visit_Import",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_يمبورت_فروم": "beniget.beniget.DefUseChains.visit_ImportFrom",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_فيسيت_ينتيربولاتيون": "beniget.beniget.DefUseChains.visit_Interpolation",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_كومبوت_انوتاتيون_ديفس": "beniget.beniget.DefUseChains.compute_annotation_defs",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_كومبوت_ديفس": "beniget.beniget.DefUseChains.compute_defs",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_لوكاتيون": "beniget.beniget.DefUseChains.location",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_لوكوب_مي_فالباك_إلى_جلوبالس": "beniget.beniget.DefUseChains.lookup_may_fallback_to_globals",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_مدّد_جلوبال": "beniget.beniget.DefUseChains.extend_global",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_مدّد_ديفينيتيون": "beniget.beniget.DefUseChains.extend_definition",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_هل_جلوبال": "beniget.beniget.DefUseChains.is_global",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_هل_نونلوكال": "beniget.beniget.DefUseChains.is_nonlocal",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_وارن": "beniget.beniget.DefUseChains.warn",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_ونباوند_يدينتيفير": "beniget.beniget.DefUseChains.unbound_identifier",
    "بينيجيت_بينيجيت_ديف_وس_تشينس_ينفاليد_اسم_لوكوب": "beniget.beniget.DefUseChains.invalid_name_lookup",
    "بينيجيت_بينيجيت_ديف_وسيرس": "beniget.beniget.Def.users",
    "بينيجيت_بينيجيت_ديف_يسديل": "beniget.beniget.Def.isdel",
    "بينيجيت_بينيجيت_كوليكت_فوتور_يمبورتس": "beniget.beniget.collect_future_imports",
    "بينيجيت_بينيجيت_كوليكت_لوكالس": "beniget.beniget.CollectLocals",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_2": "beniget.beniget.collect_locals",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_سكيب": "beniget.beniget.CollectLocals.skip",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_اسم": "beniget.beniget.CollectLocals.visit_Name",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_اسينك_فونكتيون_ديف": "beniget.beniget.CollectLocals.visit_AsyncFunctionDef",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_جلوبال": "beniget.beniget.CollectLocals.visit_Global",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_جينيراتور_يكسب": "beniget.beniget.CollectLocals.visit_GeneratorExp",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_ضبط_كومب": "beniget.beniget.CollectLocals.visit_SetComp",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_فونكتيون_ديف": "beniget.beniget.CollectLocals.visit_FunctionDef",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_قائمة_كومب": "beniget.beniget.CollectLocals.visit_ListComp",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_قاموس_كومب": "beniget.beniget.CollectLocals.visit_DictComp",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_كلاس_ديف": "beniget.beniget.CollectLocals.visit_ClassDef",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_لامبدا": "beniget.beniget.CollectLocals.visit_Lambda",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_نونلوكال": "beniget.beniget.CollectLocals.visit_Nonlocal",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_يمبورت": "beniget.beniget.CollectLocals.visit_Import",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_فيسيت_يمبورت_فروم": "beniget.beniget.CollectLocals.visit_ImportFrom",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_نوع_بارام_سكوب": "beniget.beniget.CollectLocalsTypeParamScope",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_نوع_بارام_سكوب_فيسيت_بارام_سبيك": "beniget.beniget.CollectLocalsTypeParamScope.visit_ParamSpec",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_نوع_بارام_سكوب_فيسيت_نوع_فار": "beniget.beniget.CollectLocalsTypeParamScope.visit_TypeVar",
    "بينيجيت_بينيجيت_كوليكت_لوكالس_نوع_بارام_سكوب_فيسيت_نوع_فار_صف": "beniget.beniget.CollectLocalsTypeParamScope.visit_TypeVarTuple",
    "بينيجيت_بينيجيت_لوكوب_انوتاتيون_اسم_ديفس": "beniget.beniget.lookup_annotation_name_defs",
    "بينيجيت_بينيجيت_نوع_بارام_سكوب": "beniget.beniget.TypeParamScope",
    "بينيجيت_بينيجيت_وس_ديف_تشينس": "beniget.beniget.UseDefChains",
    "بينيجيت_ورديريد_ضبط_ورديريد_ضبط": "beniget.ordered_set.ordered_set",
    "بينيجيت_ورديريد_ضبط_ورديريد_ضبط_أضف": "beniget.ordered_set.ordered_set.add",
    "بينيجيت_ورديريد_ضبط_ورديريد_ضبط_امسح": "beniget.ordered_set.ordered_set.clear",
    "بينيجيت_ورديريد_ضبط_ورديريد_ضبط_تجاهل": "beniget.ordered_set.ordered_set.discard",
    "بينيجيت_ورديريد_ضبط_ورديريد_ضبط_حدّث": "beniget.ordered_set.ordered_set.update",
}

BENIGET_CONSTS = {
    "بينيجيت_ورديريد_ضبط_TYPE_تشيكينج": "beniget.ordered_set.TYPE_CHECKING",
}

IMPORT_MODULES = ['beniget', 'beniget.beniget', 'beniget.ordered_set']
IMPORT_CHECK = r"(?<![\w.])(?:beniget)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BENIGET_HELP = [
    "# beniget - مكتبة beniget للغة APL",
]

_BENIGET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _beniget_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BENIGET_CONSTS:
        return BENIGET_CONSTS[word]
    if word in BENIGET_FUNCS:
        return BENIGET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BENIGET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BENIGET_TOKEN.sub(_beniget_replace, text)
