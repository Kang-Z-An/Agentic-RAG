# BM25 + DeepSeek Flash: held-out answers

Each entry links to its full request, retrieved excerpts, citation map, reply, timing and receipt. The content review was performed by Codex against the substantive reference facts after generation. It is separate from a claim-level citation audit or blinded human grading.

## S01  On a binary reliability diagram, what do the two coordinates of a point represent?

**Review:** covered. Response supplies the substantive reference answer.

On a binary reliability diagram (calibration curve), the x-axis represents the predicted probability (`predict_proba`) of the model, and the y-axis represents the frequency of the positive label—more precisely, an estimation of the conditional event probability P(Y=1 | predict_proba) [E1]. In scikit-learn, the x-axis is the average predicted probability within each bin, and the y-axis is the fraction of positives (proportion of samples whose class is the positive class) in that bin [E1].

[Retrieved evidence and API receipt](test/S01.json)

## S02  A calibrated binary classifier must keep its original score ordering. Which calibration method should I use and why might the alternative change ROC AUC?

**Review:** covered. Response supplies the substantive reference answer.

Use `method="sigmoid"`. The documentation states that if you strictly want to keep the ranking and thus AUC scores, use `method="sigmoid"`, which is a strictly monotonic transformation and thus keeps the ranking [E1].

The alternative, `method="isotonic"`, may change ROC AUC because isotonic regression introduces ties in the predicted probabilities [E1]. The docs note that ranking metrics like ROC-AUC might differ after calibration when using `method="isotonic"` for this reason [E1].

[Retrieved evidence and API receipt](test/S02.json)

## S03  How does multiclass probability calibration turn separate binary calibrations into a valid probability vector?

**Review:** covered. Response supplies the substantive reference answer.

Multiclass calibration works by calibrating each class separately in a one-vs-rest fashion, then normalizing the results. Specifically:

- Isotonic and sigmoid regressors only support 1-dimensional (binary) data, but are extended to multiclass when the `base_estimator` supports multiclass predictions [E1].
- For multiclass predictions, `CalibratedClassifierCV` calibrates each class separately in an OvR fashion [E1].
- When predicting probabilities, the calibrated probabilities for each class are predicted separately; because they do not necessarily sum to one, a postprocessing step normalizes them [E1].
- During fitting, when the data is multiclass, a calibrator is fit for every class [E4].

The excerpts do not specify the exact normalization formula or procedure beyond stating that a postprocessing normalization is performed [E1].

[Retrieved evidence and API receipt](test/S03.json)

## S04  My schema contains constant sensor channels. What will an unconfigured VarianceThreshold remove?

**Review:** covered. Response supplies the substantive reference answer.

An unconfigured `VarianceThreshold` removes all zero-variance features, i.e., features that have the same value in all samples [E2]. Therefore, constant sensor channels (same value in every sample) will be removed.

[Retrieved evidence and API receipt](test/S04.json)

## S05  If I specify seven input features out of ten, how many greedy selection rounds do forward and backward SFS take, and must they agree?

**Review:** covered. Response supplies the substantive reference answer.

Forward SFS would take 7 iterations, while backward SFS would take 3 iterations [E1]. They are not guaranteed to agree: "In general, forward and backward selection do not yield equivalent results" [E1].

[Retrieved evidence and API receipt](test/S05.json)

## S06  How does RFECV decide the number of features to retain?

**Review:** covered. Response supplies the substantive reference answer.

RFECV performs RFE inside a cross-validation loop to find the optimal number of features [E1]. Specifically, an RFE selector is fitted on the different cross-validation splits (provided by the `cv` parameter), and the performance of the RFE selector is evaluated using `scorer` for different numbers of selected features and aggregated together [E1]. Finally, the scores are averaged across folds, and the number of features selected is set to the number that maximizes the cross-validation score [E1].

[Retrieved evidence and API receipt](test/S06.json)

## S07  I want variation across columns to inform an imputation. How is IterativeImputer different from a univariate imputer in what information it can use?

**Review:** covered. Response supplies the substantive reference answer.

A univariate imputer imputes values in the i-th feature dimension using only non-missing values in that feature dimension (e.g., SimpleImputer) [E1]. By contrast, multivariate imputation algorithms use the entire set of available feature dimensions to estimate the missing values (e.g., IterativeImputer) [E1].

IterativeImputer specifically models each feature with missing values as a function of other features, treating one feature column as output y and the other feature columns as inputs X, fitting a regressor on (X, y) for known y and then predicting the missing values of y [E5]. This is done iteratively in a round-robin fashion for each feature and repeated for max_iter rounds [E5].

SimpleImputer, as a univariate example, imputes using a provided constant or statistics (mean, median, or most frequent) of each column in which the missing values are located [E2].

[Retrieved evidence and API receipt](test/S07.json)

## S08  For a partly observed KNNImputer training column, what happens if a row has no defined distance to any training neighbor for that column?

**Review:** covered. Response supplies the substantive reference answer.

If a row has no defined distance to any training neighbor for that column, the training set average for that feature is used during imputation [E1]. If there is at least one neighbor with a defined distance, the weighted or unweighted average of the remaining neighbors is used instead [E1].

[Retrieved evidence and API receipt](test/S08.json)

## S09  Which flag keeps an entirely empty training column in the output of the default SimpleImputer, and what value does the documented example use?

**Review:** covered. Response supplies the substantive reference answer.

The flag is `keep_empty_features` [E1]. The documented example sets it to `True` (`imputer.set_params(keep_empty_features=True)`) and shows the empty column imputed with zeros [E1].

[Retrieved evidence and API receipt](test/S09.json)

## S10  Our evaluation protocol supplies one validation subset in advance. How do I encode its rows and the training-only rows in PredefinedSplit?

**Review:** covered. Response supplies the substantive reference answer.

Set `test_fold` to 0 for all samples in the validation subset and to -1 for all other samples (the training-only rows) [E3].

[Retrieved evidence and API receipt](test/S10.json)

## S11  If I run LeaveOneOut on 19 examples, how many fits do I need and how many examples are in each training set?

**Review:** covered. Response supplies the substantive reference answer.

For 19 examples, LeaveOneOut requires **19 fits**, and each training set contains **18 examples**.

