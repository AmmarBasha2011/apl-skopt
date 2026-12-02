"""مولّد تلقائياً — مكتبة skopt لـ APL.

التحسين البايزي للمعاملات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية skopt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SKOPT_FUNCS = {
    "سكوبت_اكويسيتيون_جاوسيان_اكويسيتيون_1D": "skopt.acquisition.gaussian_acquisition_1D",
    "سكوبت_اكويسيتيون_جاوسيان_بفرس": "skopt.acquisition.gaussian_pvrs",
    "سكوبت_اكويسيتيون_جاوسيان_بي": "skopt.acquisition.gaussian_pi",
    "سكوبت_اكويسيتيون_جاوسيان_لكب": "skopt.acquisition.gaussian_lcb",
    "سكوبت_اكويسيتيون_جاوسيان_ميس": "skopt.acquisition.gaussian_mes",
    "سكوبت_اكويسيتيون_جاوسيان_ي": "skopt.acquisition.gaussian_ei",
    "سكوبت_بلوتس_بارتيال_ديبيندينك": "skopt.plots.partial_dependence",
    "سكوبت_بلوتس_بارتيال_ديبيندينك_1D": "skopt.plots.partial_dependence_1D",
    "سكوبت_بلوتس_بارتيال_ديبيندينك_2D": "skopt.plots.partial_dependence_2D",
    "سكوبت_بلوتس_بلوت_جاوسيان_بروسيس": "skopt.plots.plot_gaussian_process",
    "سكوبت_بلوتس_بلوت_ريجريت": "skopt.plots.plot_regret",
    "سكوبت_بلوتس_بلوت_كونفيرجينك": "skopt.plots.plot_convergence",
    "سكوبت_بلوتس_بلوت_هيستوجرام": "skopt.plots.plot_histogram",
    "سكوبت_بلوتس_بلوت_وبجيكتيف": "skopt.plots.plot_objective",
    "سكوبت_بلوتس_بلوت_وبجيكتيف_2D": "skopt.plots.plot_objective_2D",
    "سكوبت_بلوتس_بلوت_يفالواتيونس": "skopt.plots.plot_evaluations",
    "سكوبت_بينتشماركس_برانين": "skopt.benchmarks.branin",
    "سكوبت_بينتشماركس_بينتش_1": "skopt.benchmarks.bench1",
    "سكوبت_بينتشماركس_بينتش_1_ويث_وقت": "skopt.benchmarks.bench1_with_time",
    "سكوبت_بينتشماركس_بينتش_2": "skopt.benchmarks.bench2",
    "سكوبت_بينتشماركس_بينتش_3": "skopt.benchmarks.bench3",
    "سكوبت_بينتشماركس_بينتش_4": "skopt.benchmarks.bench4",
    "سكوبت_بينتشماركس_بينتش_5": "skopt.benchmarks.bench5",
    "سكوبت_بينتشماركس_هارت_6": "skopt.benchmarks.hart6",
    "سكوبت_سامبلير_أساس_ينيتيال_بوينت_جينيراتور": "skopt.sampler.base.InitialPointGenerator",
    "سكوبت_سامبلير_أساس_ينيتيال_بوينت_جينيراتور_جينيرات": "skopt.sampler.base.InitialPointGenerator.generate",
    "سكوبت_سامبلير_أساس_ينيتيال_بوينت_جينيراتور_ضبط_بارامس": "skopt.sampler.base.InitialPointGenerator.set_params",
    "سكوبت_سامبلير_جريد_جريد": "skopt.sampler.grid.Grid",
    "سكوبت_سامبلير_جريد_جريد_جينيرات": "skopt.sampler.grid.Grid.generate",
    "سكوبت_سامبلير_سوبول_سوبول": "skopt.sampler.sobol.Sobol",
    "سكوبت_سامبلير_سوبول_سوبول_جينيرات": "skopt.sampler.sobol.Sobol.generate",
    "سكوبت_سامبلير_سوبول_سوبول_ينيت": "skopt.sampler.sobol.Sobol.init",
    "سكوبت_سامبلير_لهس_لهس": "skopt.sampler.lhs.Lhs",
    "سكوبت_سامبلير_لهس_لهس_جينيرات": "skopt.sampler.lhs.Lhs.generate",
    "سكوبت_سامبلير_هالتون_هالتون": "skopt.sampler.halton.Halton",
    "سكوبت_سامبلير_هالتون_هالتون_جينيرات": "skopt.sampler.halton.Halton.generate",
    "سكوبت_سامبلير_هاميرسلي_هاميرسلي": "skopt.sampler.hammersly.Hammersly",
    "سكوبت_سامبلير_هاميرسلي_هاميرسلي_جينيرات": "skopt.sampler.hammersly.Hammersly.generate",
    "سكوبت_سباك_ترانسفورميرس_بيبيلين": "skopt.space.transformers.Pipeline",
    "سكوبت_سباك_ترانسفورميرس_بيبيلين_ترانسفورم": "skopt.space.transformers.Pipeline.transform",
    "سكوبت_سباك_ترانسفورميرس_بيبيلين_فيت": "skopt.space.transformers.Pipeline.fit",
    "سكوبت_سباك_ترانسفورميرس_بيبيلين_ينفيرس_ترانسفورم": "skopt.space.transformers.Pipeline.inverse_transform",
    "سكوبت_سباك_ترانسفورميرس_ترانسفورمير": "skopt.space.transformers.Transformer",
    "سكوبت_سباك_ترانسفورميرس_ترانسفورمير_ترانسفورم": "skopt.space.transformers.Transformer.transform",
    "سكوبت_سباك_ترانسفورميرس_ترانسفورمير_فيت": "skopt.space.transformers.Transformer.fit",
    "سكوبت_سباك_ترانسفورميرس_ترانسفورمير_ينفيرس_ترانسفورم": "skopt.space.transformers.Transformer.inverse_transform",
    "سكوبت_سباك_ترانسفورميرس_سجل_N": "skopt.space.transformers.LogN",
    "سكوبت_سباك_ترانسفورميرس_سجل_N_ترانسفورم": "skopt.space.transformers.LogN.transform",
    "سكوبت_سباك_ترانسفورميرس_سجل_N_ينفيرس_ترانسفورم": "skopt.space.transformers.LogN.inverse_transform",
    "سكوبت_سباك_ترانسفورميرس_كاتيجوريكال_ينكودير": "skopt.space.transformers.CategoricalEncoder",
    "سكوبت_سباك_ترانسفورميرس_كاتيجوريكال_ينكودير_ترانسفورم": "skopt.space.transformers.CategoricalEncoder.transform",
    "سكوبت_سباك_ترانسفورميرس_كاتيجوريكال_ينكودير_فيت": "skopt.space.transformers.CategoricalEncoder.fit",
    "سكوبت_سباك_ترانسفورميرس_كاتيجوريكال_ينكودير_ينفيرس_ترانسفورم": "skopt.space.transformers.CategoricalEncoder.inverse_transform",
    "سكوبت_سباك_ترانسفورميرس_لابيل_ينكودير": "skopt.space.transformers.LabelEncoder",
    "سكوبت_سباك_ترانسفورميرس_لابيل_ينكودير_ترانسفورم": "skopt.space.transformers.LabelEncoder.transform",
    "سكوبت_سباك_ترانسفورميرس_لابيل_ينكودير_فيت": "skopt.space.transformers.LabelEncoder.fit",
    "سكوبت_سباك_ترانسفورميرس_لابيل_ينكودير_ينفيرس_ترانسفورم": "skopt.space.transformers.LabelEncoder.inverse_transform",
    "سكوبت_سباك_ترانسفورميرس_نص_ينكودير": "skopt.space.transformers.StringEncoder",
    "سكوبت_سباك_ترانسفورميرس_نص_ينكودير_ترانسفورم": "skopt.space.transformers.StringEncoder.transform",
    "سكوبت_سباك_ترانسفورميرس_نص_ينكودير_فيت": "skopt.space.transformers.StringEncoder.fit",
    "سكوبت_سباك_ترانسفورميرس_نص_ينكودير_ينفيرس_ترانسفورم": "skopt.space.transformers.StringEncoder.inverse_transform",
    "سكوبت_سباك_ترانسفورميرس_نورماليز": "skopt.space.transformers.Normalize",
    "سكوبت_سباك_ترانسفورميرس_نورماليز_ترانسفورم": "skopt.space.transformers.Normalize.transform",
    "سكوبت_سباك_ترانسفورميرس_نورماليز_ينفيرس_ترانسفورم": "skopt.space.transformers.Normalize.inverse_transform",
    "سكوبت_سباك_ترانسفورميرس_يدينتيتي": "skopt.space.transformers.Identity",
    "سكوبت_سباك_ترانسفورميرس_يدينتيتي_ترانسفورم": "skopt.space.transformers.Identity.transform",
    "سكوبت_سباك_ترانسفورميرس_يدينتيتي_ينفيرس_ترانسفورم": "skopt.space.transformers.Identity.inverse_transform",
    "سكوبت_سباك_سباك_تشيك_ديمينسيون": "skopt.space.space.check_dimension",
    "سكوبت_سباك_سباك_ديمينسيون": "skopt.space.space.Dimension",
    "سكوبت_سباك_سباك_ديمينسيون_ترانسفورم": "skopt.space.space.Dimension.transform",
    "سكوبت_سباك_سباك_ديمينسيون_رفس": "skopt.space.space.Dimension.rvs",
    "سكوبت_سباك_سباك_ديمينسيون_ضبط_ترانسفورمير": "skopt.space.space.Dimension.set_transformer",
    "سكوبت_سباك_سباك_ديمينسيون_ينفيرس_ترانسفورم": "skopt.space.space.Dimension.inverse_transform",
    "سكوبت_سباك_سباك_ريل": "skopt.space.space.Real",
    "سكوبت_سباك_سباك_ريل_ديستانك": "skopt.space.space.Real.distance",
    "سكوبت_سباك_سباك_ريل_ضبط_ترانسفورمير": "skopt.space.space.Real.set_transformer",
    "سكوبت_سباك_سباك_ريل_ينفيرس_ترانسفورم": "skopt.space.space.Real.inverse_transform",
    "سكوبت_سباك_سباك_سباك": "skopt.space.space.Space",
    "سكوبت_سباك_سباك_سباك_ترانسفورم": "skopt.space.space.Space.transform",
    "سكوبت_سباك_سباك_سباك_جلب_ترانسفورمير": "skopt.space.space.Space.get_transformer",
    "سكوبت_سباك_سباك_سباك_ديستانك": "skopt.space.space.Space.distance",
    "سكوبت_سباك_سباك_سباك_رفس": "skopt.space.space.Space.rvs",
    "سكوبت_سباك_سباك_سباك_ضبط_ترانسفورمير": "skopt.space.space.Space.set_transformer",
    "سكوبت_سباك_سباك_سباك_ضبط_ترانسفورمير_حسب_نوع": "skopt.space.space.Space.set_transformer_by_type",
    "سكوبت_سباك_سباك_سباك_فروم_دف": "skopt.space.space.Space.from_df",
    "سكوبت_سباك_سباك_سباك_فروم_يامل": "skopt.space.space.Space.from_yaml",
    "سكوبت_سباك_سباك_سباك_ينفيرس_ترانسفورم": "skopt.space.space.Space.inverse_transform",
    "سكوبت_سباك_سباك_كاتيجوريكال": "skopt.space.space.Categorical",
    "سكوبت_سباك_سباك_كاتيجوريكال_ديستانك": "skopt.space.space.Categorical.distance",
    "سكوبت_سباك_سباك_كاتيجوريكال_رفس": "skopt.space.space.Categorical.rvs",
    "سكوبت_سباك_سباك_كاتيجوريكال_ضبط_ترانسفورمير": "skopt.space.space.Categorical.set_transformer",
    "سكوبت_سباك_سباك_كاتيجوريكال_ينفيرس_ترانسفورم": "skopt.space.space.Categorical.inverse_transform",
    "سكوبت_سباك_سباك_ينتيجير": "skopt.space.space.Integer",
    "سكوبت_سباك_سباك_ينتيجير_ديستانك": "skopt.space.space.Integer.distance",
    "سكوبت_سباك_سباك_ينتيجير_ضبط_ترانسفورمير": "skopt.space.space.Integer.set_transformer",
    "سكوبت_سباك_سباك_ينتيجير_ينفيرس_ترانسفورم": "skopt.space.space.Integer.inverse_transform",
    "سكوبت_سيرتشكف_بيس_سيرتش_CV": "skopt.searchcv.BayesSearchCV",
    "سكوبت_سيرتشكف_بيس_سيرتش_CV_ضبط_فيت_ريكويست": "skopt.searchcv.BayesSearchCV.set_fit_request",
    "سكوبت_سيرتشكف_بيس_سيرتش_CV_فيت": "skopt.searchcv.BayesSearchCV.fit",
    "سكوبت_شو_فيرسيونس": "skopt.show_versions",
    "سكوبت_كالباكس_تشيك_رد_نداء": "skopt.callbacks.check_callback",
    "سكوبت_كالباكس_تشيكبوينت_سافير": "skopt.callbacks.CheckpointSaver",
    "سكوبت_كالباكس_تشيكبوينت_سافير_حمّل": "skopt.callbacks.CheckpointSaver.load",
    "سكوبت_كالباكس_تيمير_رد_نداء": "skopt.callbacks.TimerCallback",
    "سكوبت_كالباكس_ثريشولد_ستوبير": "skopt.callbacks.ThresholdStopper",
    "سكوبت_كالباكس_ستد_ستوبير": "skopt.callbacks.StdStopper",
    "سكوبت_كالباكس_فرق_X_ستوبير": "skopt.callbacks.DeltaXStopper",
    "سكوبت_كالباكس_فرق_Y_ستوبير": "skopt.callbacks.DeltaYStopper",
    "سكوبت_كالباكس_فيربوس_رد_نداء": "skopt.callbacks.VerboseCallback",
    "سكوبت_كالباكس_موعد_نهائي_ستوبير": "skopt.callbacks.DeadlineStopper",
    "سكوبت_كالباكس_هولو_يتيراتيونس_ستوبير": "skopt.callbacks.HollowIterationsStopper",
    "سكوبت_كالباكس_يرلي_ستوبير": "skopt.callbacks.EarlyStopper",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور": "skopt.learning.gaussian_process.gpr.GaussianProcessRegressor",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور_بريديكت": "skopt.learning.gaussian_process.gpr.GaussianProcessRegressor.predict",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور_ضبط_بريديكت_ريكويست": "skopt.learning.gaussian_process.gpr.GaussianProcessRegressor.set_predict_request",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور_ضبط_سكور_ريكويست": "skopt.learning.gaussian_process.gpr.GaussianProcessRegressor.set_score_request",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور_فيت": "skopt.learning.gaussian_process.gpr.GaussianProcessRegressor.fit",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_RBF": "skopt.learning.gaussian_process.kernels.RBF",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_RBF_جرادينت_كس": "skopt.learning.gaussian_process.kernels.RBF.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_جداء_نقطي": "skopt.learning.gaussian_process.kernels.DotProduct",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_جداء_نقطي_جرادينت_كس": "skopt.learning.gaussian_process.kernels.DotProduct.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_راتيونال_كوادراتيك": "skopt.learning.gaussian_process.kernels.RationalQuadratic",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_راتيونال_كوادراتيك_جرادينت_كس": "skopt.learning.gaussian_process.kernels.RationalQuadratic.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_ضرب": "skopt.learning.gaussian_process.kernels.Product",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_ضرب_جرادينت_كس": "skopt.learning.gaussian_process.kernels.Product.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_كونستانت_كيرنيل": "skopt.learning.gaussian_process.kernels.ConstantKernel",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_كونستانت_كيرنيل_جرادينت_كس": "skopt.learning.gaussian_process.kernels.ConstantKernel.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_كيرنيل": "skopt.learning.gaussian_process.kernels.Kernel",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_كيرنيل_جرادينت_كس": "skopt.learning.gaussian_process.kernels.Kernel.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_ماتيرن": "skopt.learning.gaussian_process.kernels.Matern",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_ماتيرن_جرادينت_كس": "skopt.learning.gaussian_process.kernels.Matern.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_مجموع": "skopt.learning.gaussian_process.kernels.Sum",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_مجموع_جرادينت_كس": "skopt.learning.gaussian_process.kernels.Sum.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_هامينج_كيرنيل": "skopt.learning.gaussian_process.kernels.HammingKernel",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_وهيت_كيرنيل": "skopt.learning.gaussian_process.kernels.WhiteKernel",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_وهيت_كيرنيل_جرادينت_كس": "skopt.learning.gaussian_process.kernels.WhiteKernel.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_يكسب_سين_سكواريد": "skopt.learning.gaussian_process.kernels.ExpSineSquared",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_يكسب_سين_سكواريد_جرادينت_كس": "skopt.learning.gaussian_process.kernels.ExpSineSquared.gradient_x",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_يكسبونينتياتيون": "skopt.learning.gaussian_process.kernels.Exponentiation",
    "سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_يكسبونينتياتيون_جرادينت_كس": "skopt.learning.gaussian_process.kernels.Exponentiation.gradient_x",
    "سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور": "skopt.learning.gbrt.GradientBoostingQuantileRegressor",
    "سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور_بريديكت": "skopt.learning.gbrt.GradientBoostingQuantileRegressor.predict",
    "سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور_ضبط_بريديكت_ريكويست": "skopt.learning.gbrt.GradientBoostingQuantileRegressor.set_predict_request",
    "سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور_ضبط_سكور_ريكويست": "skopt.learning.gbrt.GradientBoostingQuantileRegressor.set_score_request",
    "سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور_فيت": "skopt.learning.gbrt.GradientBoostingQuantileRegressor.fit",
    "سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور": "skopt.learning.forest.RandomForestRegressor",
    "سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور_بريديكت": "skopt.learning.forest.RandomForestRegressor.predict",
    "سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور_ضبط_بريديكت_ريكويست": "skopt.learning.forest.RandomForestRegressor.set_predict_request",
    "سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور_ضبط_سكور_ريكويست": "skopt.learning.forest.RandomForestRegressor.set_score_request",
    "سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور_ضبط_فيت_ريكويست": "skopt.learning.forest.RandomForestRegressor.set_fit_request",
    "سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور": "skopt.learning.forest.ExtraTreesRegressor",
    "سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور_بريديكت": "skopt.learning.forest.ExtraTreesRegressor.predict",
    "سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور_ضبط_بريديكت_ريكويست": "skopt.learning.forest.ExtraTreesRegressor.set_predict_request",
    "سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور_ضبط_سكور_ريكويست": "skopt.learning.forest.ExtraTreesRegressor.set_score_request",
    "سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور_ضبط_فيت_ريكويست": "skopt.learning.forest.ExtraTreesRegressor.set_fit_request",
    "سكوبت_وبتيميزير_أساس_أساس_مينيميز": "skopt.optimizer.base.base_minimize",
    "سكوبت_وبتيميزير_جب_جب_مينيميز": "skopt.optimizer.gp.gp_minimize",
    "سكوبت_وبتيميزير_جبرت_جبرت_مينيميز": "skopt.optimizer.gbrt.gbrt_minimize",
    "سكوبت_وبتيميزير_دومي_دومي_مينيميز": "skopt.optimizer.dummy.dummy_minimize",
    "سكوبت_وبتيميزير_فوريست_فوريست_مينيميز": "skopt.optimizer.forest.forest_minimize",
    "سكوبت_وبتيميزير_وبتيميزير_وبتيميزير": "skopt.optimizer.optimizer.Optimizer",
    "سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_اسك": "skopt.optimizer.optimizer.Optimizer.ask",
    "سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_انسخ": "skopt.optimizer.optimizer.Optimizer.copy",
    "سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_تيل": "skopt.optimizer.optimizer.Optimizer.tell",
    "سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_جلب_نتيجة": "skopt.optimizer.optimizer.Optimizer.get_result",
    "سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_حدّث_التالي": "skopt.optimizer.optimizer.Optimizer.update_next",
    "سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_شغّل": "skopt.optimizer.optimizer.Optimizer.run",
    "سكوبت_وتيلس_إنشاء_نتيجة": "skopt.utils.create_result",
    "سكوبت_وتيلس_بوينت_اسديكت": "skopt.utils.point_asdict",
    "سكوبت_وتيلس_بوينت_اسليست": "skopt.utils.point_aslist",
    "سكوبت_وتيلس_تشيك_ديمينسيون_ناميس": "skopt.utils.check_dimension_names",
    "سكوبت_وتيلس_تشيك_قائمة_أنواع": "skopt.utils.check_list_types",
    "سكوبت_وتيلس_تشيك_كس_ين_سباك": "skopt.utils.check_x_in_space",
    "سكوبت_وتيلس_حمّل": "skopt.utils.load",
    "سكوبت_وتيلس_ديمينسيونس_اسليست": "skopt.utils.dimensions_aslist",
    "سكوبت_وتيلس_فرّغ": "skopt.utils.dump",
    "سكوبت_وتيلس_كوك_يستيماتور": "skopt.utils.cook_estimator",
    "سكوبت_وتيلس_كوك_ينيتيال_بوينت_جينيراتور": "skopt.utils.cook_initial_point_generator",
    "سكوبت_وتيلس_نورماليز_ديمينسيونس": "skopt.utils.normalize_dimensions",
    "سكوبت_وتيلس_هل_2_دليستليك": "skopt.utils.is_2Dlistlike",
    "سكوبت_وتيلس_هل_ليستليك": "skopt.utils.is_listlike",
    "سكوبت_وتيلس_وس_ناميد_ارجس": "skopt.utils.use_named_args",
    "سكوبت_وتيلس_يفال_كالباكس": "skopt.utils.eval_callbacks",
    "سكوبت_وتيلس_يكسبيكتيد_مينيموم": "skopt.utils.expected_minimum",
    "سكوبت_وتيلس_يكسبيكتيد_مينيموم_عشوائي_سامبلينج": "skopt.utils.expected_minimum_random_sampling",
    "سكوبت_وتيلس_يملك_جرادينتس": "skopt.utils.has_gradients",
}

SKOPT_CONSTS = {
}

IMPORT_MODULES = ['skopt', 'skopt.acquisition', 'skopt.benchmarks', 'skopt.callbacks', 'skopt.learning.forest', 'skopt.learning.gaussian_process.gpr', 'skopt.learning.gaussian_process.kernels', 'skopt.learning.gbrt', 'skopt.optimizer.base', 'skopt.optimizer.dummy', 'skopt.optimizer.forest', 'skopt.optimizer.gbrt', 'skopt.optimizer.gp', 'skopt.optimizer.optimizer', 'skopt.plots', 'skopt.sampler.base', 'skopt.sampler.grid', 'skopt.sampler.halton', 'skopt.sampler.hammersly', 'skopt.sampler.lhs', 'skopt.sampler.sobol', 'skopt.searchcv', 'skopt.space.space', 'skopt.space.transformers', 'skopt.utils']
IMPORT_CHECK = r"(?<![\w.])(?:skopt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SKOPT_HELP = [
    "# skopt - التحسين البايزي للمعاملات",
]

_SKOPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _skopt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SKOPT_CONSTS:
        return SKOPT_CONSTS[word]
    if word in SKOPT_FUNCS:
        return SKOPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SKOPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SKOPT_TOKEN.sub(_skopt_replace, text)
