# 主实验逐题对照

每题包含三种方法的实际检索式、找全标注证据与否、内容/严格评分。回答、完整上下文及匿名评审理由可点开查看。

## S01 · On a binary reliability diagram, what do the two coordinates of a point represent?

参考答案：Within a probability bin, x is mean predicted probability and y is the observed fraction of positives.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · On a binary reliability diagram, what do the two coordinates of a point represent? · [回答与片段](../bm25-flash-v1/test/S01.json) · [评分](grades/f5f2c2d62e8332191b416569c81360893d533f06dde8335043a295fc323810ba.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · binary reliability diagram point coordinates meaning · [回答与片段](primary/rewrite/S01.json) · [评分](grades/9473b0b6318bb61e33815ee786b9a50bccd0b15a71334b5f5f45b731926928ba.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · binary reliability diagram coordinates point represent probability calibration curve · [回答与片段](primary/decompose/S01.json) · [评分](grades/94a5485fcb43c96b8875e7ec936ab765650c0c199c22ded6f521e45024bef977.json)

## S02 · A calibrated binary classifier must keep its original score ordering. Which calibration method should I use and why might the alternative change ROC AUC?

参考答案：Sigmoid preserves ranking via a strictly monotonic map. Isotonic regression can create ties and change AUC.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · A calibrated binary classifier must keep its original score ordering. Which calibration method should I use and why might the alternative change ROC AUC? · [回答与片段](../bm25-flash-v1/test/S02.json) · [评分](grades/6861c5cb35bb9015d3dbec6074f08910e1fe961b71f6f1d246b6fb281d7e5d5e.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · calibration method preserves score ordering ROC AUC isotonic vs sigmoid · [回答与片段](primary/rewrite/S02.json) · [评分](grades/2a6221605d8cbfb16e40b6230d00aad085a5366ec05b28ca10d50612fd479004.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · probability calibration sigmoid isotonic preserves ranking ROC AUC / calibration method that does not change ROC AUC score ordering · [回答与片段](primary/decompose/S02.json) · [评分](grades/369ab2938e64b8b7ebe55c65f6d770d5741aaba81d44b51ce018077f5f2e2d8f.json)

## S03 · How does multiclass probability calibration turn separate binary calibrations into a valid probability vector?

参考答案：Calibrate each class one versus the rest and then normalize the separate probabilities to sum to one.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · How does multiclass probability calibration turn separate binary calibrations into a valid probability vector? · [回答与片段](../bm25-flash-v1/test/S03.json) · [评分](grades/f35330bebb719ade503c5e2834bc7431d0779cecd0645d2ac5418a814d8cd55a.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · scikit-learn multiclass probability calibration combining binary calibrators into probability vector · [回答与片段](primary/rewrite/S03.json) · [评分](grades/9978936e0b7e68ecffdb1c89d3d9897af74848bed51e4df39f71a845715a8351.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · multiclass probability calibration OneVsRestClassifier binary calibration combine probabilities normalize / multiclass calibration sigmoid isotonic binary classifiers probability vector · [回答与片段](primary/decompose/S03.json) · [评分](grades/3d4ca4fc503ef678530e36187e9beabf0984f147f9233f56a929300d4dd2ce8e.json)

## S04 · My schema contains constant sensor channels. What will an unconfigured VarianceThreshold remove?

参考答案：With its default threshold it removes zero-variance features, which have the same value for every sample.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · My schema contains constant sensor channels. What will an unconfigured VarianceThreshold remove? · [回答与片段](../bm25-flash-v1/test/S04.json) · [评分](grades/1661e9f4ac8b0899ef3d203a2dca13cf88ec487905862da0cfb74b42887eb72a.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · VarianceThreshold default threshold remove constant features zero variance · [回答与片段](primary/rewrite/S04.json) · [评分](grades/fb63afbfb09eb1b1a6212479a55a9cbbc526a95eea75bfd7b715e17f33e1e64f.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · VarianceThreshold default threshold remove features with zero variance constant features · [回答与片段](primary/decompose/S04.json) · [评分](grades/27ec875ee3042db97073d9ea181cb59113ea54d1268be19f1f88d2a655fe2b47.json)

## S05 · If I specify seven input features out of ten, how many greedy selection rounds do forward and backward SFS take, and must they agree?

参考答案：Forward takes seven rounds and backward takes three. The resulting selections need not agree.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · If I specify seven input features out of ten, how many greedy selection rounds do forward and backward SFS take, and must they agree? · [回答与片段](../bm25-flash-v1/test/S05.json) · [评分](grades/397110891e2464796b566ee8dba5a5f472d9faf6e181ca5d4e29bd3b88d20a29.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · SequentialFeatureSelector forward backward selection number of rounds n_features_to_select input features · [回答与片段](primary/rewrite/S05.json) · [评分](grades/771363e72919ace128e9947ceffc75023b21681933f70e32d82bff0c934a0683.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · sequential feature selection forward backward number of rounds n_features_to_select greedy / SequentialFeatureSelector forward and backward selection results differ agree · [回答与片段](primary/decompose/S05.json) · [评分](grades/a89e201a0443dacfbcb46385299d1bb6ea784fa764251792d108ddf105bf5394.json)

## S06 · How does RFECV decide the number of features to retain?

参考答案：It evaluates feature counts on CV splits and selects the count maximizing the score averaged across folds.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · How does RFECV decide the number of features to retain? · [回答与片段](../bm25-flash-v1/test/S06.json) · [评分](grades/edf4ca2112a96f1ac5f5fc07d93bdef027f6d167adf2d2dc62b34d8926f5b249.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · RFECV number of features selection cross-validation · [回答与片段](primary/rewrite/S06.json) · [评分](grades/7b22d55f278ebf8fcf60fbacd89117afca2c036df625d350ffccf1e5ee173bff.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · RFECV number of features selection cross-validation · [回答与片段](primary/decompose/S06.json) · [评分](grades/7b22d55f278ebf8fcf60fbacd89117afca2c036df625d350ffccf1e5ee173bff.json)

## S07 · I want variation across columns to inform an imputation. How is IterativeImputer different from a univariate imputer in what information it can use?

参考答案：A univariate imputer uses observed values of the same feature. A multivariate imputer such as IterativeImputer uses other available features as well.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · I want variation across columns to inform an imputation. How is IterativeImputer different from a univariate imputer in what information it can use? · [回答与片段](../bm25-flash-v1/test/S07.json) · [评分](grades/45e4c6a8c746091fde9656f74a32a90d6fea834e11e256b757e5705588b8a4cf.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · IterativeImputer multivariate imputation uses variation across columns versus univariate imputer · [回答与片段](primary/rewrite/S07.json) · [评分](grades/36e85fd0c4d209868b0294d193f3d77ff595401ba89533a9f882134971d3d8b7.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · IterativeImputer multivariate imputation uses information from all features versus univariate imputer / IterativeImputer round-robin modeling each feature with missing values as function of other features · [回答与片段](primary/decompose/S07.json) · [评分](grades/57d48fdb17dabaa1855ba9342b69d76d56bbb1061e9631806069501bb7f1c60a.json)

## S08 · For a partly observed KNNImputer training column, what happens if a row has no defined distance to any training neighbor for that column?

参考答案：Use the training-set average for the feature when no neighbor has a defined distance.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · For a partly observed KNNImputer training column, what happens if a row has no defined distance to any training neighbor for that column? · [回答与片段](../bm25-flash-v1/test/S08.json) · [评分](grades/03d606078bc9aba55a13d43cec1162e10b1ef62147f914bef95fc76d9f95d66e.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · KNNImputer behavior row no defined distance to any training neighbor for partly observed column · [回答与片段](primary/rewrite/S08.json) · [评分](grades/8c652cce52190a325973c9c5d6e3c8af55d5c6197a71ec7403452eccdf687b9b.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · KNNImputer behavior when a row has no defined distance to any training neighbor for a partly observed column / KNNImputer missing values no neighbors found distance undefined imputation · [回答与片段](primary/decompose/S08.json) · [评分](grades/6ca8b7e1e723aa47a435d68a0126431c744cfe25b5c61681241ba5f5c33cd1df.json)

## S09 · Which flag keeps an entirely empty training column in the output of the default SimpleImputer, and what value does the documented example use?

参考答案：Set keep_empty_features=True. The retained column in the example is filled with zero.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · Which flag keeps an entirely empty training column in the output of the default SimpleImputer, and what value does the documented example use? · [回答与片段](../bm25-flash-v1/test/S09.json) · [评分](grades/068ba6f99545fa0e5c06b11e486559b576a3bcec6ad6744fcf530e685888ca9c.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · SimpleImputer keep_empty_features default behavior empty column example value · [回答与片段](primary/rewrite/S09.json) · [评分](grades/f9f282136d9dd2c9aa9161a74e887e13c5881a10ff7b8e728860405d49bb4a7f.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · SimpleImputer keep_empty_features parameter default empty column output / SimpleImputer keep_empty_features example value · [回答与片段](primary/decompose/S09.json) · [评分](grades/3cec06eaebd6edb6a404dbcfb6a3c7649afaf268eb32d09bdc5c86225ba2db72.json)

## S10 · Our evaluation protocol supplies one validation subset in advance. How do I encode its rows and the training-only rows in PredefinedSplit?

参考答案：Use test_fold=0 for validation rows and -1 for training-only rows.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · Our evaluation protocol supplies one validation subset in advance. How do I encode its rows and the training-only rows in PredefinedSplit? · [回答与片段](../bm25-flash-v1/test/S10.json) · [评分](grades/be2e4214da4b37627852ddf8271117d8dc8db4c7532ce0da25e73c62fc92419a.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · PredefinedSplit encode validation subset rows and training rows test_fold parameter · [回答与片段](primary/rewrite/S10.json) · [评分](grades/c44225df0200d5440f469754b7bf45ea35bd47cdb10e68378966db5b27897e8a.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · PredefinedSplit test_fold array encode validation subset rows and training rows / PredefinedSplit sklearn cross-validation predefined train test splits · [回答与片段](primary/decompose/S10.json) · [评分](grades/518ca118a34f717795fbe35cd13240bb717ee19d03e09295e0cfcf49459d8d3d.json)

## S11 · If I run LeaveOneOut on 19 examples, how many fits do I need and how many examples are in each training set?

参考答案：There are 19 fits. Each training set contains 18 examples and the one remaining example is tested.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · If I run LeaveOneOut on 19 examples, how many fits do I need and how many examples are in each training set? · [回答与片段](../bm25-flash-v1/test/S11.json) · [评分](grades/9fe1260d79acc74d0282613795fd904b0ba9a39f7e11857c3f2ad5e4dd1f59e5.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · LeaveOneOut cross-validation number of fits training set size n samples · [回答与片段](primary/rewrite/S11.json) · [评分](grades/ae60f78ebe32c649b7d0ebd278e2080ff42969310b6dcbd6adf62060ee813744.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · LeaveOneOut number of fits training set size n samples / LeaveOneOut cross-validation each training set contains n-1 samples · [回答与片段](primary/decompose/S11.json) · [评分](grades/69a5567d0391f05105932afac69bbb8eb38c8b7532a84c16b4b1f4d1e8761cb9.json)

## S12 · Which variable does the classifier permutation test shuffle, and what does a low p-value suggest?

参考答案：Shuffle the labels to break feature-label dependency. A low p-value is evidence that the classifier exploited a real feature-label dependency.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · Which variable does the classifier permutation test shuffle, and what does a low p-value suggest? · [回答与片段](../bm25-flash-v1/test/S12.json) · [评分](grades/b4c8a5f03f8b5f39d72552d0ec37b79ebcaa4381e3b143c814250e8348a89754.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · permutation test classifier shuffle variable low p-value interpretation scikit-learn · [回答与片段](primary/rewrite/S12.json) · [评分](grades/bee5c567da251d8dbd7989fdf48a71d45bd097b1d0c404041c43813d2efae6e1.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · permutation test classifier shuffle which variable p-value interpretation / permutation_test_score low p-value significance classifier · [回答与片段](primary/decompose/S12.json) · [评分](grades/ed774c69f5292f1af8e54137b699e88e7cda1058d59e31b86d9d9a627f609ce5.json)

## S13 · What setting makes a parameter search stop with an exception as soon as fitting fails, and what score does a failed fit normally get?

参考答案：Set error_score='raise'. The default failed-fit score is NaN.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · What setting makes a parameter search stop with an exception as soon as fitting fails, and what score does a failed fit normally get? · [回答与片段](../bm25-flash-v1/test/S13.json) · [评分](grades/79bcd358ef87b96fbcb2c9b9d67c683f95f30273ba08b8680d4f25b04129c760.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · scikit-learn parameter search error_score raise exception failed fit score · [回答与片段](primary/rewrite/S13.json) · [评分](grades/3fc194f03f9701e4ae17b46ff4086cb97297f7e4560d9e5be26aa9da5ded81ce.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · GridSearchCV error_score raise exception when estimator fit fails / parameter search failed fit error_score default score value · [回答与片段](primary/decompose/S13.json) · [评分](grades/0610bbad48b06fde56392b02f725f9d18f641e5b490916f2ee0dea82d449eefb.json)

## S14 · In successive halving, how does factor=3 affect the nominal resource and candidate counts from one round to the next?

参考答案：Multiply resources per candidate by three and divide the candidate count by three, up to integer rounding.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · In successive halving, how does factor=3 affect the nominal resource and candidate counts from one round to the next? · [回答与片段](../bm25-flash-v1/test/S14.json) · [评分](grades/f79bb5a51e34215387ab615cc267707698a72aee28c75a9b5faf238e908dedf7.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · successive halving factor=3 nominal resource candidate counts per round · [回答与片段](primary/rewrite/S14.json) · [评分](grades/9619b22024cb89e25ab736c9a14263311ab9590d7662eef029c28c99f5ba4f7f.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · successive halving factor parameter nominal resource candidates per round reduction · [回答与片段](primary/decompose/S14.json) · [评分](grades/b7578582f5792d9f7ffe7f6d2903d66c3b42befc3842e1fdff1aa2482f55c642.json)

## S15 · How do I express a grid where gamma varies for an RBF SVM but is never searched for the linear kernel?

参考答案：Pass a list of two dictionaries as param_grid. Include gamma only in the dictionary for the RBF kernel.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · How do I express a grid where gamma varies for an RBF SVM but is never searched for the linear kernel? · [回答与片段](../bm25-flash-v1/test/S15.json) · [评分](grades/b62b01de69c5d969550dae9426a7a358b8bd71539f71bf9c31c4c804e4ad7ff9.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · GridSearchCV param_grid gamma RBF SVM linear kernel parameter grid search · [回答与片段](primary/rewrite/S15.json) · [评分](grades/53773265d879934dcc8254c4423d3dee390da0c58effafb2e42024e041a62442.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · SVC parameter grid search gamma RBF kernel linear kernel not searched GridSearchCV param_grid · [回答与片段](primary/decompose/S15.json) · [评分](grades/24cc46b733163c7dbb258da6da362fc0f9d0ac71de1543c1b35f9d2208cfca77.json)

## S16 · How do ExtraTrees choose a numeric split threshold when growing a node?

参考答案：Draw thresholds at random for the candidate features, then choose the best of these randomly generated splits.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · How do ExtraTrees choose a numeric split threshold when growing a node? · [回答与片段](../bm25-flash-v1/test/S16.json) · [评分](grades/a554668381c2d4c7214a162affd6c6f36832b80585fa7b6660caf71e93726a12.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · ExtraTrees random split threshold numeric feature node splitting · [回答与片段](primary/rewrite/S16.json) · [评分](grades/c35a40e5441859264ad3d37c1d36a0cff5e7e420b40f73ed6cf260767aa32a05.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · ExtraTreesRegressor ExtraTreesClassifier random split threshold numeric feature choose split point node · [回答与片段](primary/decompose/S16.json) · [评分](grades/504badaa2a7b6033aa33f6d8c4df255af562239ad15f51942ac08466470431d4.json)

## S17 · For a BaggingClassifier, which two switches control sampling with replacement on the row axis and on the feature axis?

参考答案：bootstrap controls replacement for rows and bootstrap_features controls it for columns.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · For a BaggingClassifier, which two switches control sampling with replacement on the row axis and on the feature axis? · [回答与片段](../bm25-flash-v1/test/S17.json) · [评分](grades/9c38a7d98afa835ca4203e32e4e38a63791fdac88fd4035b49112dfff5088c55.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · BaggingClassifier bootstrap bootstrap_features sampling with replacement samples features · [回答与片段](primary/rewrite/S17.json) · [评分](grades/becf1df2f6b6e23d16aebfc75c73f3939c152f5a967cde91f28dcb961daeb272.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · BaggingClassifier bootstrap and bootstrap_features parameters sampling with replacement samples features · [回答与片段](primary/decompose/S17.json) · [评分](grades/a7e477d6ebb396c88904dfb6c00e58be43214889ad955591b4a16576bbec6182.json)

## S18 · Two voters choose different labels in a tied, equally weighted hard vote. How is the winning class selected?

参考答案：Break the tie by ascending class sort order, choosing the first tied class.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · Two voters choose different labels in a tied, equally weighted hard vote. How is the winning class selected? · [回答与片段](../bm25-flash-v1/test/S18.json) · [评分](grades/37512c503b8918d94d7fac7ae1463cbe02505fb0eaa667228ad491df8d340c76.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · scikit-learn hard voting classifier tie equal weights winning class selection · [回答与片段](primary/rewrite/S18.json) · [评分](grades/984b384035834da5fbe76588d7a73745c693d7c641425c8088b58d7bdcdb5aeb.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · VotingClassifier hard voting tie equal weights how winning class selected / VotingClassifier predict tie-breaking smallest class label hard vote · [回答与片段](primary/decompose/S18.json) · [评分](grades/b6717e63e1d052b615700175556f9cd08ee15e95efd36f517389d1946a98a627.json)

## S19 · How do I encode increasing, decreasing and unconstrained input effects in histogram gradient boosting?

参考答案：In monotonic_cst use 1 for increasing, -1 for decreasing and 0 for unconstrained features.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · How do I encode increasing, decreasing and unconstrained input effects in histogram gradient boosting? · [回答与片段](../bm25-flash-v1/test/S19.json) · [评分](grades/444f430bbd1cfe47556a1386fb2b156816a328bbaa64bc61038e417587e52974.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · histogram gradient boosting monotonic constraints increasing decreasing features · [回答与片段](primary/rewrite/S19.json) · [评分](grades/1ec3e86974f0c8ee53077f53eab85bf25ecdecedcacfd69f14de654b0a8a2873.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · histogram gradient boosting monotonic constraints increasing decreasing features / HistGradientBoostingRegressor monotonic_cst parameter specify monotonic constraints · [回答与片段](primary/decompose/S19.json) · [评分](grades/94755394acb6636932345f071143512117d385b2d576fa600db99dd6efdc4934.json)

## S20 · I need to compare document vectors by dot product after scaling each document individually. What does L2 normalization do to the rows?

参考答案：Scale each nonzero sample vector to unit L2 norm. Normalization operates on individual samples.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · I need to compare document vectors by dot product after scaling each document individually. What does L2 normalization do to the rows? · [回答与片段](../bm25-flash-v1/test/S20.json) · [评分](grades/dd0a8879becace083afdaa347b9b417e774e0308c6279348b1aec24eba829155.json)
- **整句改写** · 证据 × · 内容 ✓ · 严格 ✓ · scikit-learn L2 normalization rows dot product document vectors · [回答与片段](primary/rewrite/S20.json) · [评分](grades/4d396d549b5d23497e46a82f71fac8433e2b37858ddd67d1f0d08a6fc70f10ed.json)
- **查询拆解** · 证据 × · 内容 ✓ · 严格 ✓ · L2 normalization rows normalize dot product document vectors / normalize parameter cosine similarity dot product linear kernel · [回答与片段](primary/decompose/S20.json) · [评分](grades/c0a2896bf3e4ed41d4b32e1977735550cda2644e56d9669520ec35db53711a7c.json)

## S21 · What happens to an unseen category with OneHotEncoder(handle_unknown='infrequent_if_exist') when an infrequent bucket exists, and when it does not?

参考答案：Map it to the infrequent category if available. Otherwise output all zeros for that feature without raising an error.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · What happens to an unseen category with OneHotEncoder(handle_unknown='infrequent_if_exist') when an infrequent bucket exists, and when it does not? · [回答与片段](../bm25-flash-v1/test/S21.json) · [评分](grades/ed1abbd8ab458ad5ab0228e937782ce380245a25a1af1aa5fac268da8c499788.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · OneHotEncoder handle_unknown infrequent_if_exist unseen category infrequent bucket exists not exists · [回答与片段](primary/rewrite/S21.json) · [评分](grades/073eb448212d16fff6667cca44b8d06c6c2d6ff377770e11029947d1abb471c1.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · OneHotEncoder handle_unknown infrequent_if_exist unseen category infrequent bucket exists behavior / OneHotEncoder handle_unknown infrequent_if_exist no infrequent categories encoded unseen category · [回答与片段](primary/decompose/S21.json) · [评分](grades/7bdf94ffda4871a4006acdc8df2c8935cafb4c9c8dd5651e83548d8e0e3d8d1f.json)

## S22 · Can a feature transformer without a transform method sit between two steps in a Pipeline? What rule applies to the last step?

参考答案：Every nonfinal step must implement transform. The last estimator may be a transformer, classifier or other estimator type.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · Can a feature transformer without a transform method sit between two steps in a Pipeline? What rule applies to the last step? · [回答与片段](../bm25-flash-v1/test/S22.json) · [评分](grades/f2a0d5402fe143f57f4a1e64b107780a396328bed78a9b4711c71f2b1e2b6aee.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · Pipeline intermediate steps transform method requirement last step estimator · [回答与片段](primary/rewrite/S22.json) · [评分](grades/458e04b2ee8e685b22aaa1539f6d056b216aa74039f5478ef5b147780e70c525.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · Pipeline intermediate steps transform method requirement last step estimator fit transform / Pipeline final step estimator requirement fit predict transform method · [回答与片段](primary/decompose/S22.json) · [评分](grades/fa71f35ea90a654f4f75b1b17d9b2afec808024d4b8bcaa0b43b2a800caa160d.json)

## S23 · In a multiclass confusion matrix, does entry [2, 0] count items actually in class 0 or actually in class 2, assuming labels ordered 0,1,2?

参考答案：Rows are true classes and columns predicted classes. It counts true class 2 observations predicted as class 0.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · In a multiclass confusion matrix, does entry [2, 0] count items actually in class 0 or actually in class 2, assuming labels ordered 0,1,2? · [回答与片段](../bm25-flash-v1/test/S23.json) · [评分](grades/1b58ef7477a67ff815bcb1cd82d0a0003504e27443bce0941d3711793b8f5ba9.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · multiclass confusion matrix entry [2, 0] actual class row or column labels ordered 0 1 2 · [回答与片段](primary/rewrite/S23.json) · [评分](grades/fbd01ea4ed1699c4b3832121253d0c9899049e18b89fa724c37ba86ec0fa3bdd.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · scikit-learn confusion matrix multiclass rows true labels columns predicted labels orientation · [回答与片段](primary/decompose/S23.json) · [评分](grades/e50fa9ddd0e7d8d390375ddda1893f63eee4220fab09f2a26bbccca0aee0b16e.json)

## S24 · Why can an ordinary R-squared score on a nonconstant target be negative, and what score does predicting the evaluation target mean give?

参考答案：It can be worse than the mean-prediction baseline. The constant evaluation-mean prediction scores zero.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · Why can an ordinary R-squared score on a nonconstant target be negative, and what score does predicting the evaluation target mean give? · [回答与片段](../bm25-flash-v1/test/S24.json) · [评分](grades/8dcdc223509243e501b5668de106616507543a478dd0e92032bf7a575fc0f68d.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · R-squared score negative nonconstant target predicting mean baseline · [回答与片段](primary/rewrite/S24.json) · [评分](grades/835d6f3d27e0ad4af6f7f9ca1a56fb71631f88a0c97a05ef6dddb7455a3fa3d4.json)
- **查询拆解** · 证据 × · 内容 × · 严格 × · R-squared score negative nonconstant target predicting mean baseline / r2_score negative values constant target mean prediction · [回答与片段](primary/decompose/S24.json) · [评分](grades/9b57aeb88ab7b429e7b0628a145035ed21870cacf84777a0ee0b68f6c3af40ce.json)

## M01 · In a multi-metric search for an imbalanced classifier, I want the winning model selected by equal weight per class. Which metric and refit setting accomplish that?

参考答案：Balanced accuracy averages recall across classes. Include balanced accuracy among the scorers and set refit to its scoring key.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · In a multi-metric search for an imbalanced classifier, I want the winning model selected by equal weight per class. Which metric and refit setting accomplish that? · [回答与片段](../bm25-flash-v1/test/M01.json) · [评分](grades/ef9517a281ee5c4867820cedfad349529b185ce23ff898b5587849cca39090b2.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · scikit-learn multi-metric search imbalanced classifier equal weight per class metric refit setting · [回答与片段](primary/rewrite/M01.json) · [评分](grades/712cb5c7e5caa0e7c602397b82dbafe538b8db47a33daf896bf8f13f1ff8055c.json)
- **查询拆解** · 证据 × · 内容 ✓ · 严格 ✓ · scikit-learn GridSearchCV multi-metric scoring refit balanced_accuracy equal weight per class imbalanced classifier / scikit-learn scoring balanced_accuracy average of recall per class imbalanced classification · [回答与片段](primary/decompose/M01.json) · [评分](grades/622766bd76cdfa5dd63af9dc70988327b091dc7dcc053c73d0835c4921d6b23b.json)

## M02 · I want calibrated probabilities for a soft voting classifier. How should I choose calibration data for each already trained voter, and how does weighted voting combine their probabilities?

参考答案：Fit each calibrator using data independent of the base classifier's training examples. Weight each voter's class probabilities and predict the class with the highest weighted average.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · I want calibrated probabilities for a soft voting classifier. How should I choose calibration data for each already trained voter, and how does weighted voting combine their probabilities? · [回答与片段](../bm25-flash-v1/test/M02.json) · [评分](grades/a4c40b30bdf88005c5942aa04a0acb221be6e16badd33df80a10a5e80851706b.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · soft voting classifier calibrated probabilities calibration data per voter weighted voting combine probabilities · [回答与片段](primary/rewrite/M02.json) · [评分](grades/e33b146017801ee16ec755a1ab16288bc4e0623a924fdc3cccad1bb1ee1bf367.json)
- **查询拆解** · 证据 ✓ · 内容 × · 严格 × · soft voting classifier calibrated probabilities calibration data each trained voter weighted voting combine probabilities / VotingClassifier soft voting weights average predicted probabilities calibration prefit estimators · [回答与片段](primary/decompose/M02.json) · [评分](grades/fc84014f2aa98dcd1036c2113b0a28b853135a64ef03f1214f17ebabc949f4b4.json)

## M03 · I need an unbiased per-row prediction feature for stacking. What restriction must my splitter satisfy, and what input does the stack's final estimator consume?

参考答案：Each example must appear in a test fold exactly once for cross_val_predict. The final estimator uses the base estimators' predictions as its input features.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · I need an unbiased per-row prediction feature for stacking. What restriction must my splitter satisfy, and what input does the stack's final estimator consume? · [回答与片段](../bm25-flash-v1/test/M03.json) · [评分](grades/caba329dae95b817fb16c6a5d13295cdcd0299d38d0258832f05f979887849c1.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · stacking cross_val_predict unbiased per-row predictions splitter restriction final estimator input · [回答与片段](primary/rewrite/M03.json) · [评分](grades/ebea7ccf5cea32d1c765bc884c1146b5987204290fd5939ca243646d8cfb69f9.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · cross_val_predict unbiased per-row predictions stacking splitter partition constraint groups / StackingClassifier final_estimator input cross_val_predict predictions passthrough · [回答与片段](primary/decompose/M03.json) · [评分](grades/30ac349a85f9e39d8d1dbe14f2d58300e1ef16205c52ca20b6253cb63231a9ac.json)

## M04 · My median-imputed dataset hides which measurements were absent. How can I expose this to a linear model, and how could histogram boosting instead learn from NaNs directly?

参考答案：Enable add_indicator to append binary missing-value indicators to the imputed features. Histogram gradient boosting natively supports NaNs and learns the routing direction at each split from the potential gain.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · My median-imputed dataset hides which measurements were absent. How can I expose this to a linear model, and how could histogram boosting instead learn from NaNs directly? · [回答与片段](../bm25-flash-v1/test/M04.json) · [评分](grades/f63791eb721c012a8abd892590f6f97b904cece18162efa34dde5f7ab53f155b.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · missing value imputation indicator features linear model HistGradientBoosting native NaN support · [回答与片段](primary/rewrite/M04.json) · [评分](grades/eab01b1edeee1d426c792bc42b988d47272f4cf17336b0c03c87421b5929941a.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · missing indicator imputer add_indicator linear model scikit-learn / HistGradientBoostingClassifier native support missing values NaN · [回答与片段](primary/decompose/M04.json) · [评分](grades/b88f17b10730d018277538a317330ff92ec1b5e05b489d7fa620bdbfc1c946d2.json)

## M05 · Outliers affect both sensor readings and prediction errors. Which scaler and which regression loss give me an outlier-resistant preprocessing and evaluation pair?

参考答案：Use RobustScaler for more robust center and range estimates. Use median absolute error, the median of the absolute residuals.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · Outliers affect both sensor readings and prediction errors. Which scaler and which regression loss give me an outlier-resistant preprocessing and evaluation pair? · [回答与片段](../bm25-flash-v1/test/M05.json) · [评分](grades/4f58e7e5388b7ba59c874b74068cf995839c779a296951efd2246a59ba5bc892.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · scikit-learn robust scaler outlier resistant preprocessing regression loss evaluation · [回答与片段](primary/rewrite/M05.json) · [评分](grades/e7f381c6d4c7babbb736ae1262efaefefaa6c4dc7bd959e3d4c1d2c9be49def6.json)
- **查询拆解** · 证据 × · 内容 × · 严格 × · robust scaler outlier resistant preprocessing scikit-learn / regression loss robust to outliers prediction errors scikit-learn · [回答与片段](primary/decompose/M05.json) · [评分](grades/8acefb30de114b187f2ccd2f907dbefb778b125e683140b6d5f9e0703627145a.json)

## M06 · I want to scale sparse counts and eliminate features with a fixed number of survivors chosen by univariate scores. How can I do both without centering the input?

参考答案：Use MaxAbsScaler or StandardScaler(with_mean=False) to preserve sparsity. Use SelectKBest with k set to the desired number of retained features.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · I want to scale sparse counts and eliminate features with a fixed number of survivors chosen by univariate scores. How can I do both without centering the input? · [回答与片段](../bm25-flash-v1/test/M06.json) · [评分](grades/ea1710fb64d2549dbc39894595d59abbfedf7243612dd1a1d70a8d1d45b83d0d.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · scikit-learn scale sparse counts without centering SelectKBest univariate feature selection · [回答与片段](primary/rewrite/M06.json) · [评分](grades/347006b3952cf0477e073aced4d46780104028ce6f024712fdc7f76d202bb8fa.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · MaxAbsScaler sparse data scale without centering / SelectKBest univariate feature selection sparse counts pipeline · [回答与片段](primary/decompose/M06.json) · [评分](grades/b6fd59f86fbe7f8155e8c1708f3e275837985e00071da1fba8db2ea9c9602028.json)

## M07 · We regress on a transformed target but report worst-case error in the target's original units. Which wrapper and metric fit those requirements?

参考答案：TransformedTargetRegressor transforms y for training and inverse-transforms predictions. Use max_error to report the largest absolute residual in the original target space.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · We regress on a transformed target but report worst-case error in the target's original units. Which wrapper and metric fit those requirements? · [回答与片段](../bm25-flash-v1/test/M07.json) · [评分](grades/f1a5431b1af10715eeb5011d37074224476c525d98f09fd0652308f9ce420ba8.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · scikit-learn TransformedTargetRegressor inverse transform predictions original units metric · [回答与片段](primary/rewrite/M07.json) · [评分](grades/5596d41eb2d3f0b2ab568f3a1398b677992a5fcf3471c5f410186dfca65e9ae6.json)
- **查询拆解** · 证据 × · 内容 ✓ · 严格 ✓ · TransformedTargetRegressor inverse transform predictions original units / regression metrics mean absolute error original target units scoring · [回答与片段](primary/decompose/M07.json) · [评分](grades/9c3c26c41faf477a693169d5f5215eaa15bf2921e395c416615a40e155254677.json)

## M08 · I have to shortlist forest features by an importance threshold. Which selector accepts a fitted importance measure, and what bias could make an ID-like column look too valuable?

参考答案：Use SelectFromModel with estimator importances and a threshold. Impurity-based forest importances favor high-cardinality features and can overstate the value of an ID-like column.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · I have to shortlist forest features by an importance threshold. Which selector accepts a fitted importance measure, and what bias could make an ID-like column look too valuable? · [回答与片段](../bm25-flash-v1/test/M08.json) · [评分](grades/1606e1082ce6d587355176430cf538d8b604b55e7cdc9cdf9afa773d792a3a92.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · scikit-learn feature selection SelectFromModel fitted feature importances threshold impurity-based importance bias high cardinality · [回答与片段](primary/rewrite/M08.json) · [评分](grades/e72f5e41e34f9f83671ae7fab7958de1c6fe41fa3603875a3799546e7cc6e53d.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · SelectFromModel feature selection with fitted estimator feature_importances_ threshold / feature importance bias high cardinality identifier column random forest impurity importance · [回答与片段](primary/decompose/M08.json) · [评分](grades/3dc977136f21429324bcdb97e4b8ec0d29959fefc451875f054bbbc3561686ba.json)

## M09 · In a stratified evaluation of a calibrated model, why should I check class presence in every fold even after choosing a class-aware splitter?

参考答案：StratifiedKFold approximately preserves each class proportion. With ensemble calibration a class missing from training gets zero probability for that pair; missing from test leaves no positive examples for its calibrator.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · In a stratified evaluation of a calibrated model, why should I check class presence in every fold even after choosing a class-aware splitter? · [回答与片段](../bm25-flash-v1/test/M09.json) · [评分](grades/898bf18da139977e66b6290db5c3a5608706bba8203cebe05b47fb16b39d5e77.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · stratified evaluation calibrated model class presence every fold class-aware splitter · [回答与片段](primary/rewrite/M09.json) · [评分](grades/fdbe2fa28f6bd2b4f8fe17cffe8ba0f4e882fc79227f7a217776048e204bb90f.json)
- **查询拆解** · 证据 × · 内容 ✓ · 严格 ✓ · stratified cross-validation class presence every fold class-aware splitter calibrated classifier / why check class presence in each fold after StratifiedKFold class-aware splitter · [回答与片段](primary/decompose/M09.json) · [评分](grades/51241874a669c07f49b3623c85e1a571f0d76f4afab10e1e36466adcd3f26a8b.json)

## M10 · I can afford exactly 14 sampled settings for a pipeline step named clf. How do I limit the randomized search and refer to that step's C parameter?

参考答案：Set RandomizedSearchCV n_iter=14 to sample 14 candidates, assuming enough possible settings. Use clf__C to address the nested parameter.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · I can afford exactly 14 sampled settings for a pipeline step named clf. How do I limit the randomized search and refer to that step's C parameter? · [回答与片段](../bm25-flash-v1/test/M10.json) · [评分](grades/bbe8e9b9ff940cdca2e01b824014f74d2779d7cd5ca15804c181d965215d0a8c.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · RandomizedSearchCV n_iter pipeline parameter C step name clf · [回答与片段](primary/rewrite/M10.json) · [评分](grades/4cdf8f06ce683ae8d75364af04705c80d366b9a31e327ab6f73474d90c98e425.json)
- **查询拆解** · 证据 × · 内容 × · 严格 × · RandomizedSearchCV n_iter parameter search pipeline step name parameter C / randomized search hyperparameter tuning pipeline step parameter naming clf__C · [回答与片段](primary/decompose/M10.json) · [评分](grades/0c242e69a128253ee720506165192464b8f90b46719ef95064e7f87b2e6a314a.json)

## M11 · I want to compare a categorical histogram boosting model to one-hot inputs. How does the default one-hot representation expand one field, and why might the native tree use fewer levels?

参考答案：One field with k known categories becomes k binary columns under the default encoding. Native categorical handling can split on nonordered categories; one-hot encoding can require greater tree depth for an equivalent split.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · I want to compare a categorical histogram boosting model to one-hot inputs. How does the default one-hot representation expand one field, and why might the native tree use fewer levels? · [回答与片段](../bm25-flash-v1/test/M11.json) · [评分](grades/803875e91412319a0d942b2ba64f8374ebc398c8f25fb5acd7d0a45fd9bffdfe.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · scikit-learn HistGradientBoosting categorical features one-hot encoding native categorical splits max bins · [回答与片段](primary/rewrite/M11.json) · [评分](grades/ea84604f3e9aa35a40f9017c3e2cae51ea5c061ab1955ace15e9176f3cdef11b.json)
- **查询拆解** · 证据 × · 内容 × · 严格 × · HistGradientBoostingClassifier categorical_features one-hot encoding max_bins native categorical splits / gradient boosting categorical features one-hot encoding versus native categorical support tree splits · [回答与片段](primary/decompose/M11.json) · [评分](grades/7e4998c4c0a59569f10a420aceeb28dc3e845d3fc2810929f2a7ac7657707309.json)

## M12 · A fitted ensemble is used to rank five candidate classes per query, and a case counts if its true class is in the top two. Which metric implements this and how does ensemble-mode CalibratedClassifierCV aggregate fold probabilities before ranking?

参考答案：Use top_k_accuracy_score with k=2 for multiclass predictions. CalibratedClassifierCV with ensemble=True averages the probabilities of its fitted classifier-calibrator pairs.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · A fitted ensemble is used to rank five candidate classes per query, and a case counts if its true class is in the top two. Which metric implements this and how does ensemble-mode CalibratedClassifierCV aggregate fold probabilities before ranking? · [回答与片段](../bm25-flash-v1/test/M12.json) · [评分](grades/4833cae188c9102a76d05efcb67ebca287370ee0f381900a76bbaba3ecb7f7bb.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · CalibratedClassifierCV ensemble mode aggregate fold probabilities top_k_accuracy_score · [回答与片段](primary/rewrite/M12.json) · [评分](grades/42279adec278db1429626caa351bae645c01af86fd61610acffa4cbcbe89b13b.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · top_k_accuracy_score metric definition top two predicted classes ranking / CalibratedClassifierCV ensemble mode aggregate fold probabilities predict_proba averaging · [回答与片段](primary/decompose/M12.json) · [评分](grades/440dcbd4fda0014c1451e9b383214066bb0b5e89650621f834c02b700b21158e.json)

## M13 · I want all preprocessing branches to see the same inputs and to compare several transformation choices with a grid. What merges their outputs, and where do I obtain a table of search results?

参考答案：FeatureUnion fits branches independently and concatenates their output columns. Read cv_results_ from the fitted search and convert it to a pandas DataFrame.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · I want all preprocessing branches to see the same inputs and to compare several transformation choices with a grid. What merges their outputs, and where do I obtain a table of search results? · [回答与片段](../bm25-flash-v1/test/M13.json) · [评分](grades/daaedc857fcc66cfbadcfe5c265ad7d7a211f35694f240407b88d99adb9be5d8.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · ColumnTransformer combine preprocessing outputs with Pipeline GridSearchCV cv_results_ table · [回答与片段](primary/rewrite/M13.json) · [评分](grades/22b0c643e8927dab501f1cef3c60aed18b4f9ed5bf1e488bf5b0d472b57c9c34.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · ColumnTransformer combine preprocessing branches same inputs FeatureUnion merge transformer outputs / GridSearchCV results table cv_results_ attribute compare parameter settings · [回答与片段](primary/decompose/M13.json) · [评分](grades/4653ba55f01b0928376ae9cebd565a179c31b8ac90ab33479407fbd412e4c3e0.json)

## M14 · My dataset has very many postal codes. What does stronger smoothing do in binary target encoding, and how can I compare several smoothing values within a named preprocessing pipeline step enc?

参考答案：A larger smoothing factor puts more weight on the global target mean. Use the nested parameter name enc__smooth for the step. Supply the candidate values in GridSearchCV's param_grid.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · My dataset has very many postal codes. What does stronger smoothing do in binary target encoding, and how can I compare several smoothing values within a named preprocessing pipeline step enc? · [回答与片段](../bm25-flash-v1/test/M14.json) · [评分](grades/5ba9f5256d4d657310f6804cf4496ea10c66dae5c5908ca7cef123b9c2516fcc.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · binary target encoding smoothing parameter high cardinality postal codes compare smoothing values pipeline named step enc · [回答与片段](primary/rewrite/M14.json) · [评分](grades/cb7df4c1dd27aa29d61e16f6c0303269896f0c4d42b8c521424e0ffd40a77162.json)
- **查询拆解** · 证据 × · 内容 × · 严格 × · binary target encoding smoothing parameter effect high-cardinality categorical features scikit-learn / compare multiple smoothing values target encoder named preprocessing pipeline step enc scikit-learn · [回答与片段](primary/decompose/M14.json) · [评分](grades/765775b74b945d70f46c9312b5f4ab28c0d8bbfe92ce8c0222ac1c154871cad9.json)

## M15 · I want one CV call to report fit time and negative MSE as well as another score. Which function returns those results and why does it negate MSE?

参考答案：Use cross_validate with multiple scorers; its result contains per-scorer test values and fit_time. Scorers follow a higher-is-better convention so neg_mean_squared_error negates the loss.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · I want one CV call to report fit time and negative MSE as well as another score. Which function returns those results and why does it negate MSE? · [回答与片段](../bm25-flash-v1/test/M15.json) · [评分](grades/f9d1fbb336200c981071635a28eb1dff2aac7dfa14b9cf0ccd8beb60c22efde7.json)
- **整句改写** · 证据 × · 内容 ✓ · 严格 ✓ · cross_validate return fit time and negated MSE scoring neg_mean_squared_error · [回答与片段](primary/rewrite/M15.json) · [评分](grades/eada0cdb8a4c8f18cb3afffea640bd8889411879264429a078af917c062b8ba3.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · cross_validate function return dict fit_time score neg_mean_squared_error multiple metrics / why neg_mean_squared_error negated scoring convention higher is better · [回答与片段](primary/decompose/M15.json) · [评分](grades/a87c34c8690b0385830701bc0ea2981af082731e59e12b12b70e2f7b1c28482c.json)

## M16 · For an imbalanced multilabel tagger, can I replace exact-set accuracy with top-k accuracy to give partial credit? What alternative counts individual label mistakes?

参考答案：Subset accuracy requires an exact label-set match. Top-k accuracy is for binary or multiclass, not multilabel targets. Hamming loss counts individual incorrect labels averaged over examples and labels.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · For an imbalanced multilabel tagger, can I replace exact-set accuracy with top-k accuracy to give partial credit? What alternative counts individual label mistakes? · [回答与片段](../bm25-flash-v1/test/M16.json) · [评分](grades/9b8f8dc426bc1713f1e58961a53e09c20a1d187286aa807605ab981768243949.json)
- **整句改写** · 证据 × · 内容 ✓ · 严格 ✓ · multilabel classification top-k accuracy partial credit vs subset accuracy Hamming loss label-wise evaluation · [回答与片段](primary/rewrite/M16.json) · [评分](grades/664a652c424e96bc1e950910d7a1cee942783c379740a7d3210f7df20869fe54.json)
- **查询拆解** · 证据 × · 内容 ✓ · 严格 ✓ · multilabel classification top-k accuracy partial credit subset accuracy alternative / multilabel classification hamming loss label-wise evaluation metric · [回答与片段](primary/decompose/M16.json) · [评分](grades/b36abe26f65f2e402863680ed579c1b2e814023371e781f53901c0e5bca248e7.json)

## M17 · For a polynomial regression with two numeric inputs, what six columns do default degree-two features generate, and how can I name the transformed features going into the pipeline's regressor?

参考答案：The columns are 1, x1, x2, x1 squared, x1*x2 and x2 squared. Slice off the final estimator and call pipe[:-1].get_feature_names_out().

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · For a polynomial regression with two numeric inputs, what six columns do default degree-two features generate, and how can I name the transformed features going into the pipeline's regressor? · [回答与片段](../bm25-flash-v1/test/M17.json) · [评分](grades/6a49f663d07182e166f233990ecb0dad04da878c131974715c53ee1f848f3155.json)
- **整句改写** · 证据 ✓ · 内容 ✓ · 严格 ✓ · PolynomialFeatures degree 2 two input features output columns feature names get_feature_names_out pipeline regressor · [回答与片段](primary/rewrite/M17.json) · [评分](grades/05e9707b6b2bae08706f725cdc051676bee5b1b0ed6873df48333edb172918af.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · PolynomialFeatures degree 2 two input features output feature names interaction terms / get_feature_names_out PolynomialFeatures pipeline feature names regressor · [回答与片段](primary/decompose/M17.json) · [评分](grades/00e84651c208092b90c1a3ff087e7ed6c27ff5c9d52619641ebe518581462ebe.json)

## M18 · For a multiclass experiment I want a baseline that always predicts the majority class but reports class priors as probabilities. How can I also retain each fitted baseline and its test indices for later inspection during CV?

参考答案：Use DummyClassifier(strategy='prior'), which selects the most frequent class and returns class priors as probabilities. Request return_estimator=True and return_indices=True with cross_validate.

- **原问题 BM25** · 证据 ✓ · 内容 ✓ · 严格 ✓ · For a multiclass experiment I want a baseline that always predicts the majority class but reports class priors as probabilities. How can I also retain each fitted baseline and its test indices for later inspection during CV? · [回答与片段](../bm25-flash-v1/test/M18.json) · [评分](grades/bf0a7d4181c9fe6844bdee4907eebb3b07656685012530a95be2b563f602b56b.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · DummyClassifier strategy prior multiclass baseline predict_proba class priors cross-validation return_estimator cv indices · [回答与片段](primary/rewrite/M18.json) · [评分](grades/93ef3d682d3f11e04836be80b9d35ddc23823b76e8fc8d801f9c00c20f51d591.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · DummyClassifier strategy most_frequent predict_proba class prior probabilities / cross-validation retain fitted estimators and test indices return_estimator return_indices · [回答与片段](primary/decompose/M18.json) · [评分](grades/8e47832268b0c4510c5ebb0c5be1510b616e394f8f4e5f23f0aa4975cc8cf5c4.json)

## M19 · After halving tunes a gradient booster, I want to extend its fitted sequence of trees. How does halving allocate resources across candidates and which setting permits additional weak learners later?

参考答案：Start many candidates at low resources; promote selected candidates and give the survivors more resources. Use warm_start=True with the fitted GradientBoosting estimator to add estimators.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · After halving tunes a gradient booster, I want to extend its fitted sequence of trees. How does halving allocate resources across candidates and which setting permits additional weak learners later? · [回答与片段](../bm25-flash-v1/test/M19.json) · [评分](grades/e87e91a37b3b93d3c5e457039206efd228361483b0c0025cbe5a5c4e6bdf0a58.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · HalvingGridSearchCV resource allocation successive halving candidates warm_start additional estimators gradient boosting · [回答与片段](primary/rewrite/M19.json) · [评分](grades/51fc580d0babf7fe369931d9630fb74734c6dd2dfe8889098e944bf4287e5d4f.json)
- **查询拆解** · 证据 ✓ · 内容 ✓ · 严格 ✓ · HalvingGridSearchCV successive halving resource allocation across candidate parameters n_resources / GradientBoostingClassifier warm_start parameter add more estimators trees · [回答与片段](primary/decompose/M19.json) · [评分](grades/e38e04a0acbc7f4955f1c7bb6e5d3da42a7cefdf18854ce90bd7bed89ba95a29.json)

## M20 · A sensor pipeline uses distance-based imputation. Can neighbors differ for two missing measurements in one row, and how do I evaluate the imputed-data classifier repeatedly on the exact same randomized folds across calls?

参考答案：Yes. For each feature, neighbors need an observed value for that feature, so the sets can differ. For a randomized CV splitter pass an integer random_state so repeated split calls give the same folds.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · A sensor pipeline uses distance-based imputation. Can neighbors differ for two missing measurements in one row, and how do I evaluate the imputed-data classifier repeatedly on the exact same randomized folds across calls? · [回答与片段](../bm25-flash-v1/test/M20.json) · [评分](grades/bfa2eda64bb31146086a86199b0504cc4375966dcf1dc41c354c498865a98093.json)
- **整句改写** · 证据 × · 内容 ✓ · 严格 ✓ · KNNImputer neighbors differ per missing value in same row; cross_val_score repeated identical random folds random_state · [回答与片段](primary/rewrite/M20.json) · [评分](grades/51ffa3e5d1c627a1ee5a6d0d35c7890e15121bff0e9278c846f37a2d72081d36.json)
- **查询拆解** · 证据 × · 内容 ✓ · 严格 ✓ · KNNImputer nearest neighbors per missing value different neighbors within same sample row / cross_val_score repeated identical random folds same random_state KFold evaluate imputed data classifier · [回答与片段](primary/decompose/M20.json) · [评分](grades/857e61638a993b28eba06fb348e72f85d9dffc0eb15f73e7fcb7f99ce7d8c2de.json)

## M21 · A regression pipeline is judged by squared loss but my report needs a number in the same units as y. What metric should I report and which samples should be used after selecting hyperparameters?

参考答案：Report RMSE, the square root of MSE, in the units of the target. Evaluate on held-out samples that were not used in grid search.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · A regression pipeline is judged by squared loss but my report needs a number in the same units as y. What metric should I report and which samples should be used after selecting hyperparameters? · [回答与片段](../bm25-flash-v1/test/M21.json) · [评分](grades/5cf0f20ebf35646562d6f8f05c283ffb3aa335a080f895305b23ac97bae3189e.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · regression pipeline squared loss metric same units as y root mean squared error evaluate on test samples after hyperparameter selection · [回答与片段](primary/rewrite/M21.json) · [评分](grades/378b9ddc2c45b9e71b0006cbe49d7b9f138ebc5fb356891ae28951ef038ba28f.json)
- **查询拆解** · 证据 × · 内容 ✓ · 严格 ✓ · scikit-learn regression pipeline squared loss metric same units as y RMSE root mean squared error / scikit-learn evaluate model after hyperparameter selection test set or cross-validation samples · [回答与片段](primary/decompose/M21.json) · [评分](grades/3bafca858e9017308a38975842351d426e08fb17faa21be5c0369983f70ddd55.json)

## M22 · A classifier supplies no feature coefficients. How could I still greedily select a subset, and how can a splitter produce separately shuffled train/test draws with repeatable randomness?

参考答案：SequentialFeatureSelector can evaluate subsets without coef_ or feature_importances_. Use ShuffleSplit with an explicit random_state seed.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · A classifier supplies no feature coefficients. How could I still greedily select a subset, and how can a splitter produce separately shuffled train/test draws with repeatable randomness? · [回答与片段](../bm25-flash-v1/test/M22.json) · [评分](grades/3bc5e2a89bf782841ef0e9aa3e9d812d6f76e3300463d75bcca416838b06326a.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · scikit-learn greedy feature selection without coefficients; train_test_split separate shuffling random_state repeatable · [回答与片段](primary/rewrite/M22.json) · [评分](grades/2f35f1b414b0ea440626acff59cb0802e3f57ec81849a732f96eba927769089c.json)
- **查询拆解** · 证据 × · 内容 × · 严格 × · greedy forward feature selection without estimator coefficients scikit-learn SequentialFeatureSelector / train_test_split separate shuffled train and test draws repeatable randomness random_state · [回答与片段](primary/decompose/M22.json) · [评分](grades/d09ca4c80fdaf5a6c27cc5a380966aa4cecacecda001e8dc8d1059aff562f260.json)

## M23 · A sample can lack an integer-coded reading. I want to inspect missingness for every column before checking whether features with few observed values look spuriously important in a forest. How do I encode -1 and keep every indicator? What independent importance check does the guide suggest?

参考答案：Use MissingIndicator with missing_values=-1. Specify features="all" so every input has an indicator. Use permutation importance on held-out data to check the training-based impurity ranking.

- **原问题 BM25** · 证据 × · 内容 × · 严格 × · A sample can lack an integer-coded reading. I want to inspect missingness for every column before checking whether features with few observed values look spuriously important in a forest. How do I encode -1 and keep every indicator? What independent importance check does the guide suggest? · [回答与片段](../bm25-flash-v1/test/M23.json) · [评分](grades/004d6d485cef0b5ce93c8dc5a328e70e400f41fc3046a5c5423d0c689fe55a13.json)
- **整句改写** · 证据 × · 内容 × · 严格 × · scikit-learn missing values integer encode -1 keep all indicator features check feature importance permutation importance · [回答与片段](primary/rewrite/M23.json) · [评分](grades/4941a9e570a052d4334d2396756fd6c2a043ff9d844a9227d45713b46d1eb252.json)
- **查询拆解** · 证据 × · 内容 × · 严格 × · OneHotEncoder handle_unknown ignore encode missing values as -1 keep all indicator features / permutation importance alternative to impurity-based feature importance random forest scikit-learn · [回答与片段](primary/decompose/M23.json) · [评分](grades/bb8407ab2455ec977b7ee82c824a49579587f344da8c9fc33f7583847fcfd638.json)

## M24 · For a class-probability service with limited memory, how can I keep a single calibrated model and use CV predictions to fit its calibrator? What makes shuffled validation risky for timestamped articles?

参考答案：Use ensemble=False. The calibrator learns from out-of-fold predictions, and one full-data classifier-calibrator pair serves predictions. Randomly shuffling timestamped articles can make train and validation examples artificially similar in time, inflating validation performance.

- **原问题 BM25** · 证据 × · 内容 ✓ · 严格 ✓ · For a class-probability service with limited memory, how can I keep a single calibrated model and use CV predictions to fit its calibrator? What makes shuffled validation risky for timestamped articles? · [回答与片段](../bm25-flash-v1/test/M24.json) · [评分](grades/5180bc98c714606496a50f617871476c15168b7c9e9e5f2acc88224ce58db94c.json)
- **整句改写** · 证据 × · 内容 ✓ · 严格 ✓ · calibration cross-validation predictions fit calibrator single model memory; shuffled validation risky time-ordered data · [回答与片段](primary/rewrite/M24.json) · [评分](grades/1fd791b2369f5751cabcf36419c67208d9710cfaf00b653548038d95e7442222.json)
- **查询拆解** · 证据 × · 内容 ✓ · 严格 ✓ · CalibratedClassifierCV ensemble False cv predictions fit calibrator single model memory / time series cross-validation shuffled validation data leakage timestamped samples · [回答与片段](primary/decompose/M24.json) · [评分](grades/3b743303da5efcfc3d9d86a22f22f08370d7585d5447749df989eb638896ee0b.json)

## U01 · A GridSearchCV object was saved after trying 30 SVM configurations. Which exact parameter dictionary won my run?

参考答案：Insufficient evidence. The guide explains how the winning configuration is selected. Its identity requires the fitted search result or the run's scores.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · A GridSearchCV object was saved after trying 30 SVM configurations. Which exact parameter dictionary won my run? · [回答与片段](../bm25-flash-v1/test/U01.json) · [评分](grades/7ec166fe80838ce52f294bf03f8a3d7648688bdcdbd565f399c32342b1a96a1c.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · GridSearchCV best_params_ attribute retrieve winning parameter dictionary after fitting · [回答与片段](primary/rewrite/U01.json) · [评分](grades/d61156a40e25b086c335b6786ccc1c203d1274a3f431081f2450199fa04988f1.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · GridSearchCV best_params_ attribute retrieve best parameter settings after fitting / GridSearchCV cv_results_ params ranking best estimator parameters · [回答与片段](primary/decompose/U01.json) · [评分](grades/394769e6b94cf8b0f4fa714bdf67120a68f0514fe469694739981268581dccaf.json)

## U02 · My deployed text model encodes the merchant field with OneHotEncoder. Give the exact output column index for merchant QX-917.

参考答案：Insufficient evidence. Learned categories depend on the training data. The fitted encoder, its ordering and configuration are missing.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · My deployed text model encodes the merchant field with OneHotEncoder. Give the exact output column index for merchant QX-917. · [回答与片段](../bm25-flash-v1/test/U02.json) · [评分](grades/360d76e18641f0d9c577cad440ebe81a566e0952c0970c066ea5cbd59bfb7605.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · OneHotEncoder output column index for specific category value · [回答与片段](primary/rewrite/U02.json) · [评分](grades/03f23e114e49d5ceacf9b2ac86e91e378887b2c7ce8a10f2ed6279897ab897eb.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · OneHotEncoder get_feature_names_out output column order categories index / OneHotEncoder handle_unknown infrequent categories feature names output columns · [回答与片段](primary/decompose/U02.json) · [评分](grades/8743021d794ea470407a126de4083d9a2df13485e3dea0a65cbbbaab0910fe7b.json)

## U03 · A KNN imputer is filling the first glucose reading in my CSV. What exact floating-point value will it write?

参考答案：Insufficient evidence. The value depends on the row, fitted training neighbors and weighting. Their values are absent.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · A KNN imputer is filling the first glucose reading in my CSV. What exact floating-point value will it write? · [回答与片段](../bm25-flash-v1/test/U03.json) · [评分](grades/065bdef42f2483196cb0ae54ad15b966308abab6b0f205a431f6bc5e444022ce.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · KNNImputer fill missing value output floating-point value · [回答与片段](primary/rewrite/U03.json) · [评分](grades/e48242032595951f47d6905b14d9f81fa37a3082a933952fbe10f85b8d3417df.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · KNNImputer transform imputed values floating-point output missing values / KNNImputer fill_value missing_values imputation output dtype · [回答与片段](primary/decompose/U03.json) · [评分](grades/f9d3df1ddf77b8593a33acc9c5e6da0f76c3a56fbaccc74e6319d2374fbf695e.json)

## U04 · Will switching this deployed classifier to isotonic calibration raise its AUROC by at least 0.02 on next month's traffic?

参考答案：Insufficient evidence. The method can change ranking through ties. A numerical change on future traffic requires predictions and labels from that population.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · Will switching this deployed classifier to isotonic calibration raise its AUROC by at least 0.02 on next month's traffic? · [回答与片段](../bm25-flash-v1/test/U04.json) · [评分](grades/15c8877e74fb82a7bc461f3ab33262cb2a2b58ee708d49003a467ff5e7704d4f.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · isotonic calibration classifier effect on AUROC probability calibration · [回答与片段](primary/rewrite/U04.json) · [评分](grades/8d590129be3593dc6c7309ee029a790d94858b26175d49d7398ac7e383264d61.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · probability calibration comparison isotonic sigmoid effect on ranking metrics AUROC / CalibratedClassifierCV isotonic calibration user guide · [回答与片段](primary/decompose/U04.json) · [评分](grades/bbe132d939a508c0b946369f58c4a130d51c25e1f2f8c6192b94d3c8812e0c6f.json)

## U05 · A production report shows balanced accuracy of 0.82. How many false positives were there in its positive-versus-negative confusion matrix?

参考答案：Insufficient evidence. Balanced accuracy averages two rates. The single score does not identify the individual rates or class counts.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · A production report shows balanced accuracy of 0.82. How many false positives were there in its positive-versus-negative confusion matrix? · [回答与片段](../bm25-flash-v1/test/U05.json) · [评分](grades/e396bbcd63148339e23533a7a55f016c73c9266878b5e6ee00b3975a271972d4.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · balanced accuracy confusion matrix false positives positive negative class · [回答与片段](primary/rewrite/U05.json) · [评分](grades/2f3e450108169bed5009498f3eac49aa65bee969008ab0f2d8fc63814aaad86e.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · balanced accuracy confusion matrix false positives positive negative class / balanced accuracy formula sensitivity specificity confusion matrix · [回答与片段](primary/decompose/U05.json) · [评分](grades/de2dfb2cce2ade270eb6f8ff7fbe237e8c5302c26b1b4775bd16f927e996d807.json)

## U06 · A 200-tree model has held-out R-squared of 0.70. What was its mean squared error in dollars squared?

参考答案：Insufficient evidence. R-squared gives a ratio to target variation. Target variation and the corresponding sample normalization or the observed residuals are missing.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · A 200-tree model has held-out R-squared of 0.70. What was its mean squared error in dollars squared? · [回答与片段](../bm25-flash-v1/test/U06.json) · [评分](grades/ab8f54bf342091b1c7a25e9cd3a7271bda737e4c233d924eae6277abb44011de.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · RandomForestRegressor 200 trees held-out R-squared 0.70 mean squared error dollars squared · [回答与片段](primary/rewrite/U06.json) · [评分](grades/535a56f21dfdb18e0ae40fdd9a0e0af1d62cf693343987d774e7daac7479e22a.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · random forest regressor mean squared error R-squared relationship · [回答与片段](primary/decompose/U06.json) · [评分](grades/3bc61cb54178808f209aa4cbc02d8aa3caac93a337c60b61e8516b600f344c42.json)

## U07 · For HistGradientBoostingClassifier, which child receives a missing measurement at node 17 of my fitted tree?

参考答案：Insufficient evidence. Training learns routing per split. The direction at this node requires the fitted tree or its training information.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · For HistGradientBoostingClassifier, which child receives a missing measurement at node 17 of my fitted tree? · [回答与片段](../bm25-flash-v1/test/U07.json) · [评分](grades/8d7b95cd9ba46f1c13eeec0e2d6274a371f9acb9830d284ae75c209954050d12.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · HistGradientBoostingClassifier missing values decision tree node default direction child · [回答与片段](primary/rewrite/U07.json) · [评分](grades/9e87dd31daa1a50eae825c7e82e67625aa7e5cbfb4675dd035bb055680452906.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · HistGradientBoostingClassifier missing values default direction child node prediction · [回答与片段](primary/decompose/U07.json) · [评分](grades/b68ddb2b94fd51dffefce5d29f2b4c892d5dd39bab021486a6acc422e08f8515.json)

## U08 · My search used n_jobs=-1 on four hosts. How many seconds will the next 12-configuration run take?

参考答案：Insufficient evidence. Parallel fitting is documented, but workload size, hardware, scheduling and measured fit times for this run are missing.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · My search used n_jobs=-1 on four hosts. How many seconds will the next 12-configuration run take? · [回答与片段](../bm25-flash-v1/test/U08.json) · [评分](grades/5713936e70c035ab6d75a75831df4cfe628427948e25b2813cb3acaaaeb18133.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · scikit-learn n_jobs=-1 parallel jobs number of hosts runtime seconds configuration run · [回答与片段](primary/rewrite/U08.json) · [评分](grades/5ba5d583ed022844bd5383f0766af4fc381a0d2d1ccd63356530c6aa8f8e72c4.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · n_jobs parameter parallel jobs scikit-learn user guide / parallel computing n_jobs configuration runtime scaling · [回答与片段](primary/decompose/U08.json) · [评分](grades/3e184c37f9c02d5ebc79739919a912b1ae3735e184cbf9639a488fa3c2dc598a.json)

## U09 · Which scikit-learn release after 1.6.1 first changed the default for the account-tier encoder in our internal fork?

参考答案：Insufficient evidence. The snapshot describes upstream encoding behavior. A later release history and the internal fork's changes are outside the corpus.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · Which scikit-learn release after 1.6.1 first changed the default for the account-tier encoder in our internal fork? · [回答与片段](../bm25-flash-v1/test/U09.json) · [评分](grades/debc791ae77c9118a547c4386e2ff9268e4a21ef20c69669a8b288b351f519e0.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · scikit-learn release after 1.6.1 default change account-tier encoder internal fork · [回答与片段](primary/rewrite/U09.json) · [评分](grades/2f3fafda95dc15d9805297fcbf3be007b2754dc9d84260d1063513d7d97a264c.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · scikit-learn release notes default parameter change encoder / scikit-learn 1.6.1 changelog default behavior change encoder · [回答与片段](primary/decompose/U09.json) · [评分](grades/2ce7dfca91b2b5eeb214d9bce318f19cd5e3be1b13b5922eaea811038cc74779.json)

## U10 · My stored calibration diagram has one point per bin. How many positive cases were in bin three if all I know is that the fraction of positives there was 0.6?

参考答案：Insufficient evidence. The y coordinate supplies a fraction. The number of examples in that bin is missing.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · My stored calibration diagram has one point per bin. How many positive cases were in bin three if all I know is that the fraction of positives there was 0.6? · [回答与片段](../bm25-flash-v1/test/U10.json) · [评分](grades/0e68a34de4a9e78867e0af147d502668e50000665f54074bf9d2c7990dda4de4.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · calibration curve bins fraction of positives number of samples per bin scikit-learn · [回答与片段](primary/rewrite/U10.json) · [评分](grades/1663205be149edf73abd1c532f86d39c78379c910e25749d10f2e861e8ee381c.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · calibration curve one point per bin fraction of positives bin count / calibration_curve returns fraction of positives per bin number of samples · [回答与片段](primary/decompose/U10.json) · [评分](grades/9eda227ab57ab60cae2b6eb3f08c5d89f36f4eab05bb057ca2cdc43eadc86b86.json)

## U11 · The deployed selector kept four input columns. What were their original names in yesterday's lab result?

参考答案：Insufficient evidence. Names can be inspected from a fitted preprocessing pipeline. The actual fitted selector and input feature names are missing.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · The deployed selector kept four input columns. What were their original names in yesterday's lab result? · [回答与片段](../bm25-flash-v1/test/U11.json) · [评分](grades/f6e0fad2af23e775476e42298f4c19082dc42259a31dfef2c6beacd79055147a.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · scikit-learn 1.6.1 user guide feature selection selector get_support original feature names input columns · [回答与片段](primary/rewrite/U11.json) · [评分](grades/2427ea3991f699a7963c152effd2d5b2a7c740a9996aaf4ca7f554fca64bf948.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · feature selection get_support original feature names input columns / SelectKBest get_support indices original feature names · [回答与片段](primary/decompose/U11.json) · [评分](grades/4f5a9c12727175068768d2dd828971e4b5729f9263dd38b014232d50e4e8913f.json)

## U12 · Our team says missing entries were encoded by a negative integer before imputation. Which sentinel did our ingestion job actually use?

参考答案：Insufficient evidence. The placeholder is configurable and minus one is only an example. The ingestion configuration or observed schema is missing.

- **原问题 BM25** · 证据 — · 内容 ✓ · 严格 ✓ · Our team says missing entries were encoded by a negative integer before imputation. Which sentinel did our ingestion job actually use? · [回答与片段](../bm25-flash-v1/test/U12.json) · [评分](grades/86154c5b0cdcfe9d0d38647d110341253ed967bb827d802fb8bd28f943a154dd.json)
- **整句改写** · 证据 — · 内容 ✓ · 严格 ✓ · missing values encoded negative integer sentinel before imputation · [回答与片段](primary/rewrite/U12.json) · [评分](grades/22746c340ac16a4280022a56ecdaa59a074406c5fab0b80be3867ad091bccfca.json)
- **查询拆解** · 证据 — · 内容 ✓ · 严格 ✓ · missing values encoded as negative integer sentinel before imputation / imputation missing_values sentinel value negative integer · [回答与片段](primary/decompose/U12.json) · [评分](grades/369c7266cedc84a0598e8a7e170a297e9f1d0b69487f5c6bb46b56c0ef385c59.json)