Support: LeaveOneOut creates each learning set by taking all samples except one, so for n samples there are n different training sets and n different test sets [E2]. With n = 19, that gives 19 training sets (hence 19 fits) and each training set has 19 − 1 = 18 examples [E2].

[Retrieved evidence and API receipt](test/S11.json)

## S12  Which variable does the classifier permutation test shuffle, and what does a low p-value suggest?

**Review:** covered. Response supplies the substantive reference answer.

The classifier permutation test shuffles the **labels**: "In each permutation the labels are randomly shuffled, thereby removing any dependency between the features and the labels" [E1].

A low p-value "provides evidence that the dataset contains real dependency between features and labels and the classifier was able to utilize this to obtain good results" [E1][E2].

[Retrieved evidence and API receipt](test/S12.json)

## S13  What setting makes a parameter search stop with an exception as soon as fitting fails, and what score does a failed fit normally get?

**Review:** covered. Response supplies the substantive reference answer.

Setting `error_score="raise"` makes the parameter search raise an exception if a fit fails [E1]. By default, the score for failing parameter settings is `np.nan` [E1].

[Retrieved evidence and API receipt](test/S13.json)

## S14  In successive halving, how does factor=3 affect the nominal resource and candidate counts from one round to the next?

**Review:** covered. Response supplies the substantive reference answer.

With factor=3, from one round to the next the nominal resource per candidate is multiplied by 3, and the number of candidates is divided by 3 [E2]. Equivalently, n_resources_{i+1} = n_resources_i * factor and n_candidates_{i+1} = n_candidates_i // factor [E5].

[Retrieved evidence and API receipt](test/S14.json)

## S15  How do I express a grid where gamma varies for an RBF SVM but is never searched for the linear kernel?

**Review:** covered. Response supplies the substantive reference answer.

Use a list of two parameter dictionaries in `param_grid`: one for the linear kernel that includes only `C` and `kernel`, and one for the RBF kernel that includes `C`, `gamma`, and `kernel`. The documentation gives exactly this example: `param_grid = [{'C': [1, 10, 100, 1000], 'kernel': ['linear']}, {'C': [1, 10, 100, 1000], 'gamma': [0.001, 0.0001], 'kernel': ['rbf']}]`, which specifies one grid with a linear kernel and C values, and a second grid with an RBF kernel and the cross-product of C and gamma values [E1]. Thus gamma is varied only for the RBF kernel and is not searched for the linear kernel [E1].

[Retrieved evidence and API receipt](test/S15.json)

## S16  How do ExtraTrees choose a numeric split threshold when growing a node?

**Review:** incomplete. Declines to answer the requested threshold-selection rule.

The supplied documentation does not describe how ExtraTrees choose a numeric split threshold when growing a node. The excerpts cover HistGradientBoosting parallelism and histogram-based splitting [E1][E5], feature selection with SelectFromModel [E2], Binarizer thresholds [E3], and gradient boosting tree-size controls [E4], but none addresses ExtraTrees split-threshold selection. This cannot be determined from the provided documentation; information on ExtraTrees (or the underlying random-split mechanism) is missing.

[Retrieved evidence and API receipt](test/S16.json)

## S17  For a BaggingClassifier, which two switches control sampling with replacement on the row axis and on the feature axis?

**Review:** covered. Response supplies the substantive reference answer.

The two switches are `bootstrap` (for samples/rows) and `bootstrap_features` (for features). The documentation states that "``bootstrap`` and ``bootstrap_features`` control whether samples and features are drawn with or without replacement" [E1].

[Retrieved evidence and API receipt](test/S17.json)

## S18  Two voters choose different labels in a tied, equally weighted hard vote. How is the winning class selected?

**Review:** covered. Response supplies the substantive reference answer.

In a tie, the `VotingClassifier` selects the class based on ascending sort order [E2][E4]. The documentation's example shows classifier 1 predicting class 2 and classifier 2 predicting class 1, with class label 1 assigned to the sample [E2][E4].

[Retrieved evidence and API receipt](test/S18.json)

## S19  How do I encode increasing, decreasing and unconstrained input effects in histogram gradient boosting?

**Review:** covered. Response supplies the substantive reference answer.

Use the `monotonic_cst` parameter on the histogram gradient boosting estimator: for each feature, `1` = monotonic increase, `-1` = monotonic decrease, and `0` = no constraint [E5]. Example: `HistGradientBoostingRegressor(monotonic_cst=[1, -1, 0])` applies increase, decrease, and unconstrained effects to the three features respectively [E5].

Caveats: monotonic constraints only marginally constrain feature effects on the output [E1][E5], are not supported for multiclass classification [E1], and cannot be enforced on categorical features [E1].

[Retrieved evidence and API receipt](test/S19.json)

## S20  I need to compare document vectors by dot product after scaling each document individually. What does L2 normalization do to the rows?

**Review:** covered. Response supplies the substantive reference answer.

L2 normalization scales each sample (row) individually to have unit norm [E1][E5]. It is a stateless operation that treats samples independently [E5], and is useful when you plan to use a quadratic form such as the dot-product to quantify similarity between samples [E1]. L2 normalization is also known as spatial sign preprocessing [E2].

The documentation does not give the explicit formula (dividing each row by its L2 norm), but the example shows rows scaled to unit length, e.g. `[1., -1., 2.]` becomes `[0.40..., -0.40..., 0.81...]` [E5].

[Retrieved evidence and API receipt](test/S20.json)

## S21  What happens to an unseen category with OneHotEncoder(handle_unknown='infrequent_if_exist') when an infrequent bucket exists, and when it does not?

**Review:** covered. Response supplies the substantive reference answer.

When an unseen category is encountered during transform with `handle_unknown='infrequent_if_exist'`:

- **If an infrequent bucket exists** (i.e., there was an infrequent category during training): the unknown category is treated as infrequent, so its one-hot column is the infrequent category's column (not all zeros). In inverse transform, it is represented as `'infrequent_sklearn'` [E4]. Example: transforming `'dragon'` yields `[[0., 0., 1.]]`, matching the infrequent column [E2].

- **If no infrequent bucket exists** (infrequent support not configured or no infrequent category during training): the resulting one-hot encoded columns for that feature are all zeros. In inverse transform, the unknown category is denoted as `None` [E4]. This is also described generally as "all zeros or considered as an infrequent category if enabled" [E1][E3].

[Retrieved evidence and API receipt](test/S21.json)

