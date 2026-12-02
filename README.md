# مكتبة skopt للغة APL

التحسين البايزي للمعاملات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `skopt`.

## التثبيت

```
عمار مكتبة تحميل skopt
```

أو من داخل مشروعك:

```apl
استورد skopt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `skopt`، فلازم تكون متسطبة:

```
pip install scikit-optimize
```

## الكلمات اللي بتضيفها

**186 عنصراً عربياً** (الدوال: 186، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكوبت_اكويسيتيون_جاوسيان_اكويسيتيون_1D` | `skopt.acquisition.gaussian_acquisition_1D` | دالة |
| `سكوبت_اكويسيتيون_جاوسيان_بفرس` | `skopt.acquisition.gaussian_pvrs` | دالة |
| `سكوبت_اكويسيتيون_جاوسيان_بي` | `skopt.acquisition.gaussian_pi` | دالة |
| `سكوبت_اكويسيتيون_جاوسيان_لكب` | `skopt.acquisition.gaussian_lcb` | دالة |
| `سكوبت_اكويسيتيون_جاوسيان_ميس` | `skopt.acquisition.gaussian_mes` | دالة |
| `سكوبت_اكويسيتيون_جاوسيان_ي` | `skopt.acquisition.gaussian_ei` | دالة |
| `سكوبت_بلوتس_بارتيال_ديبيندينك` | `skopt.plots.partial_dependence` | دالة |
| `سكوبت_بلوتس_بارتيال_ديبيندينك_1D` | `skopt.plots.partial_dependence_1D` | دالة |
| `سكوبت_بلوتس_بارتيال_ديبيندينك_2D` | `skopt.plots.partial_dependence_2D` | دالة |
| `سكوبت_بلوتس_بلوت_جاوسيان_بروسيس` | `skopt.plots.plot_gaussian_process` | دالة |
| `سكوبت_بلوتس_بلوت_ريجريت` | `skopt.plots.plot_regret` | دالة |
| `سكوبت_بلوتس_بلوت_كونفيرجينك` | `skopt.plots.plot_convergence` | دالة |
| `سكوبت_بلوتس_بلوت_هيستوجرام` | `skopt.plots.plot_histogram` | دالة |
| `سكوبت_بلوتس_بلوت_وبجيكتيف` | `skopt.plots.plot_objective` | دالة |
| `سكوبت_بلوتس_بلوت_وبجيكتيف_2D` | `skopt.plots.plot_objective_2D` | دالة |
| `سكوبت_بلوتس_بلوت_يفالواتيونس` | `skopt.plots.plot_evaluations` | دالة |
| `سكوبت_بينتشماركس_برانين` | `skopt.benchmarks.branin` | دالة |
| `سكوبت_بينتشماركس_بينتش_1` | `skopt.benchmarks.bench1` | دالة |
| `سكوبت_بينتشماركس_بينتش_1_ويث_وقت` | `skopt.benchmarks.bench1_with_time` | دالة |
| `سكوبت_بينتشماركس_بينتش_2` | `skopt.benchmarks.bench2` | دالة |
| `سكوبت_بينتشماركس_بينتش_3` | `skopt.benchmarks.bench3` | دالة |
| `سكوبت_بينتشماركس_بينتش_4` | `skopt.benchmarks.bench4` | دالة |
| `سكوبت_بينتشماركس_بينتش_5` | `skopt.benchmarks.bench5` | دالة |
| `سكوبت_بينتشماركس_هارت_6` | `skopt.benchmarks.hart6` | دالة |
| `سكوبت_سامبلير_أساس_ينيتيال_بوينت_جينيراتور` | `skopt.sampler.base.InitialPointGenerator` | دالة |
| `سكوبت_سامبلير_أساس_ينيتيال_بوينت_جينيراتور_جينيرات` | `skopt.sampler.base.InitialPointGenerator.generate` | دالة |
| `سكوبت_سامبلير_أساس_ينيتيال_بوينت_جينيراتور_ضبط_بارامس` | `skopt.sampler.base.InitialPointGenerator.set_params` | دالة |
| `سكوبت_سامبلير_جريد_جريد` | `skopt.sampler.grid.Grid` | دالة |
| `سكوبت_سامبلير_جريد_جريد_جينيرات` | `skopt.sampler.grid.Grid.generate` | دالة |
| `سكوبت_سامبلير_سوبول_سوبول` | `skopt.sampler.sobol.Sobol` | دالة |
| `سكوبت_سامبلير_سوبول_سوبول_جينيرات` | `skopt.sampler.sobol.Sobol.generate` | دالة |
| `سكوبت_سامبلير_سوبول_سوبول_ينيت` | `skopt.sampler.sobol.Sobol.init` | دالة |
| `سكوبت_سامبلير_لهس_لهس` | `skopt.sampler.lhs.Lhs` | دالة |
| `سكوبت_سامبلير_لهس_لهس_جينيرات` | `skopt.sampler.lhs.Lhs.generate` | دالة |
| `سكوبت_سامبلير_هالتون_هالتون` | `skopt.sampler.halton.Halton` | دالة |
| `سكوبت_سامبلير_هالتون_هالتون_جينيرات` | `skopt.sampler.halton.Halton.generate` | دالة |
| `سكوبت_سامبلير_هاميرسلي_هاميرسلي` | `skopt.sampler.hammersly.Hammersly` | دالة |
| `سكوبت_سامبلير_هاميرسلي_هاميرسلي_جينيرات` | `skopt.sampler.hammersly.Hammersly.generate` | دالة |
| `سكوبت_سباك_ترانسفورميرس_بيبيلين` | `skopt.space.transformers.Pipeline` | دالة |
| `سكوبت_سباك_ترانسفورميرس_بيبيلين_ترانسفورم` | `skopt.space.transformers.Pipeline.transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_بيبيلين_فيت` | `skopt.space.transformers.Pipeline.fit` | دالة |
| `سكوبت_سباك_ترانسفورميرس_بيبيلين_ينفيرس_ترانسفورم` | `skopt.space.transformers.Pipeline.inverse_transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_ترانسفورمير` | `skopt.space.transformers.Transformer` | دالة |
| `سكوبت_سباك_ترانسفورميرس_ترانسفورمير_ترانسفورم` | `skopt.space.transformers.Transformer.transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_ترانسفورمير_فيت` | `skopt.space.transformers.Transformer.fit` | دالة |
| `سكوبت_سباك_ترانسفورميرس_ترانسفورمير_ينفيرس_ترانسفورم` | `skopt.space.transformers.Transformer.inverse_transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_سجل_N` | `skopt.space.transformers.LogN` | دالة |
| `سكوبت_سباك_ترانسفورميرس_سجل_N_ترانسفورم` | `skopt.space.transformers.LogN.transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_سجل_N_ينفيرس_ترانسفورم` | `skopt.space.transformers.LogN.inverse_transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_كاتيجوريكال_ينكودير` | `skopt.space.transformers.CategoricalEncoder` | دالة |
| `سكوبت_سباك_ترانسفورميرس_كاتيجوريكال_ينكودير_ترانسفورم` | `skopt.space.transformers.CategoricalEncoder.transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_كاتيجوريكال_ينكودير_فيت` | `skopt.space.transformers.CategoricalEncoder.fit` | دالة |
| `سكوبت_سباك_ترانسفورميرس_كاتيجوريكال_ينكودير_ينفيرس_ترانسفورم` | `skopt.space.transformers.CategoricalEncoder.inverse_transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_لابيل_ينكودير` | `skopt.space.transformers.LabelEncoder` | دالة |
| `سكوبت_سباك_ترانسفورميرس_لابيل_ينكودير_ترانسفورم` | `skopt.space.transformers.LabelEncoder.transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_لابيل_ينكودير_فيت` | `skopt.space.transformers.LabelEncoder.fit` | دالة |
| `سكوبت_سباك_ترانسفورميرس_لابيل_ينكودير_ينفيرس_ترانسفورم` | `skopt.space.transformers.LabelEncoder.inverse_transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_نص_ينكودير` | `skopt.space.transformers.StringEncoder` | دالة |
| `سكوبت_سباك_ترانسفورميرس_نص_ينكودير_ترانسفورم` | `skopt.space.transformers.StringEncoder.transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_نص_ينكودير_فيت` | `skopt.space.transformers.StringEncoder.fit` | دالة |
| `سكوبت_سباك_ترانسفورميرس_نص_ينكودير_ينفيرس_ترانسفورم` | `skopt.space.transformers.StringEncoder.inverse_transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_نورماليز` | `skopt.space.transformers.Normalize` | دالة |
| `سكوبت_سباك_ترانسفورميرس_نورماليز_ترانسفورم` | `skopt.space.transformers.Normalize.transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_نورماليز_ينفيرس_ترانسفورم` | `skopt.space.transformers.Normalize.inverse_transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_يدينتيتي` | `skopt.space.transformers.Identity` | دالة |
| `سكوبت_سباك_ترانسفورميرس_يدينتيتي_ترانسفورم` | `skopt.space.transformers.Identity.transform` | دالة |
| `سكوبت_سباك_ترانسفورميرس_يدينتيتي_ينفيرس_ترانسفورم` | `skopt.space.transformers.Identity.inverse_transform` | دالة |
| `سكوبت_سباك_سباك_تشيك_ديمينسيون` | `skopt.space.space.check_dimension` | دالة |
| `سكوبت_سباك_سباك_ديمينسيون` | `skopt.space.space.Dimension` | دالة |
| `سكوبت_سباك_سباك_ديمينسيون_ترانسفورم` | `skopt.space.space.Dimension.transform` | دالة |
| `سكوبت_سباك_سباك_ديمينسيون_رفس` | `skopt.space.space.Dimension.rvs` | دالة |
| `سكوبت_سباك_سباك_ديمينسيون_ضبط_ترانسفورمير` | `skopt.space.space.Dimension.set_transformer` | دالة |
| `سكوبت_سباك_سباك_ديمينسيون_ينفيرس_ترانسفورم` | `skopt.space.space.Dimension.inverse_transform` | دالة |
| `سكوبت_سباك_سباك_ريل` | `skopt.space.space.Real` | دالة |
| `سكوبت_سباك_سباك_ريل_ديستانك` | `skopt.space.space.Real.distance` | دالة |
| `سكوبت_سباك_سباك_ريل_ضبط_ترانسفورمير` | `skopt.space.space.Real.set_transformer` | دالة |
| `سكوبت_سباك_سباك_ريل_ينفيرس_ترانسفورم` | `skopt.space.space.Real.inverse_transform` | دالة |
| `سكوبت_سباك_سباك_سباك` | `skopt.space.space.Space` | دالة |
| `سكوبت_سباك_سباك_سباك_ترانسفورم` | `skopt.space.space.Space.transform` | دالة |
| `سكوبت_سباك_سباك_سباك_جلب_ترانسفورمير` | `skopt.space.space.Space.get_transformer` | دالة |
| `سكوبت_سباك_سباك_سباك_ديستانك` | `skopt.space.space.Space.distance` | دالة |
| `سكوبت_سباك_سباك_سباك_رفس` | `skopt.space.space.Space.rvs` | دالة |
| `سكوبت_سباك_سباك_سباك_ضبط_ترانسفورمير` | `skopt.space.space.Space.set_transformer` | دالة |
| `سكوبت_سباك_سباك_سباك_ضبط_ترانسفورمير_حسب_نوع` | `skopt.space.space.Space.set_transformer_by_type` | دالة |
| `سكوبت_سباك_سباك_سباك_فروم_دف` | `skopt.space.space.Space.from_df` | دالة |
| `سكوبت_سباك_سباك_سباك_فروم_يامل` | `skopt.space.space.Space.from_yaml` | دالة |
| `سكوبت_سباك_سباك_سباك_ينفيرس_ترانسفورم` | `skopt.space.space.Space.inverse_transform` | دالة |
| `سكوبت_سباك_سباك_كاتيجوريكال` | `skopt.space.space.Categorical` | دالة |
| `سكوبت_سباك_سباك_كاتيجوريكال_ديستانك` | `skopt.space.space.Categorical.distance` | دالة |
| `سكوبت_سباك_سباك_كاتيجوريكال_رفس` | `skopt.space.space.Categorical.rvs` | دالة |
| `سكوبت_سباك_سباك_كاتيجوريكال_ضبط_ترانسفورمير` | `skopt.space.space.Categorical.set_transformer` | دالة |
| `سكوبت_سباك_سباك_كاتيجوريكال_ينفيرس_ترانسفورم` | `skopt.space.space.Categorical.inverse_transform` | دالة |
| `سكوبت_سباك_سباك_ينتيجير` | `skopt.space.space.Integer` | دالة |
| `سكوبت_سباك_سباك_ينتيجير_ديستانك` | `skopt.space.space.Integer.distance` | دالة |
| `سكوبت_سباك_سباك_ينتيجير_ضبط_ترانسفورمير` | `skopt.space.space.Integer.set_transformer` | دالة |
| `سكوبت_سباك_سباك_ينتيجير_ينفيرس_ترانسفورم` | `skopt.space.space.Integer.inverse_transform` | دالة |
| `سكوبت_سيرتشكف_بيس_سيرتش_CV` | `skopt.searchcv.BayesSearchCV` | دالة |
| `سكوبت_سيرتشكف_بيس_سيرتش_CV_ضبط_فيت_ريكويست` | `skopt.searchcv.BayesSearchCV.set_fit_request` | دالة |
| `سكوبت_سيرتشكف_بيس_سيرتش_CV_فيت` | `skopt.searchcv.BayesSearchCV.fit` | دالة |
| `سكوبت_شو_فيرسيونس` | `skopt.show_versions` | دالة |
| `سكوبت_كالباكس_تشيك_رد_نداء` | `skopt.callbacks.check_callback` | دالة |
| `سكوبت_كالباكس_تشيكبوينت_سافير` | `skopt.callbacks.CheckpointSaver` | دالة |
| `سكوبت_كالباكس_تشيكبوينت_سافير_حمّل` | `skopt.callbacks.CheckpointSaver.load` | دالة |
| `سكوبت_كالباكس_تيمير_رد_نداء` | `skopt.callbacks.TimerCallback` | دالة |
| `سكوبت_كالباكس_ثريشولد_ستوبير` | `skopt.callbacks.ThresholdStopper` | دالة |
| `سكوبت_كالباكس_ستد_ستوبير` | `skopt.callbacks.StdStopper` | دالة |
| `سكوبت_كالباكس_فرق_X_ستوبير` | `skopt.callbacks.DeltaXStopper` | دالة |
| `سكوبت_كالباكس_فرق_Y_ستوبير` | `skopt.callbacks.DeltaYStopper` | دالة |
| `سكوبت_كالباكس_فيربوس_رد_نداء` | `skopt.callbacks.VerboseCallback` | دالة |
| `سكوبت_كالباكس_موعد_نهائي_ستوبير` | `skopt.callbacks.DeadlineStopper` | دالة |
| `سكوبت_كالباكس_هولو_يتيراتيونس_ستوبير` | `skopt.callbacks.HollowIterationsStopper` | دالة |
| `سكوبت_كالباكس_يرلي_ستوبير` | `skopt.callbacks.EarlyStopper` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور` | `skopt.learning.gaussian_process.gpr.GaussianProcessRegressor` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور_بريديكت` | `skopt.learning.gaussian_process.gpr.GaussianProcessRegressor.predict` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور_ضبط_بريديكت_ريكويست` | `skopt.learning.gaussian_process.gpr.GaussianProcessRegressor.set_predict_request` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور_ضبط_سكور_ريكويست` | `skopt.learning.gaussian_process.gpr.GaussianProcessRegressor.set_score_request` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_جبر_جاوسيان_بروسيس_ريجريسور_فيت` | `skopt.learning.gaussian_process.gpr.GaussianProcessRegressor.fit` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_RBF` | `skopt.learning.gaussian_process.kernels.RBF` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_RBF_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.RBF.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_جداء_نقطي` | `skopt.learning.gaussian_process.kernels.DotProduct` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_جداء_نقطي_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.DotProduct.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_راتيونال_كوادراتيك` | `skopt.learning.gaussian_process.kernels.RationalQuadratic` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_راتيونال_كوادراتيك_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.RationalQuadratic.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_ضرب` | `skopt.learning.gaussian_process.kernels.Product` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_ضرب_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.Product.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_كونستانت_كيرنيل` | `skopt.learning.gaussian_process.kernels.ConstantKernel` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_كونستانت_كيرنيل_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.ConstantKernel.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_كيرنيل` | `skopt.learning.gaussian_process.kernels.Kernel` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_كيرنيل_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.Kernel.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_ماتيرن` | `skopt.learning.gaussian_process.kernels.Matern` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_ماتيرن_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.Matern.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_مجموع` | `skopt.learning.gaussian_process.kernels.Sum` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_مجموع_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.Sum.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_هامينج_كيرنيل` | `skopt.learning.gaussian_process.kernels.HammingKernel` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_وهيت_كيرنيل` | `skopt.learning.gaussian_process.kernels.WhiteKernel` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_وهيت_كيرنيل_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.WhiteKernel.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_يكسب_سين_سكواريد` | `skopt.learning.gaussian_process.kernels.ExpSineSquared` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_يكسب_سين_سكواريد_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.ExpSineSquared.gradient_x` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_يكسبونينتياتيون` | `skopt.learning.gaussian_process.kernels.Exponentiation` | دالة |
| `سكوبت_ليرنينج_جاوسيان_بروسيس_كيرنيلس_يكسبونينتياتيون_جرادينت_كس` | `skopt.learning.gaussian_process.kernels.Exponentiation.gradient_x` | دالة |
| `سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور` | `skopt.learning.gbrt.GradientBoostingQuantileRegressor` | دالة |
| `سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور_بريديكت` | `skopt.learning.gbrt.GradientBoostingQuantileRegressor.predict` | دالة |
| `سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور_ضبط_بريديكت_ريكويست` | `skopt.learning.gbrt.GradientBoostingQuantileRegressor.set_predict_request` | دالة |
| `سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور_ضبط_سكور_ريكويست` | `skopt.learning.gbrt.GradientBoostingQuantileRegressor.set_score_request` | دالة |
| `سكوبت_ليرنينج_جبرت_جرادينت_بوستينج_كوانتيل_ريجريسور_فيت` | `skopt.learning.gbrt.GradientBoostingQuantileRegressor.fit` | دالة |
| `سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور` | `skopt.learning.forest.RandomForestRegressor` | دالة |
| `سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور_بريديكت` | `skopt.learning.forest.RandomForestRegressor.predict` | دالة |
| `سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور_ضبط_بريديكت_ريكويست` | `skopt.learning.forest.RandomForestRegressor.set_predict_request` | دالة |
| `سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور_ضبط_سكور_ريكويست` | `skopt.learning.forest.RandomForestRegressor.set_score_request` | دالة |
| `سكوبت_ليرنينج_فوريست_عشوائي_فوريست_ريجريسور_ضبط_فيت_ريكويست` | `skopt.learning.forest.RandomForestRegressor.set_fit_request` | دالة |
| `سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور` | `skopt.learning.forest.ExtraTreesRegressor` | دالة |
| `سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور_بريديكت` | `skopt.learning.forest.ExtraTreesRegressor.predict` | دالة |
| `سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور_ضبط_بريديكت_ريكويست` | `skopt.learning.forest.ExtraTreesRegressor.set_predict_request` | دالة |
| `سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور_ضبط_سكور_ريكويست` | `skopt.learning.forest.ExtraTreesRegressor.set_score_request` | دالة |
| `سكوبت_ليرنينج_فوريست_يكسترا_تريس_ريجريسور_ضبط_فيت_ريكويست` | `skopt.learning.forest.ExtraTreesRegressor.set_fit_request` | دالة |
| `سكوبت_وبتيميزير_أساس_أساس_مينيميز` | `skopt.optimizer.base.base_minimize` | دالة |
| `سكوبت_وبتيميزير_جب_جب_مينيميز` | `skopt.optimizer.gp.gp_minimize` | دالة |
| `سكوبت_وبتيميزير_جبرت_جبرت_مينيميز` | `skopt.optimizer.gbrt.gbrt_minimize` | دالة |
| `سكوبت_وبتيميزير_دومي_دومي_مينيميز` | `skopt.optimizer.dummy.dummy_minimize` | دالة |
| `سكوبت_وبتيميزير_فوريست_فوريست_مينيميز` | `skopt.optimizer.forest.forest_minimize` | دالة |
| `سكوبت_وبتيميزير_وبتيميزير_وبتيميزير` | `skopt.optimizer.optimizer.Optimizer` | دالة |
| `سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_اسك` | `skopt.optimizer.optimizer.Optimizer.ask` | دالة |
| `سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_انسخ` | `skopt.optimizer.optimizer.Optimizer.copy` | دالة |
| `سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_تيل` | `skopt.optimizer.optimizer.Optimizer.tell` | دالة |
| `سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_جلب_نتيجة` | `skopt.optimizer.optimizer.Optimizer.get_result` | دالة |
| `سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_حدّث_التالي` | `skopt.optimizer.optimizer.Optimizer.update_next` | دالة |
| `سكوبت_وبتيميزير_وبتيميزير_وبتيميزير_شغّل` | `skopt.optimizer.optimizer.Optimizer.run` | دالة |
| `سكوبت_وتيلس_إنشاء_نتيجة` | `skopt.utils.create_result` | دالة |
| `سكوبت_وتيلس_بوينت_اسديكت` | `skopt.utils.point_asdict` | دالة |
| `سكوبت_وتيلس_بوينت_اسليست` | `skopt.utils.point_aslist` | دالة |
| `سكوبت_وتيلس_تشيك_ديمينسيون_ناميس` | `skopt.utils.check_dimension_names` | دالة |
| `سكوبت_وتيلس_تشيك_قائمة_أنواع` | `skopt.utils.check_list_types` | دالة |
| `سكوبت_وتيلس_تشيك_كس_ين_سباك` | `skopt.utils.check_x_in_space` | دالة |
| `سكوبت_وتيلس_حمّل` | `skopt.utils.load` | دالة |
| `سكوبت_وتيلس_ديمينسيونس_اسليست` | `skopt.utils.dimensions_aslist` | دالة |
| `سكوبت_وتيلس_فرّغ` | `skopt.utils.dump` | دالة |
| `سكوبت_وتيلس_كوك_يستيماتور` | `skopt.utils.cook_estimator` | دالة |
| `سكوبت_وتيلس_كوك_ينيتيال_بوينت_جينيراتور` | `skopt.utils.cook_initial_point_generator` | دالة |
| `سكوبت_وتيلس_نورماليز_ديمينسيونس` | `skopt.utils.normalize_dimensions` | دالة |
| `سكوبت_وتيلس_هل_2_دليستليك` | `skopt.utils.is_2Dlistlike` | دالة |
| `سكوبت_وتيلس_هل_ليستليك` | `skopt.utils.is_listlike` | دالة |
| `سكوبت_وتيلس_وس_ناميد_ارجس` | `skopt.utils.use_named_args` | دالة |
| `سكوبت_وتيلس_يفال_كالباكس` | `skopt.utils.eval_callbacks` | دالة |
| `سكوبت_وتيلس_يكسبيكتيد_مينيموم` | `skopt.utils.expected_minimum` | دالة |
| `سكوبت_وتيلس_يكسبيكتيد_مينيموم_عشوائي_سامبلينج` | `skopt.utils.expected_minimum_random_sampling` | دالة |
| `سكوبت_وتيلس_يملك_جرادينتس` | `skopt.utils.has_gradients` | دالة |
