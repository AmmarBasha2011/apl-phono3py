"""مولّد تلقائياً — مكتبة phono3py لـ APL.

مكتبة phono3py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية phono3py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHONO3PY_FUNCS = {
    "فونو_3_بي_ابي_جوينتدوس_فونو_3_بي_جوينت_دوس": "phono3py.api_jointdos.Phono3pyJointDos",
    "فونو_3_بي_ابي_جوينتدوس_فونو_3_بي_جوينت_دوس_شغّل": "phono3py.api_jointdos.Phono3pyJointDos.run",
    "فونو_3_بي_ابي_جوينتدوس_فونو_3_بي_جوينت_دوس_ينيتياليز": "phono3py.api_jointdos.Phono3pyJointDos.initialize",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي": "phono3py.api_phono3py.Phono3py",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_إلى_فونو_3_بي_يامل": "phono3py.api_phono3py.Phono3py.to_phono3py_yaml",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_برودوك_فك_2": "phono3py.api_phono3py.Phono3py.produce_fc2",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_برودوك_فك_3": "phono3py.api_phono3py.Phono3py.produce_fc3",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_جلب_فونون_بيانات": "phono3py.api_phono3py.Phono3py.get_phonon_data",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_جينيرات_ديسبلاسيمينتس": "phono3py.api_phono3py.Phono3py.generate_displacements",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_جينيرات_فك_2_ديسبلاسيمينتس": "phono3py.api_phono3py.Phono3py.generate_fc2_displacements",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_حمّل_فونون_ملب": "phono3py.api_phono3py.Phono3py.load_phonon_mlp",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_حمّل_ملب": "phono3py.api_phono3py.Phono3py.load_mlp",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ديفيلوب_فونون_ملب": "phono3py.api_phono3py.Phono3py.develop_phonon_mlp",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ديفيلوب_ملب": "phono3py.api_phono3py.Phono3py.develop_mlp",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ساف": "phono3py.api_phono3py.Phono3py.save",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ساف_فونون_ملب": "phono3py.api_phono3py.Phono3py.save_phonon_mlp",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ساف_ملب": "phono3py.api_phono3py.Phono3py.save_mlp",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_سيميتريز_فك_2": "phono3py.api_phono3py.Phono3py.symmetrize_fc2",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_سيميتريز_فك_3": "phono3py.api_phono3py.Phono3py.symmetrize_fc3",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_شغّل_ثيرمال_كوندوكتيفيتي": "phono3py.api_phono3py.Phono3py.run_thermal_conductivity",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_شغّل_ريل_سيلف_ينيرجي": "phono3py.api_phono3py.Phono3py.run_real_self_energy",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_شغّل_سبيكترال_فونكتيون": "phono3py.api_phono3py.Phono3py.run_spectral_function",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_شغّل_فونون_سولفير": "phono3py.api_phono3py.Phono3py.run_phonon_solver",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_شغّل_يماج_سيلف_ينيرجي": "phono3py.api_phono3py.Phono3py.run_imag_self_energy",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ضبط_بيرموتاتيون_سيميتري": "phono3py.api_phono3py.Phono3py.set_permutation_symmetry",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ضبط_ترانسلاتيونال_ينفاريانك": "phono3py.api_phono3py.Phono3py.set_translational_invariance",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ضبط_فونون_بيانات": "phono3py.api_phono3py.Phono3py.set_phonon_data",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_كوتوف_فك_3_حسب_زيرو": "phono3py.api_phono3py.Phono3py.cutoff_fc3_by_zero",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_يفالوات_فونون_ملب": "phono3py.api_phono3py.Phono3py.evaluate_phonon_mlp",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_يفالوات_ملب": "phono3py.api_phono3py.Phono3py.evaluate_mlp",
    "فونو_3_بي_ابي_فونو_3_بي_فونو_3_بي_ينيت_ف_ينتيراكتيون": "phono3py.api_phono3py.Phono3py.init_phph_interaction",
    "فونو_3_بي_ابي_فونو_3_بي_يماج_سيلف_ينيرجي_قيم": "phono3py.api_phono3py.ImagSelfEnergyValues",
    "فونو_3_بي_ابي_يسوتوب_فونو_3_بي_يسوتوب": "phono3py.api_isotope.Phono3pyIsotope",
    "فونو_3_بي_ابي_يسوتوب_فونو_3_بي_يسوتوب_شغّل": "phono3py.api_isotope.Phono3pyIsotope.run",
    "فونو_3_بي_ابي_يسوتوب_فونو_3_بي_يسوتوب_ضبط_سيجما": "phono3py.api_isotope.Phono3pyIsotope.set_sigma",
    "فونو_3_بي_ابي_يسوتوب_فونو_3_بي_يسوتوب_ينيت_ديناميكال_ماتريكس": "phono3py.api_isotope.Phono3pyIsotope.init_dynamical_matrix",
    "فونو_3_بي_كوندوكتيفيتي_اوتبوت_كوندوكتيفيتي_LBTE_وريتير": "phono3py.conductivity.output.ConductivityLBTEWriter",
    "فونو_3_بي_كوندوكتيفيتي_اوتبوت_كوندوكتيفيتي_LBTE_وريتير_اكتب_كابا": "phono3py.conductivity.output.ConductivityLBTEWriter.write_kappa",
    "فونو_3_بي_كوندوكتيفيتي_اوتبوت_كوندوكتيفيتي_LBTE_وريتير_اكتب_كوليسيون": "phono3py.conductivity.output.ConductivityLBTEWriter.write_collision",
    "فونو_3_بي_كوندوكتيفيتي_اوتبوت_كوندوكتيفيتي_RTA_وريتير": "phono3py.conductivity.output.ConductivityRTAWriter",
    "فونو_3_بي_كوندوكتيفيتي_اوتبوت_كوندوكتيفيتي_RTA_وريتير_اكتب_جاما": "phono3py.conductivity.output.ConductivityRTAWriter.write_gamma",
    "فونو_3_بي_كوندوكتيفيتي_اوتبوت_كوندوكتيفيتي_RTA_وريتير_اكتب_جاما_ديتيل": "phono3py.conductivity.output.ConductivityRTAWriter.write_gamma_detail",
    "فونو_3_بي_كوندوكتيفيتي_اوتبوت_كوندوكتيفيتي_RTA_وريتير_اكتب_كابا": "phono3py.conductivity.output.ConductivityRTAWriter.write_kappa",
    "فونو_3_بي_كوندوكتيفيتي_بروتوكولس_سكاتيرينج_سولفير": "phono3py.conductivity.protocols.ScatteringSolver",
    "فونو_3_بي_كوندوكتيفيتي_بروتوكولس_سكاتيرينج_سولفير_كومبوت": "phono3py.conductivity.protocols.ScatteringSolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_بروتوكولس_فيلوسيتي_سولفير": "phono3py.conductivity.protocols.VelocitySolver",
    "فونو_3_بي_كوندوكتيفيتي_بروتوكولس_فيلوسيتي_سولفير_كومبوت": "phono3py.conductivity.protocols.VelocitySolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_بروتوكولس_هيت_كاباسيتي_سولفير": "phono3py.conductivity.protocols.HeatCapacitySolver",
    "فونو_3_بي_كوندوكتيفيتي_بروتوكولس_هيت_كاباسيتي_سولفير_كومبوت": "phono3py.conductivity.protocols.HeatCapacitySolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_بويلد_كومبونينتس_بويلد_رتا_كابا_سيتينجس": "phono3py.conductivity.build_components.build_rta_kappa_settings",
    "فونو_3_بي_كوندوكتيفيتي_بويلد_كومبونينتس_بويلد_روت_جريد_بوينتس": "phono3py.conductivity.build_components.build_rot_grid_points",
    "فونو_3_بي_كوندوكتيفيتي_بويلد_كومبونينتس_بويلد_لبت_كابا_سيتينجس": "phono3py.conductivity.build_components.build_lbte_kappa_settings",
    "فونو_3_بي_كوندوكتيفيتي_بويلد_كومبونينتس_فاريانت_كونتيكست": "phono3py.conductivity.build_components.VariantContext",
    "فونو_3_بي_كوندوكتيفيتي_بويلد_كومبونينتس_كابا_سيتينجس": "phono3py.conductivity.build_components.KappaSettings",
    "فونو_3_بي_كوندوكتيفيتي_بويلد_كومبونينتس_كالكولاتور_إعداد": "phono3py.conductivity.build_components.CalculatorConfig",
    "فونو_3_بي_كوندوكتيفيتي_جريد_بوينت_بيانات_جريد_بوينت_اجريجاتيس": "phono3py.conductivity.grid_point_data.GridPointAggregates",
    "فونو_3_بي_كوندوكتيفيتي_جريد_بوينت_بيانات_سكاتيرينج_نتيجة": "phono3py.conductivity.grid_point_data.ScatteringResult",
    "فونو_3_بي_كوندوكتيفيتي_جريد_بوينت_بيانات_فيلوسيتي_نتيجة": "phono3py.conductivity.grid_point_data.VelocityResult",
    "فونو_3_بي_كوندوكتيفيتي_جريد_بوينت_بيانات_كومبوت_يفيكتيف_جاما": "phono3py.conductivity.grid_point_data.compute_effective_gamma",
    "فونو_3_بي_كوندوكتيفيتي_جريد_بوينت_بيانات_هيت_كاباسيتي_نتيجة": "phono3py.conductivity.grid_point_data.HeatCapacityResult",
    "فونو_3_بي_كوندوكتيفيتي_رتا_ينيت_جاما_ملف_ريدير": "phono3py.conductivity.rta_init.GammaFileReader",
    "فونو_3_بي_كوندوكتيفيتي_رتا_ينيت_جاما_ملف_ريدير_ابلي_إلى": "phono3py.conductivity.rta_init.GammaFileReader.apply_to",
    "فونو_3_بي_كوندوكتيفيتي_رتا_ينيت_جاما_ملف_ريدير_اقرأ_كل": "phono3py.conductivity.rta_init.GammaFileReader.read_all",
    "فونو_3_بي_كوندوكتيفيتي_رتا_ينيت_جلب_ثيرمال_كوندوكتيفيتي_RTA": "phono3py.conductivity.rta_init.get_thermal_conductivity_RTA",
    "فونو_3_بي_كوندوكتيفيتي_سكاتيرينج_سولفيرس_RTA_سكاتيرينج_سولفير": "phono3py.conductivity.scattering_solvers.RTAScatteringSolver",
    "فونو_3_بي_كوندوكتيفيتي_سكاتيرينج_سولفيرس_RTA_سكاتيرينج_سولفير_كومبوت": "phono3py.conductivity.scattering_solvers.RTAScatteringSolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_سكاتيرينج_سولفيرس_RTA_سكاتيرينج_سولفير_كومبوت_باتشيد": "phono3py.conductivity.scattering_solvers.RTAScatteringSolver.compute_batched",
    "فونو_3_بي_كوندوكتيفيتي_سكاتيرينج_سولفيرس_شغّل_كوليسيون_عند_جريد_بوينت_روست": "phono3py.conductivity.scattering_solvers.run_collision_at_grid_point_rust",
    "فونو_3_بي_كوندوكتيفيتي_سكاتيرينج_سولفيرس_شغّل_كوليسيون_عند_جريد_بوينتس_باتشيد_روست": "phono3py.conductivity.scattering_solvers.run_collision_at_grid_points_batched_rust",
    "فونو_3_بي_كوندوكتيفيتي_سكاتيرينج_سولفيرس_كومبوت_بولك_باونداري_سكاتيرينج": "phono3py.conductivity.scattering_solvers.compute_bulk_boundary_scattering",
    "فونو_3_بي_كوندوكتيفيتي_سكاتيرينج_سولفيرس_يسوتوب_سكاتيرينج_سولفير": "phono3py.conductivity.scattering_solvers.IsotopeScatteringSolver",
    "فونو_3_بي_كوندوكتيفيتي_سكاتيرينج_سولفيرس_يسوتوب_سكاتيرينج_سولفير_كومبوت": "phono3py.conductivity.scattering_solvers.IsotopeScatteringSolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_فاكتوري_ريجيستير_فاريانت": "phono3py.conductivity.factory.register_variant",
    "فونو_3_بي_كوندوكتيفيتي_فاكتوري_كوندوكتيفيتي_كالكولاتور": "phono3py.conductivity.factory.conductivity_calculator",
    "فونو_3_بي_كوندوكتيفيتي_فيلوسيتي_سولفيرس_جمّع_فيلوسيتي_سولفير": "phono3py.conductivity.velocity_solvers.GroupVelocitySolver",
    "فونو_3_بي_كوندوكتيفيتي_فيلوسيتي_سولفيرس_جمّع_فيلوسيتي_سولفير_كومبوت": "phono3py.conductivity.velocity_solvers.GroupVelocitySolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_فيلوسيتي_سولفيرس_فيلوسيتي_ماتريكس_سولفير": "phono3py.conductivity.velocity_solvers.VelocityMatrixSolver",
    "فونو_3_بي_كوندوكتيفيتي_فيلوسيتي_سولفيرس_فيلوسيتي_ماتريكس_سولفير_كومبوت": "phono3py.conductivity.velocity_solvers.VelocityMatrixSolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_كابا_سولفيرس_LBTE_كابا_سولفير": "phono3py.conductivity.kappa_solvers.LBTEKappaSolver",
    "فونو_3_بي_كوندوكتيفيتي_كابا_سولفيرس_LBTE_كابا_سولفير_ستور": "phono3py.conductivity.kappa_solvers.LBTEKappaSolver.store",
    "فونو_3_بي_كوندوكتيفيتي_كابا_سولفيرس_LBTE_كابا_سولفير_فيناليز": "phono3py.conductivity.kappa_solvers.LBTEKappaSolver.finalize",
    "فونو_3_بي_كوندوكتيفيتي_كابا_سولفيرس_RTA_كابا_سولفير": "phono3py.conductivity.kappa_solvers.RTAKappaSolver",
    "فونو_3_بي_كوندوكتيفيتي_كابا_سولفيرس_RTA_كابا_سولفير_جلب_يكسترا_كابا_اوتبوت": "phono3py.conductivity.kappa_solvers.RTAKappaSolver.get_extra_kappa_output",
    "فونو_3_بي_كوندوكتيفيتي_كابا_سولفيرس_RTA_كابا_سولفير_سجل_كابا": "phono3py.conductivity.kappa_solvers.RTAKappaSolver.log_kappa",
    "فونو_3_بي_كوندوكتيفيتي_كابا_سولفيرس_RTA_كابا_سولفير_فيناليز": "phono3py.conductivity.kappa_solvers.RTAKappaSolver.finalize",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_LBTE_كالكولاتور": "phono3py.conductivity.calculators.LBTECalculator",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_LBTE_كالكولاتور_جلب_فريكوينسيس_كل": "phono3py.conductivity.calculators.LBTECalculator.get_frequencies_all",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_LBTE_كالكولاتور_ضبط_كابا_عند_سيجماس": "phono3py.conductivity.calculators.LBTECalculator.set_kappa_at_sigmas",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_RTA_كالكولاتور": "phono3py.conductivity.calculators.RTACalculator",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_RTA_كالكولاتور_جلب_جاما_N_U": "phono3py.conductivity.calculators.RTACalculator.get_gamma_N_U",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_RTA_كالكولاتور_جلب_جاما_ديتيل_عند_ق": "phono3py.conductivity.calculators.RTACalculator.get_gamma_detail_at_q",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_RTA_كالكولاتور_جلب_يكسترا_جريد_بوينت_اوتبوت": "phono3py.conductivity.calculators.RTACalculator.get_extra_grid_point_output",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_RTA_كالكولاتور_سجل_كابا": "phono3py.conductivity.calculators.RTACalculator.log_kappa",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_RTA_كالكولاتور_ضبط_افيراجيد_ب_ينتيراكتيون": "phono3py.conductivity.calculators.RTACalculator.set_averaged_pp_interaction",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_RTA_كالكولاتور_ضبط_جاما_N_U": "phono3py.conductivity.calculators.RTACalculator.set_gamma_N_U",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_كوندوكتيفيتي_كالكولاتور_أساس": "phono3py.conductivity.calculators.ConductivityCalculatorBase",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_كوندوكتيفيتي_كالكولاتور_أساس_جلب_يكسترا_كابا_اوتبوت": "phono3py.conductivity.calculators.ConductivityCalculatorBase.get_extra_kappa_output",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_كوندوكتيفيتي_كالكولاتور_أساس_سولف": "phono3py.conductivity.calculators.ConductivityCalculatorBase.solve",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_كوندوكتيفيتي_كالكولاتور_أساس_شغّل": "phono3py.conductivity.calculators.ConductivityCalculatorBase.run",
    "فونو_3_بي_كوندوكتيفيتي_كالكولاتورس_كوندوكتيفيتي_كالكولاتور_أساس_كوليكت": "phono3py.conductivity.calculators.ConductivityCalculatorBase.collect",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_إنشاء_كوليسيون_ماتريكس_كيرنيل": "phono3py.conductivity.collision_matrix_kernel.create_collision_matrix_kernel",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_ريدوسيبل_كوليسيون_ماتريكس_كيرنيل": "phono3py.conductivity.collision_matrix_kernel.ReducibleCollisionMatrixKernel",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_ريدوسيبل_كوليسيون_ماتريكس_كيرنيل_ستور": "phono3py.conductivity.collision_matrix_kernel.ReducibleCollisionMatrixKernel.store",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_كوليسيون_ماتريكس_كيرنيل": "phono3py.conductivity.collision_matrix_kernel.CollisionMatrixKernel",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_كوليسيون_ماتريكس_كيرنيل_جلب_مين_دياجونال": "phono3py.conductivity.collision_matrix_kernel.CollisionMatrixKernel.get_main_diagonal",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_كوليسيون_ماتريكس_كيرنيل_ستور": "phono3py.conductivity.collision_matrix_kernel.CollisionMatrixKernel.store",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_كوليسيون_ماتريكس_كيرنيل_سولف_تكرار": "phono3py.conductivity.collision_matrix_kernel.CollisionMatrixKernel.solve_iter",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_يريدوسيبل_كوليسيون_ماتريكس_كيرنيل": "phono3py.conductivity.collision_matrix_kernel.IrreducibleCollisionMatrixKernel",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_يريدوسيبل_كوليسيون_ماتريكس_كيرنيل_ستور": "phono3py.conductivity.collision_matrix_kernel.IrreducibleCollisionMatrixKernel.store",
    "فونو_3_بي_كوندوكتيفيتي_لبت_كوليسيون_سولفير_LBTE_كوليسيون_سولفير": "phono3py.conductivity.lbte_collision_solver.LBTECollisionSolver",
    "فونو_3_بي_كوندوكتيفيتي_لبت_كوليسيون_سولفير_LBTE_كوليسيون_سولفير_كومبوت": "phono3py.conductivity.lbte_collision_solver.LBTECollisionSolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_لبت_كوليسيون_سولفير_LBTE_كوليسيون_نتيجة": "phono3py.conductivity.lbte_collision_solver.LBTECollisionResult",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_جلب_ثيرمال_كوندوكتيفيتي_LBTE": "phono3py.conductivity.lbte_init.get_thermal_conductivity_LBTE",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير": "phono3py.conductivity.lbte_init.CollisionFileReader",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير_اطّلع_تيمبيراتوريس": "phono3py.conductivity.lbte_init.CollisionFileReader.peek_temperatures",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير_اقرأ_تيمبيراتوريس": "phono3py.conductivity.lbte_init.CollisionFileReader.read_temperatures",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير_اقرأ_ينتو": "phono3py.conductivity.lbte_init.CollisionFileReader.read_into",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير_الوكات_ويث_فالباك": "phono3py.conductivity.lbte_init.CollisionFileReader.allocate_with_fallback",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير_تري_فول_ماتريكس": "phono3py.conductivity.lbte_init.CollisionFileReader.try_full_matrix",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير_كوليكت_باند": "phono3py.conductivity.lbte_init.CollisionFileReader.collect_band",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير_كوليكت_جب": "phono3py.conductivity.lbte_init.CollisionFileReader.collect_gp",
    "فونو_3_بي_كوندوكتيفيتي_لبت_ينيت_كوليسيون_ملف_ريدير_كوليكت_ويث_باند_فالباك": "phono3py.conductivity.lbte_init.CollisionFileReader.collect_with_band_fallback",
    "فونو_3_بي_كوندوكتيفيتي_هيت_كاباسيتي_سولفيرس_كومبوت_بولك_كف_ماتريكس": "phono3py.conductivity.heat_capacity_solvers.compute_bulk_cv_matrix",
    "فونو_3_بي_كوندوكتيفيتي_هيت_كاباسيتي_سولفيرس_كومبوت_بولك_نمط_كف": "phono3py.conductivity.heat_capacity_solvers.compute_bulk_mode_cv",
    "فونو_3_بي_كوندوكتيفيتي_هيت_كاباسيتي_سولفيرس_نمط_هيت_كاباسيتي_سولفير": "phono3py.conductivity.heat_capacity_solvers.ModeHeatCapacitySolver",
    "فونو_3_بي_كوندوكتيفيتي_هيت_كاباسيتي_سولفيرس_نمط_هيت_كاباسيتي_سولفير_كومبوت": "phono3py.conductivity.heat_capacity_solvers.ModeHeatCapacitySolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_هيت_كاباسيتي_سولفيرس_هيت_كاباسيتي_ماتريكس_سولفير": "phono3py.conductivity.heat_capacity_solvers.HeatCapacityMatrixSolver",
    "فونو_3_بي_كوندوكتيفيتي_هيت_كاباسيتي_سولفيرس_هيت_كاباسيتي_ماتريكس_سولفير_كومبوت": "phono3py.conductivity.heat_capacity_solvers.HeatCapacityMatrixSolver.compute",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_اكتب_ب_ينتيراكتيون": "phono3py.conductivity.utils.write_pp_interaction",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_بويلد_خيارات": "phono3py.conductivity.utils.build_options",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_جلب_كابا_ستار_وبيراتيونس": "phono3py.conductivity.utils.get_kappa_star_operations",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_جلب_ليتل_كوجراوب_وردير": "phono3py.conductivity.utils.get_little_cogroup_order",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_جلب_مفب": "phono3py.conductivity.utils.get_mfp",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_جلب_ونيت_إلى_وم_K": "phono3py.conductivity.utils.get_unit_to_WmK",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_دياجوناليز_كوليسيون_ماتريكس": "phono3py.conductivity.utils.diagonalize_collision_matrix",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_سجل_سيجما_هيدير": "phono3py.conductivity.utils.log_sigma_header",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_سجل_كابا_رو": "phono3py.conductivity.utils.log_kappa_row",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_سجل_كابا_هيدير": "phono3py.conductivity.utils.log_kappa_header",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_سيليكت_كولمات_سولفير": "phono3py.conductivity.utils.select_colmat_solver",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_شو_جريد_بوينت_فريكوينسيس_جف": "phono3py.conductivity.utils.show_grid_point_frequencies_gv",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_شو_جريد_بوينت_فريكوينسيس_جف_عند_كستار": "phono3py.conductivity.utils.show_grid_point_frequencies_gv_on_kstar",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_شو_جريد_بوينت_هيدير": "phono3py.conductivity.utils.show_grid_point_header",
    "فونو_3_بي_كوندوكتيفيتي_يكسيبتيونس_LBTE_كوليسيون_اقرأ_خطأ": "phono3py.conductivity.exceptions.LBTECollisionReadError",
    "فونو_3_بي_كوندوكتيفيتي_يكسيبتيونس_LBTE_ينبوت_خطأ": "phono3py.conductivity.exceptions.LBTEInputError",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_فاريانت_ريجيستير_ينتيرباند_فاريانت": "phono3py.conductivity.interband_variant.register_interband_variant",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_سولفيرس_ينتير_باند_LBTE_كابا_سولفير": "phono3py.conductivity.interband_kappa_solvers.InterBandLBTEKappaSolver",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_سولفيرس_ينتير_باند_LBTE_كابا_سولفير_جلب_يكسترا_كابا_اوتبوت": "phono3py.conductivity.interband_kappa_solvers.InterBandLBTEKappaSolver.get_extra_kappa_output",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_سولفيرس_ينتير_باند_LBTE_كابا_سولفير_ستور": "phono3py.conductivity.interband_kappa_solvers.InterBandLBTEKappaSolver.store",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_سولفيرس_ينتير_باند_LBTE_كابا_سولفير_فيناليز": "phono3py.conductivity.interband_kappa_solvers.InterBandLBTEKappaSolver.finalize",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_سولفيرس_ينتير_باند_RTA_كابا_سولفير": "phono3py.conductivity.interband_kappa_solvers.InterBandRTAKappaSolver",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_سولفيرس_ينتير_باند_RTA_كابا_سولفير_جلب_يكسترا_كابا_اوتبوت": "phono3py.conductivity.interband_kappa_solvers.InterBandRTAKappaSolver.get_extra_kappa_output",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_سولفيرس_ينتير_باند_RTA_كابا_سولفير_سجل_كابا": "phono3py.conductivity.interband_kappa_solvers.InterBandRTAKappaSolver.log_kappa",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_سولفيرس_ينتير_باند_RTA_كابا_سولفير_فيناليز": "phono3py.conductivity.interband_kappa_solvers.InterBandRTAKappaSolver.finalize",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_فورمولا_كومبوت_ينتيرباند_نمط_كابا_ماتريكس": "phono3py.conductivity.interband_kappa_formula.compute_interband_mode_kappa_matrix",
    "فونو_3_بي_كوندوكتيفيتي_ينتيرباند_كابا_فورمولا_كومبوت_ينتيرباند_ينترا_نمط_كابا": "phono3py.conductivity.interband_kappa_formula.compute_interband_intra_mode_kappa",
    "فونو_3_بي_ملف_IO_اقرأ_ب_فروم_هدف_5": "phono3py.file_IO.read_pp_from_hdf5",
    "فونو_3_بي_ملف_IO_اقرأ_تيمبيراتوريس_فروم_كوليسيون_هدف_5": "phono3py.file_IO.read_temperatures_from_collision_hdf5",
    "فونو_3_بي_ملف_IO_اقرأ_جاما_فروم_هدف_5": "phono3py.file_IO.read_gamma_from_hdf5",
    "فونو_3_بي_ملف_IO_اقرأ_فك_2_فروم_هدف_5": "phono3py.file_IO.read_fc2_from_hdf5",
    "فونو_3_بي_ملف_IO_اقرأ_فك_3_فروم_هدف_5": "phono3py.file_IO.read_fc3_from_hdf5",
    "فونو_3_بي_ملف_IO_اقرأ_فونون_فروم_هدف_5": "phono3py.file_IO.read_phonon_from_hdf5",
    "فونو_3_بي_ملف_IO_اقرأ_كوليسيون_فروم_هدف_5": "phono3py.file_IO.read_collision_from_hdf5",
    "فونو_3_بي_ملف_IO_اقرأ_كوليسيون_فروم_هدف_5_ينتو": "phono3py.file_IO.read_collision_from_hdf5_into",
    "فونو_3_بي_ملف_IO_اكتب_ب_إلى_هدف_5": "phono3py.file_IO.write_pp_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_جاما_ديتيل_إلى_هدف_5": "phono3py.file_IO.write_gamma_detail_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_جريد_ادريس_إلى_هدف_5": "phono3py.file_IO.write_grid_address_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_جوينت_دوس_عند_ت": "phono3py.file_IO.write_joint_dos_at_t",
    "فونو_3_بي_ملف_IO_اكتب_داتاسيتس_إلى_هدف_5": "phono3py.file_IO.write_datasets_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_ديسب_فك_2_يامل": "phono3py.file_IO.write_disp_fc2_yaml",
    "فونو_3_بي_ملف_IO_اكتب_ديسب_فك_3_يامل": "phono3py.file_IO.write_disp_fc3_yaml",
    "فونو_3_بي_ملف_IO_اكتب_ريل_سيلف_ينيرجي_إلى_هدف_5": "phono3py.file_IO.write_real_self_energy_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_ريل_سيلف_ينيرجي_عند_جريد_بوينت": "phono3py.file_IO.write_real_self_energy_at_grid_point",
    "فونو_3_بي_ملف_IO_اكتب_سبيكترال_فونكتيون_إلى_هدف_5": "phono3py.file_IO.write_spectral_function_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_سبيكترال_فونكتيون_عند_جريد_بوينت": "phono3py.file_IO.write_spectral_function_at_grid_point",
    "فونو_3_بي_ملف_IO_اكتب_فك_2_إلى_هدف_5": "phono3py.file_IO.write_fc2_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_فك_3_إلى_هدف_5": "phono3py.file_IO.write_fc3_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_فورسيس_FC2": "phono3py.file_IO.write_FORCES_FC2",
    "فونو_3_بي_ملف_IO_اكتب_فورسيس_FC3": "phono3py.file_IO.write_FORCES_FC3",
    "فونو_3_بي_ملف_IO_اكتب_فول_كوليسيون_ماتريكس": "phono3py.file_IO.write_full_collision_matrix",
    "فونو_3_بي_ملف_IO_اكتب_فونون_إلى_هدف_5": "phono3py.file_IO.write_phonon_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_كابا_إلى_هدف_5": "phono3py.file_IO.write_kappa_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_كوليسيون_إلى_هدف_5": "phono3py.file_IO.write_collision_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_كوليسيون_يجينفالويس_إلى_هدف_5": "phono3py.file_IO.write_collision_eigenvalues_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_ونيتاري_ماتريكس_إلى_هدف_5": "phono3py.file_IO.write_unitary_matrix_to_hdf5",
    "فونو_3_بي_ملف_IO_اكتب_ير_جريد_بوينتس": "phono3py.file_IO.write_ir_grid_points",
    "فونو_3_بي_ملف_IO_اكتب_يماج_سيلف_ينيرجي_عند_جريد_بوينت": "phono3py.file_IO.write_imag_self_energy_at_grid_point",
    "فونو_3_بي_ملف_IO_بارس_ديسب_فك_2_يامل": "phono3py.file_IO.parse_disp_fc2_yaml",
    "فونو_3_بي_ملف_IO_بارس_ديسب_فك_3_يامل": "phono3py.file_IO.parse_disp_fc3_yaml",
    "فونو_3_بي_ملف_IO_بارس_فورسيس_FC2": "phono3py.file_IO.parse_FORCES_FC2",
    "فونو_3_بي_ملف_IO_بارس_فورسيس_FC3": "phono3py.file_IO.parse_FORCES_FC3",
    "فونو_3_بي_ملف_IO_جلب_طول_من_أول_سطر": "phono3py.file_IO.get_length_of_first_line",
    "فونو_3_بي_ملف_IO_جلب_فيلينام_سوفيكس": "phono3py.file_IO.get_filename_suffix",
}

PHONO3PY_CONSTS = {
    "فونو_3_بي_كوندوكتيفيتي_بويلد_كومبونينتس_TYPE_تشيكينج": "phono3py.conductivity.build_components.TYPE_CHECKING",
    "فونو_3_بي_كوندوكتيفيتي_كوليسيون_ماتريكس_كيرنيل_TYPE_تشيكينج": "phono3py.conductivity.collision_matrix_kernel.TYPE_CHECKING",
    "فونو_3_بي_كوندوكتيفيتي_وتيلس_TYPE_تشيكينج": "phono3py.conductivity.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['phono3py', 'phono3py.api_isotope', 'phono3py.api_jointdos', 'phono3py.api_phono3py', 'phono3py.conductivity.build_components', 'phono3py.conductivity.calculators', 'phono3py.conductivity.collision_matrix_kernel', 'phono3py.conductivity.exceptions', 'phono3py.conductivity.factory', 'phono3py.conductivity.grid_point_data', 'phono3py.conductivity.heat_capacity_solvers', 'phono3py.conductivity.interband_kappa_formula', 'phono3py.conductivity.interband_kappa_solvers', 'phono3py.conductivity.interband_variant', 'phono3py.conductivity.kappa_solvers', 'phono3py.conductivity.lbte_collision_solver', 'phono3py.conductivity.lbte_init', 'phono3py.conductivity.output', 'phono3py.conductivity.protocols', 'phono3py.conductivity.rta_init', 'phono3py.conductivity.scattering_solvers', 'phono3py.conductivity.utils', 'phono3py.conductivity.velocity_solvers', 'phono3py.file_IO']
IMPORT_CHECK = r"(?<![\w.])(?:phono3py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHONO3PY_HELP = [
    "# phono3py - مكتبة phono3py للغة APL",
]

_PHONO3PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _phono3py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHONO3PY_CONSTS:
        return PHONO3PY_CONSTS[word]
    if word in PHONO3PY_FUNCS:
        return PHONO3PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHONO3PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHONO3PY_TOKEN.sub(_phono3py_replace, text)