## S22  Can a feature transformer without a transform method sit between two steps in a Pipeline? What rule applies to the last step?

**Review:** covered. Response supplies the substantive reference answer.

No. All steps except the last must be transformers, i.e. must have a `transform` method [E1][E2][E4]. So a feature transformer without a `transform` method cannot sit between two steps.

Rule for the last step: it may be any type — a transformer, a predictor, or a clustering estimator which might or might not have a `.predict(...)` method [E1]; more generally, "The last estimator may be any type (transformer, classifier, etc.)" [E2][E4]. The pipeline exposes the methods of the last estimator: if it has `transform`, the pipeline behaves like a transformer; if it has `predict`, the pipeline exposes that method [E1][E2].

[Retrieved evidence and API receipt](test/S22.json)

## S23  In a multiclass confusion matrix, does entry [2, 0] count items actually in class 0 or actually in class 2, assuming labels ordered 0,1,2?

**Review:** covered. Response supplies the substantive reference answer.

Entry [2, 0] counts items **actually in class 2** (true class = row index), predicted as class 0 (column index). [E1] states each row corresponds to the true class, and entry i,j is the number of observations actually in group i but predicted to be in group j.

[Retrieved evidence and API receipt](test/S23.json)

## S24  Why can an ordinary R-squared score on a nonconstant target be negative, and what score does predicting the evaluation target mean give?

**Review:** incomplete. Declines to explain negative R-squared or the mean baseline.

The supplied excerpts do not contain the definition or formula of R², nor any statement about when R² can be negative or what value it takes when predicting the evaluation target mean. Therefore:

- Why an ordinary R-squared score on a nonconstant target can be negative **cannot be determined** from these excerpts.
- What score predicting the evaluation target mean gives **cannot be determined** from these excerpts.

The only related fact available is that "R² gives the same ranking as squared error" [E1], and that `'r2'` is the scoring string name for `metrics.r2_score` [E2]. The missing information is the R² formula/definition and its behavior relative to the target mean.

[Retrieved evidence and API receipt](test/S24.json)

## M01  In a multi-metric search for an imbalanced classifier, I want the winning model selected by equal weight per class. Which metric and refit setting accomplish that?

**Review:** covered. Balanced accuracy and refit key both supplied.

Use **balanced accuracy** as the metric, and set **`refit` to that metric's name** (e.g., `refit="balanced_accuracy"`).

- Balanced accuracy "avoids inflated performance estimates on imbalanced datasets" and is "the macro-average of recall scores per class or, equivalently, raw accuracy where each sample is weighted according to the inverse prevalence of its true class" [E3].
- Macro-averaging "simply calculates the mean of the binary metrics, giving equal weight to each class" [E4].
- With multiple metrics, `refit` must be set to the metric (string) for which `best_params_` will be found and used to build `best_estimator_`; leaving it as `None` errors with multiple metrics [E1].

Note: the excerpts do not explicitly state that `balanced_accuracy` is a valid predefined scorer name, nor do they show the exact string form for the scorer; that specific naming cannot be confirmed from the supplied documentation.

[Retrieved evidence and API receipt](test/M01.json)

## M02  I want calibrated probabilities for a soft voting classifier. How should I choose calibration data for each already trained voter, and how does weighted voting combine their probabilities?

**Review:** covered. Disjoint calibration data and weighted soft-vote aggregation both supplied after one retry.

**Calibration data for already-trained voters:** The documentation only addresses calibrating an already fitted classifier via `CalibratedClassifierCV(estimator=FrozenEstimator(estimator))`, and states that "It is up to the user to make sure that the data used for fitting the classifier is disjoint from the data used for fitting the regressor" [E1]. So the calibration data must be disjoint from the data used to fit each voter; the docs do not specify further per-voter selection details.

**Weighted soft voting:** With soft voting, "the predicted class probabilities for each classifier are collected, multiplied by the classifier weight, and averaged. The final class label is then derived from the class label with the highest average probability" [E3]. Soft voting returns the class label as argmax of the sum of predicted probabilities [E3].

**Not determinable from the excerpts:** How calibration interacts with `VotingClassifier` weights (e.g., whether calibration is applied before or after weighting, or how to calibrate each voter within a soft-voting ensemble) is not described. The excerpts treat calibration [E1, E2] and weighted soft voting [E3] separately; no passage combines them.

[Retrieved evidence and API receipt](test/M02.json)

## M03  I need an unbiased per-row prediction feature for stacking. What restriction must my splitter satisfy, and what input does the stack's final estimator consume?

**Review:** incomplete. Omits the exactly-once test-set restriction.

**Splitter restriction:** The documentation does not state any explicit restriction on the splitter (e.g., that it must be a partitional/out-of-sample splitter). It only says the `final_estimator` is trained on out-samples using `cross_val_predict` internally to generalize and avoid over-fitting [E4]. Any specific requirement on the splitter's properties (such as non-overlapping folds) cannot be determined from these excerpts.

**Input to the final estimator:** The `final_estimator` uses the predictions of the `estimators` as input [E2]. More precisely, the predictions of each individual estimator are stacked together and used as input to the final estimator [E1]. For classifiers, the output of the estimators is controlled by `stack_method` (preference order: `predict_proba`, `decision_function`, `predict`) [E4].

[Retrieved evidence and API receipt](test/M03.json)

## M04  My median-imputed dataset hides which measurements were absent. How can I expose this to a linear model, and how could histogram boosting instead learn from NaNs directly?

**Review:** incomplete. Recognizes missingness indicators and native NaN support but omits split-specific routing learned from gain.

To expose which values were missing to a linear model, use `MissingIndicator`, which transforms a dataset into a binary matrix indicating the presence of missing values; this is described as useful in conjunction with imputation because preserving information about which values were missing can be informative [E1]. Also, both `SimpleImputer` and `IterativeImputer` have a boolean parameter `add_indicator` [E1]. (The excerpt does not spell out exactly how `add_indicator` behaves beyond its existence.)

For histogram boosting, `HistGradientBoostingClassifier` and `HistGradientBoostingRegressor` have built-in support for missing values, which avoids the need for an imputer [E2]; the documentation also states missing values are natively supported by the Hist version, removing the need for additional preprocessing such as imputation [E4]. The excerpts do not describe the internal mechanism by which NaNs are handled during tree building, so that detail cannot be determined from the supplied documentation.

[Retrieved evidence and API receipt](test/M04.json)

## M05  Outliers affect both sensor readings and prediction errors. Which scaler and which regression loss give me an outlier-resistant preprocessing and evaluation pair?

**Review:** review alternative. Names RobustScaler and several robust losses; the reference names median absolute error. A human reviewer should assess these alternatives for the evaluation use specified.

**Preprocessing (scaler):** Use `RobustScaler`. The docs state that if outliers are present, robust scalers or other transformers can be more appropriate [E1], and specifically that with many outliers, scaling using mean and variance is likely to not work well, in which case `RobustScaler` can be used as a drop-in replacement because it uses more robust estimates for center and range [E5].

**Evaluation (regression loss):** Use a robust loss such as `absolute_error` or `huber`. The gradient boosting docs list `absolute_error` as "a robust loss function for regression" and `huber` as "another robust loss function that combines least squares and least absolute deviation," with `alpha` controlling sensitivity to outliers [E2]. For evaluation, the docs also mention pinball loss for evaluating/tuning quantile regression models on data with non-symmetric noise and outliers [E3][E4].

**Caveat:** The excerpts do not explicitly pair a specific scaler with a specific loss as a recommended combination; that pairing is inferred from the separate statements above. Also, `RobustScaler` cannot be fitted to sparse inputs (though `transform` can be used on sparse inputs) [E5].

[Retrieved evidence and API receipt](test/M05.json)

## M06  I want to scale sparse counts and eliminate features with a fixed number of survivors chosen by univariate scores. How can I do both without centering the input?

**Review:** covered. Preserves sparsity and identifies fixed-count univariate selection.

To scale sparse counts without centering, use `MaxAbsScaler`, which "was specifically designed for scaling sparse data, and is the recommended way to go about this" [E1][E2]. Alternatively, `StandardScaler` can accept sparse matrices "as long as `with_mean=False` is explicitly passed to the constructor," otherwise a `ValueError` is raised because centering would break sparsity [E1][E2].

To eliminate features with a fixed number of survivors chosen by univariate scores, use `SelectKBest` with a scoring function; it "take[s] as input a scoring function that returns univariate scores and p-values" [E3], and the example shows `SelectKBest(f_classif, k=2).fit_transform(X, y)` reducing 4 features to 2 [E3].

For sparse data, `chi2`, `mutual_info_regression`, and `mutual_info_classif` "will deal with the data without making it dense" [E3][E4]. Note the `chi2`-test "should only be applied to non-negative features, such as frequencies" [E3][E4], which fits sparse counts.

The excerpts do not show a combined pipeline example, so the exact composition (e.g., `Pipeline` ordering) cannot be determined from the supplied documentation.

[Retrieved evidence and API receipt](test/M06.json)

## M07  We regress on a transformed target but report worst-case error in the target's original units. Which wrapper and metric fit those requirements?

**Review:** covered. Names the target-transform wrapper, inverse mapping and worst-error metric.

The wrapper is `TransformedTargetRegressor`: it transforms targets `y` before fitting and maps predictions back to the original space via an inverse transform [E5].

The metric is `max_error`: it computes the maximum residual error, capturing the worst-case error between predicted and true values [E1].

Note: The excerpts do not explicitly state that `max_error` is computed in the original target units after inverse transformation; that combination is inferred from the wrapper's inverse-transform behavior [E5] and the metric's definition as worst-case error [E1].

[Retrieved evidence and API receipt](test/M07.json)

## M08  I have to shortlist forest features by an importance threshold. Which selector accepts a fitted importance measure, and what bias could make an ID-like column look too valuable?

**Review:** incomplete. Mentions possibilities as missing background but does not deliver a supported thresholding recommendation.

The supplied excerpts do not identify a selector that accepts a fitted importance measure, nor do they describe a bias that would make an ID-like column appear overly valuable.

- No feature-selection selector or importance-threshold API is mentioned in [E1]–[E5].
- The only "bias" discussion is about probability calibration in random forests [E3][E4], not feature importance.
- [E1] discusses ExtraTrees split randomness and variance/bias tradeoffs, but not importance-based selection.
- [E2] covers column selection via `make_column_selector`, which selects by dtype/name, not by fitted importance.
- [E5] covers encoding/normalization, not feature importance.

Missing information: documentation on `SelectFromModel` (or similar importance-based selectors) and on importance bias (e.g., high-cardinality/ID-like features in tree-based importance). These cannot be determined from the provided excerpts.

[Retrieved evidence and API receipt](test/M08.json)

## M09  In a stratified evaluation of a calibrated model, why should I check class presence in every fold even after choosing a class-aware splitter?

**Review:** incomplete. Explains the missing-train-class effect but omits the missing-positive-test-class effect.

Checking class presence in every fold is necessary because, for `CalibratedClassifierCV` with `ensemble=True`, **all classes should be present in both the train and test subsets for every split** [E1]. If a class is absent from the train subset, its predicted probability defaults to 0 for that split’s `(classifier, calibrator)` couple, which skews `predict_proba` because it averages across all couples [E1]. The excerpt also begins to state a consequence when a class is absent from the test subset, but the supplied text is truncated at that point, so the full test-subset consequence cannot be determined from the provided documentation [E1].

A class-aware splitter such as `StratifiedKFold` preserves relative class frequencies approximately in each train and validation fold [E4], but the documentation does not state that this guarantees every class is present in every fold. Therefore, the excerpts support checking presence because absence has documented harmful effects in calibration [E1], while the exact guarantee provided by stratified splitting for rare classes is not fully specified here.

[Retrieved evidence and API receipt](test/M09.json)

## M10  I can afford exactly 14 sampled settings for a pipeline step named clf. How do I limit the randomized search and refer to that step's C parameter?

**Review:** incomplete. Gives clf__C but mentions n_iter only as missing information, without applying it.

To refer to the `C` parameter of the step named `clf`, use the `<estimator>__<parameter>` syntax, i.e. `clf__C` [E1]. For example, `pipe.set_params(clf__C=10)` sets that nested parameter [E1], and grid-search parameter dicts use the same form, e.g. `clf__C=[0.1, 10, 100]` [E1][E2].

However, the supplied excerpts do not show how to limit a **randomized** search to exactly 14 sampled settings. They only illustrate `GridSearchCV` with parameter grids [E1][E2]; no `RandomizedSearchCV` usage or `n_iter` setting is documented here. Therefore the exact way to cap the search at 14 sampled settings cannot be determined from these excerpts — the missing information is the randomized-search API/parameter (e.g., `n_iter`) and an example applying it to this pipeline.

[Retrieved evidence and API receipt](test/M10.json)

## M11  I want to compare a categorical histogram boosting model to one-hot inputs. How does the default one-hot representation expand one field, and why might the native tree use fewer levels?

**Review:** incomplete. Explains the depth difference but explicitly declines to state the default one-hot expansion.

The excerpts do not describe how the default one-hot representation expands a single field (e.g., into K binary columns), so that specific expansion cannot be determined from the supplied documentation. What is stated is that one-hot encoding "requires more tree depth to achieve equivalent splits" than native categorical support [E1][E3].

For the native tree, the documentation explains why it can use fewer levels/splits: the canonical approach considers all 2^(K−1)−1 partitions for K categories, which becomes prohibitive for large K; instead, categories are sorted by target variance and treated as ordered continuous values, so only K−1 splits need be considered [E5]. This reduces complexity from O(2^K) to O(K log(K) + K) [E5]. Additionally, native support lets the model split on non-ordered categorical data directly [E3], and categorical cardinality must be less than `max_bins` [E1][E5].

Missing information: the excerpts do not specify the exact default one-hot column expansion per field.

[Retrieved evidence and API receipt](test/M11.json)

## M12  A fitted ensemble is used to rank five candidate classes per query, and a case counts if its true class is in the top two. Which metric implements this and how does ensemble-mode CalibratedClassifierCV aggregate fold probabilities before ranking?

**Review:** incomplete. Names top-k accuracy but cannot give the probability aggregation rule.

The metric for "true class in the top two" is **top-k accuracy** (e.g., `top_k_accuracy_score`), but the supplied excerpts do not describe it. The excerpts cover NDCG/DCG ranking metrics [E1], multilabel ranking metrics such as coverage error [E3] and LRAP [E4], and successive halving [E2] — none of these implements "true class in top two."

**What cannot be determined:** The excerpts contain no documentation of `CalibratedClassifierCV` or its ensemble-mode probability aggregation, so the aggregation method before ranking cannot be determined from the supplied passages. The relevant information (CalibratedClassifierCV documentation) is missing.

[Retrieved evidence and API receipt](test/M12.json)

## M13  I want all preprocessing branches to see the same inputs and to compare several transformation choices with a grid. What merges their outputs, and where do I obtain a table of search results?

**Review:** incomplete. Explains FeatureUnion but omits cv_results_.

**Merging outputs:** `FeatureUnion` combines several transformer objects into a new transformer that combines their output; the transformers are applied in parallel and their feature matrices are concatenated side-by-side into a larger matrix [E2][E3]. (The excerpts do not explicitly state that all branches see the same inputs; they only say each transformer is fit to the data independently [E2][E3].)

**Table of search results:** The excerpts do not specify where to obtain a table of grid search results. They mention grid search/parameter search [E1][E4] and that `GridSearchCV` uses the same shuffling for each parameter set in a single `fit` call [E5], but no attribute or method for a results table is documented here. That information is missing.

[Retrieved evidence and API receipt](test/M13.json)

## M14  My dataset has very many postal codes. What does stronger smoothing do in binary target encoding, and how can I compare several smoothing values within a named preprocessing pipeline step enc?

**Review:** incomplete. Does not answer the smoothing effect or nested grid setting.

The excerpts do not contain enough information to answer this question.

- The documentation mentions `TargetEncoder` and states that it is useful for high-cardinality categorical features such as zip code or region [E2], but it does not describe what stronger smoothing does in binary target encoding.
- The excerpts do not show how to compare several smoothing values within a named preprocessing pipeline step `enc`.
- The only pipeline-related excerpt discusses `named_steps` and feature names [E4], not hyperparameter comparison or target-encoding smoothing.

Missing information: the `TargetEncoder` smoothing parameter documentation, the binary target-encoding formula details beyond the excerpted line, and any example of comparing smoothing values (e.g., via grid search) inside a named pipeline step.

[Retrieved evidence and API receipt](test/M14.json)

## M15  I want one CV call to report fit time and negative MSE as well as another score. Which function returns those results and why does it negate MSE?

**Review:** covered. Names cross_validate, timings and the loss sign convention.

`cross_validate` is the function: it allows specifying multiple metrics and returns a dict containing fit-times, score-times, and test scores [E5]. For multiple metric evaluation, the returned dict has keys like `['test_<scorer1_name>', 'test_<scorer2_name>', 'test_<scorer...>', 'fit_time', 'score_time']` [E5].

MSE is negated because scorers follow the convention that higher numbers are better; if a scorer returns a loss, that value should be negated [E2].

[Retrieved evidence and API receipt](test/M15.json)

## M16  For an imbalanced multilabel tagger, can I replace exact-set accuracy with top-k accuracy to give partial credit? What alternative counts individual label mistakes?

**Review:** covered. Mentions exact-set accuracy, top-k scope, and per-label Hamming errors. The answer itself notes limited evidence for the Hamming definition.

**No — top-k accuracy cannot be used for a multilabel tagger.** The documentation states that `top_k_accuracy_score` "covers the binary and multiclass classification cases but not the multilabel case" [E1][E2]. So it is not an available replacement for exact-set (subset) accuracy in the multilabel setting.

**Alternative that counts individual label mistakes:** `hamming_loss` is listed among the metrics that "work in the multilabel case" [E5]. It counts per-label errors rather than requiring the entire predicted label set to match. (The excerpt only lists it; it does not give its formula.)

**Related context:**
- Exact-set accuracy in multilabel is subset accuracy: "If the entire set of predicted labels for a sample strictly match with the true..." [E4].
- For imbalanced data, `balanced_accuracy_score` "avoids inflated performance estimates on imbalanced datasets" [E3], but it is listed only under multiclass-capable metrics, not the multilabel list [E5].
- Micro-averaging "may be preferred in multilabel settings" [E4], and `f1_score`/`precision_recall_fscore_support` support multilabel [E5].

**Not determinable from the excerpts:** the exact definition/formula of `hamming_loss`, and whether any top-k-style partial-credit metric exists for multilabel. That information is missing from the supplied passages.

[Retrieved evidence and API receipt](test/M16.json)

## M17  For a polynomial regression with two numeric inputs, what six columns do default degree-two features generate, and how can I name the transformed features going into the pipeline's regressor?

**Review:** incomplete. Does not give the six polynomial terms or the required pipeline slice.

The supplied excerpts do not contain enough information to answer this question.

- The excerpts mention `PolynomialFeatures` and show an example with `degree=3, interaction_only=True` on three features, producing terms `(1, X_1, X_2, X_3, X_1X_2, X_1X_3, X_2X_3, X_1X_2X_3)` [E4], but they do not show the default degree-two output for two numeric inputs, so the six specific columns cannot be determined from the excerpts.
- The excerpts describe `Pipeline.get_feature_names_out()` and pipeline slicing for tracking feature names [E3], but they do not show how to name transformed features specifically for a polynomial-feature step feeding a regressor. Thus the exact naming method for the transformed features going into the pipeline's regressor cannot be determined from the supplied documentation.

Missing information: the `PolynomialFeatures` default degree-two behavior for two inputs, and any example of naming `PolynomialFeatures` output within a pipeline.

[Retrieved evidence and API receipt](test/M17.json)

## M18  For a multiclass experiment I want a baseline that always predicts the majority class but reports class priors as probabilities. How can I also retain each fitted baseline and its test indices for later inspection during CV?

**Review:** covered. Correct prior strategy and both requested CV return switches.

Use `DummyClassifier(strategy='prior')`: it predicts the class maximizing the class prior (like `most_frequent`) and `predict_proba` returns the class prior [E1][E3].

To retain each fitted baseline and the CV test indices, use `cross_validate` with `return_estimator=True` and `return_indices=True` [E2]. The fitted estimator per split is retained via `return_estimator=True`, and the train/test indices per split via `return_indices=True` [E2].

Note: the excerpts do not specify the exact key names under which estimators and indices are stored in the returned dict, so that detail cannot be determined from the provided documentation.

[Retrieved evidence and API receipt](test/M18.json)

## M19  After halving tunes a gradient booster, I want to extend its fitted sequence of trees. How does halving allocate resources across candidates and which setting permits additional weak learners later?

**Review:** incomplete. Explains halving but omits warm_start and suggests n_estimators.

Halving runs a tournament: all candidates are evaluated with a small amount of resources at the first iteration, and only some are selected for the next iteration, which is allocated more resources [E3]. In each iteration, the resources per candidate are multiplied by `factor` and the number of candidates is divided by the same `factor` [E1]. The resource can be an arbitrary numeric parameter such as `n_estimators` [E1][E3].

For extending a fitted gradient booster's sequence of trees later, the relevant setting is `n_estimators` as the resource parameter, since the documentation states the resource "can also be an arbitrary numeric parameter such as `n_estimators` in a random forest" [E1][E3]. However, the excerpts do not describe any mechanism for extending an already-fitted booster's tree sequence after halving; that cannot be determined from the supplied documentation.

[Retrieved evidence and API receipt](test/M19.json)

## M20  A sensor pipeline uses distance-based imputation. Can neighbors differ for two missing measurements in one row, and how do I evaluate the imputed-data classifier repeatedly on the exact same randomized folds across calls?

**Review:** incomplete. Explains feature-specific neighbors but presents the seeded splitter as unverified background.

**Neighbors for two missing measurements in one row:** Yes, they can differ. For KNNImputer, "If a sample has more than one feature missing, then the neighbors for that sample can be different depending on the particular feature being imputed" [E2]. Each missing feature is imputed using the `n_neighbors` nearest neighbors that have a value for that feature [E2].

**Repeated evaluation on the exact same randomized folds across calls:** The supplied excerpts do not address cross-validation or fold randomization. The only related guidance is that IterativeImputer can produce multiple imputations by applying it repeatedly with different random seeds when `sample_posterior=True` [E3], but that concerns imputation variability, not reproducible CV folds. Therefore, how to evaluate the imputed-data classifier repeatedly on identical randomized folds cannot be determined from these excerpts; the missing information is documentation on cross-validation splitters/seeding (e.g., `cross_val_score` or `KFold` with a fixed `random_state`).

[Retrieved evidence and API receipt](test/M20.json)

## M21  A regression pipeline is judged by squared loss but my report needs a number in the same units as y. What metric should I report and which samples should be used after selecting hyperparameters?

**Review:** covered. Names RMSE and the independent test split.

**Metric:** Report **root mean squared error (RMSE)**, since taking the square root of MSE gives a measure in the same units as the target variable, and it is available via `root_mean_squared_error` [E1].

**Samples after selecting hyperparameters:** Use the **test set** for the final evaluation. Hyperparameters should be tuned using a validation set (or cross-validation) to avoid overfitting/leakage on the test set; once the experiment seems successful, final evaluation is done on the test set [E4].

Note: The excerpts do not explicitly state "use the test set for RMSE after hyperparameter selection" as a single combined rule; that conclusion combines the RMSE definition [E1] with the validation/test-set guidance [E4].

[Retrieved evidence and API receipt](test/M21.json)

## M22  A classifier supplies no feature coefficients. How could I still greedily select a subset, and how can a splitter produce separately shuffled train/test draws with repeatable randomness?

**Review:** incomplete. No affirmative recommendation of sequential feature selection.

**Greedy subset selection without feature coefficients:** The supplied excerpts do not describe any greedy feature-selection method, nor how to perform it when a classifier exposes no feature coefficients. This cannot be determined from the documentation provided; the relevant information (e.g., a sequential feature selection API) is missing.

**Separately shuffled train/test draws with repeatable randomness:** The excerpts describe randomized splitters and randomness control, but not a splitter that produces *separately* shuffled train/test draws in the specific sense asked. What is supported:

- Some cross-validation iterators such as `KFold` have an inbuilt option to shuffle data indices before splitting [E1].
- By default no shuffling occurs, but `train_test_split` still returns a random split [E1].
- `random_state` defaults to `None`, so shuffling differs each iteration of `KFold(..., shuffle=True)`; setting `random_state` to an integer gives identical results for each split [E1].
- `RepeatedKFold` repeats K-Fold n times, producing different splits in each repetition, and accepts a `random_state` (example uses `random_state=12883823`) [E4].
- `GroupShuffleSplit` generates randomized partitions where each train/test split is performed independently, with no guaranteed relationship between successive test sets [E5].

Whether any of these constitutes "separately shuffled train/test draws" with repeatable randomness cannot be fully confirmed from the excerpts; the specific splitter behavior requested is not explicitly documented here.

[Retrieved evidence and API receipt](test/M22.json)

## M23  A sample can lack an integer-coded reading. I want to inspect missingness for every column before checking whether features with few observed values look spuriously important in a forest. How do I encode -1 and keep every indicator? What independent importance check does the guide suggest?

**Review:** incomplete. Mentions permutation importance but omits the requested MissingIndicator settings.

The supplied excerpts do not contain enough information to answer the encoding part of your question.

- **Encoding -1 and keeping every indicator:** The excerpts do not describe any encoder option for representing missing values as -1 or for retaining all indicator columns. [E1] only describes `FeatureUnion` concatenating transformer outputs; [E2] and [E4] describe `FunctionTransformer` and inverse checking; neither addresses missing-value encoding. This cannot be determined from the provided documentation.
- **Independent importance check:** The guide points to permutation importance, referenced in the example `plot_permutation_importance.py` [E3]. It also notes that forest `feature_importances_` values are positive and sum to 1.0 [E3], but the excerpts do not give further procedural details for the permutation check.

[Retrieved evidence and API receipt](test/M23.json)

## M24  For a class-probability service with limited memory, how can I keep a single calibrated model and use CV predictions to fit its calibrator? What makes shuffled validation risky for timestamped articles?

**Review:** covered. Explains the single calibration pair and temporal leakage from shuffled data.

To keep a single calibrated model and use CV predictions to fit its calibrator, use `ensemble=False`: cross-validation obtains "unbiased" predictions for all the data via `cross_val_predict`, and those predictions train the calibrator; `calibrated_classifiers_` then contains only one `(classifier, calibrator)` couple, with the classifier trained on all the data [E2]. This is also the memory/compute-friendly option: it reduces fit time by training only a single base classifier and calibrator pair, decreases final model size, and increases prediction speed [E2]. The rationale for using out-of-fold predictions is that the calibrator should ideally be fit on data independent of the classifier's training data, since fitting on training-data outputs yields a biased calibrator mapping too close to 0 and 1 [E5].

Shuffled validation is risky for timestamped articles because samples may not be i.i.d.; if articles are ordered by publication time, shuffling likely produces an overfit model and inflated validation score, since it tests on samples artificially similar (close in time) to training samples [E1].

[Retrieved evidence and API receipt](test/M24.json)

## U01  A GridSearchCV object was saved after trying 30 SVM configurations. Which exact parameter dictionary won my run?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The exact winning parameter dictionary cannot be determined from the supplied documentation.

The excerpts describe what GridSearchCV does (it exhaustively generates candidates from a `param_grid` [E2]) and mention related features like caching [E1], scoring [E3], and refit options [E4], but none of them describe how to retrieve the best parameters from a saved GridSearchCV object, nor do they contain any information about your specific run's 30 SVM configurations or its results.

Missing information: the contents of your saved GridSearchCV object (e.g., its `best_params_` attribute) or the original `param_grid` and search results. The documentation excerpts provide no way to infer which configuration won.

[Retrieved evidence and API receipt](test/U01.json)

## U02  My deployed text model encodes the merchant field with OneHotEncoder. Give the exact output column index for merchant QX-917.

**Review:** covered. Declines the requested specific result and identifies the missing information.

The exact output column index for merchant QX-917 cannot be determined from the supplied documentation.

What is missing:
- The fitted `categories_` (or equivalent learned category list) for the merchant field is not provided, so the position of "QX-917" among the categories is unknown.
- The encoder configuration is not specified (e.g., whether `drop` is used, which would shift indices) [E4].
- The position of the merchant field within the overall transformed output (e.g., its order in a `ColumnTransformer`) is not given [E1][E5].

The documentation only establishes general behavior: OneHotEncoder produces one column per category (or `n_categories - 1` with `drop`) [E4], and in a `ColumnTransformer` the output columns are concatenated in transformer order [E1][E5]. Without the learned category ordering and encoder settings, no specific index can be computed.

[Retrieved evidence and API receipt](test/U02.json)

## U03  A KNN imputer is filling the first glucose reading in my CSV. What exact floating-point value will it write?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The exact floating-point value cannot be determined from the supplied documentation.

What the documentation does establish:
- KNNImputer fills missing values using the k-Nearest Neighbors approach, with a Euclidean distance metric that supports missing values by default [E1].
- Each missing feature is imputed using values from `n_neighbors` nearest neighbors that have a value for the feature, averaged uniformly or weighted by distance [E1].
- If the number of available neighbors is less than `n_neighbors` and there are no defined distances to the training set, the training set average for that feature is used; if at least one neighbor has a defined distance, the weighted or unweighted average of the remaining neighbors is used [E1].

What is missing: the actual CSV data (the glucose column values, other features, and which rows are neighbors), the `n_neighbors` setting, the `weights` setting, and the distance computations. Without those, the specific numeric output cannot be computed or cited. The example in [E1] shows the method produces values like `4.` and `5.5`, but that is for a different dataset and does not determine your value.

[Retrieved evidence and API receipt](test/U03.json)

## U04  Will switching this deployed classifier to isotonic calibration raise its AUROC by at least 0.02 on next month's traffic?

**Review:** covered. Declines the requested specific result and identifies the missing information.

**Cannot be determined from the supplied documentation.**

The documentation does not provide any quantitative guarantee that isotonic calibration will raise AUROC by a specific amount (e.g., ≥ 0.02) on future traffic. In fact, it suggests the opposite expectation:

- Calibration is generally not expected to affect ranking metrics such as ROC-AUC [E2].
- With isotonic specifically, AUC scores *might differ* after calibration because isotonic regression introduces ties in predicted probabilities; this is described as within model-prediction uncertainty [E2].
- If one strictly wants to preserve ranking/AUC, the docs recommend `method="sigmoid"`, which is a strictly monotonic transformation and thus keeps the ranking [E2].

What the documentation does say about isotonic performance is qualitative: it is "more general" and can correct any monotonic distortion, but is more prone to overfitting on small datasets, and will perform "as well as or better than 'sigmoid'" when there is enough data (>~1000 samples) [E1][E2]. None of this establishes a +0.02 AUROC improvement on next month's traffic.

**Missing information needed to answer:** the deployed classifier's current calibration/ranking behavior, the size and distribution of next month's traffic, and empirical validation results on representative held-out data. The documentation contains no such data or performance guarantees.

[Retrieved evidence and API receipt](test/U04.json)

## U05  A production report shows balanced accuracy of 0.82. How many false positives were there in its positive-versus-negative confusion matrix?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The number of false positives cannot be determined from the given information.

Balanced accuracy of 0.82 alone does not fix the confusion-matrix counts. The documentation only shows how to extract counts from a binary confusion matrix, e.g. `tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()` [E3], and how false positives correspond to `C_{i,0,1}` in a class-wise multilabel confusion matrix [E1][E2]. It does not provide a formula or example relating balanced accuracy to a specific false-positive count, nor does it give the class counts or true/predicted labels needed to compute one. Missing: the confusion-matrix entries (or the underlying y_true/y_pred), and the definition/derivation linking balanced accuracy to those entries.

[Retrieved evidence and API receipt](test/U05.json)

## U06  A 200-tree model has held-out R-squared of 0.70. What was its mean squared error in dollars squared?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The mean squared error cannot be determined from the given information.

R-squared and MSE are related, but converting between them requires the variance of the target variable (or equivalently the total sum of squares), which is not provided. The documentation only lists `r2` and `neg_mean_squared_error` as available regression metrics [E5] and shows example MSE values for specific datasets [E1][E3], but gives no formula or data linking an R² of 0.70 to a dollar-squared MSE. The number of trees (200) is also irrelevant to this conversion.

Missing information: the variance (or total sum of squares) of the held-out target values in dollars.

[Retrieved evidence and API receipt](test/U06.json)

## U07  For HistGradientBoostingClassifier, which child receives a missing measurement at node 17 of my fitted tree?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The documentation does not specify which child receives a missing value at a particular node (such as node 17) of a fitted tree.

What the excerpts do establish:

- During training, the tree grower learns at each split point whether samples with missing values should go to the left or right child, based on the potential gain; at prediction time, missing values are assigned to the left or right child consequently [E1].
- If no missing values were encountered for a given feature during training, samples with missing values are mapped to whichever child has the most samples [E2].
- For categorical features, missing values during training are treated as a proper category; if none were seen during training, missing values at prediction time are mapped to the child node with the most samples [E3].

What cannot be determined: the specific direction (left or right) for node 17 of your fitted tree. That depends on what the tree grower learned from your training data, which is not contained in these excerpts. To find it, you would need to inspect the fitted model's internal tree structure (e.g., the learned missing-value routing per node), which the documentation excerpts do not describe.

[Retrieved evidence and API receipt](test/U07.json)

## U08  My search used n_jobs=-1 on four hosts. How many seconds will the next 12-configuration run take?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The documentation does not provide enough information to determine how many seconds the next 12-configuration run will take.

What the excerpts do establish:
- `n_jobs=-1` means all available cores on the machine are used [E3], and computations can be run in parallel [E1].
- Speedup may not be linear due to inter-process communication overhead [E3].

What is missing:
- No timing data, per-configuration runtime, dataset size, or hardware details are given.
- The excerpts do not state how "four hosts" affects execution or how `n_jobs=-1` maps across hosts.
- No formula or benchmark relates 12 configurations to elapsed seconds.

Therefore, the number of seconds cannot be determined from the supplied documentation.

[Retrieved evidence and API receipt](test/U08.json)

## U09  Which scikit-learn release after 1.6.1 first changed the default for the account-tier encoder in our internal fork?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The supplied documentation does not contain any information about an "account-tier encoder," an internal fork, or scikit-learn release histories after 1.6.1. Therefore, the release that first changed that default cannot be determined from these excerpts.

What is missing: any documentation of the account-tier encoder, its default settings, or a changelog/release-notes entry for versions after 1.6.1. The excerpts only cover imputation (e.g., `KNNImputer`, `SimpleImputer`, `IterativeImputer`) [E1][E4][E5], `TargetEncoder` cross-fitting behavior [E2], and gradient boosting categorical support [E3] — none of which address the question.

[Retrieved evidence and API receipt](test/U09.json)

## U10  My stored calibration diagram has one point per bin. How many positive cases were in bin three if all I know is that the fraction of positives there was 0.6?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The number of positive cases in bin three **cannot be determined** from the given information.

The documentation states that the y-axis is the *fraction of positives* in each bin, i.e., "the proportion of samples whose class is the positive class (in each bin)" [E1][E2]. A fraction of 0.6 means 60% of the samples in that bin were positive, but the total number of samples in the bin is not provided. Without the bin's sample count, the positive count cannot be computed.

What is missing: the number of samples (or total cases) in bin three. The documentation notes that a histogram can show "the number of samples in each predicted probability bin" [E2], but no such count is given here.

[Retrieved evidence and API receipt](test/U10.json)

## U11  The deployed selector kept four input columns. What were their original names in yesterday's lab result?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The supplied documentation does not identify the deployed selector, yesterday's lab result, or which four input columns were kept, so their original names cannot be determined. The excerpts only describe general column-selection behavior (e.g., strings can reference DataFrame columns and integers are positional [E3]) and examples using columns such as `'city'` and `'title'` [E2][E3]; none of these are stated to be the deployed selector's retained columns. Missing information: the selector configuration, the lab-result dataset schema, and the list of retained columns.

[Retrieved evidence and API receipt](test/U11.json)

## U12  Our team says missing entries were encoded by a negative integer before imputation. Which sentinel did our ingestion job actually use?

**Review:** covered. Declines the requested specific result and identifies the missing information.

The documentation does not identify which sentinel your ingestion job actually used. It only shows that `-1` is a possible encoding: `OrdinalEncoder(encoded_missing_value=-1)` produces `-1` for missing values [E5], and an equivalent pipeline uses `SimpleImputer(strategy="constant", fill_value=-1)` [E5]. It also notes that `SimpleImputer` "allows for different missing values encodings" [E3], so a negative integer sentinel is not uniquely determined. What is missing: any record of your ingestion job's configuration or the specific sentinel it applied.

[Retrieved evidence and API receipt](test/U12.json)

