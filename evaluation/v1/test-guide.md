# D10 test suite v1

60 held-out cases on the pinned scikit-learn 1.6.1 corpus. This is a reading copy of the hashed JSON. Each source link opens the cited lines at the pinned commit. For abstention cases, the related passage establishes context only.

## S01  On a binary reliability diagram, what do the two coordinates of a point represent?

Within a probability bin, x is mean predicted probability and y is the observed fraction of positives.

- Within a probability bin, x is mean predicted probability and y is the observed fraction of positives.  [calibration.rst L53–56](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L53-L56)

## S02  A calibrated binary classifier must keep its original score ordering. Which calibration method should I use and why might the alternative change ROC AUC?

Sigmoid preserves ranking via a strictly monotonic map. Isotonic regression can create ties and change AUC.

- Sigmoid preserves ranking via a strictly monotonic map. Isotonic regression can create ties and change AUC.  [calibration.rst L258–264](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L258-L264)

## S03  How does multiclass probability calibration turn separate binary calibrations into a valid probability vector?

Calibrate each class one versus the rest and then normalize the separate probabilities to sum to one.

- Calibrate each class one versus the rest and then normalize the separate probabilities to sum to one.  [calibration.rst L269–278](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L269-L278)

## S04  My schema contains constant sensor channels. What will an unconfigured VarianceThreshold remove?

With its default threshold it removes zero-variance features, which have the same value for every sample.

- With its default threshold it removes zero-variance features, which have the same value for every sample.  [feature_selection.rst L21–24](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/feature_selection.rst#L21-L24)

## S05  If I specify seven input features out of ten, how many greedy selection rounds do forward and backward SFS take, and must they agree?

Forward takes seven rounds and backward takes three. The resulting selections need not agree.

- Forward takes seven rounds and backward takes three. The resulting selections need not agree.  [feature_selection.rst L302–308](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/feature_selection.rst#L302-L308)

## S06  How does RFECV decide the number of features to retain?

It evaluates feature counts on CV splits and selects the count maximizing the score averaged across folds.

- It evaluates feature counts on CV splits and selects the count maximizing the score averaged across folds.  [feature_selection.rst L138–145](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/feature_selection.rst#L138-L145)

## S07  I want variation across columns to inform an imputation. How is IterativeImputer different from a univariate imputer in what information it can use?

A univariate imputer uses observed values of the same feature. A multivariate imputer such as IterativeImputer uses other available features as well.

- A univariate imputer uses observed values of the same feature. A multivariate imputer such as IterativeImputer uses other available features as well.  [impute.rst L23–27](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L23-L27)

## S08  For a partly observed KNNImputer training column, what happens if a row has no defined distance to any training neighbor for that column?

Use the training-set average for the feature when no neighbor has a defined distance.

- Use the training-set average for the feature when no neighbor has a defined distance.  [impute.rst L202–206](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L202-L206)

## S09  Which flag keeps an entirely empty training column in the output of the default SimpleImputer, and what value does the documented example use?

Set keep_empty_features=True. The retained column in the example is filled with zero.

- Set keep_empty_features=True. The retained column in the example is filled with zero.  [impute.rst L248–258](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L248-L258)

## S10  Our evaluation protocol supplies one validation subset in advance. How do I encode its rows and the training-only rows in PredefinedSplit?

Use test_fold=0 for validation rows and -1 for training-only rows.

- Use test_fold=0 for validation rows and -1 for training-only rows.  [cross_validation.rst L598–604](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L598-L604)

## S11  If I run LeaveOneOut on 19 examples, how many fits do I need and how many examples are in each training set?

There are 19 fits. Each training set contains 18 examples and the one remaining example is tested.

- There are 19 fits. Each training set contains 18 examples and the one remaining example is tested.  [cross_validation.rst L403–407](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L403-L407)

## S12  Which variable does the classifier permutation test shuffle, and what does a low p-value suggest?

Shuffle the labels to break feature-label dependency. A low p-value is evidence that the classifier exploited a real feature-label dependency.

- Shuffle the labels to break feature-label dependency.  [cross_validation.rst L955–958](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L955-L958)
- A low p-value is evidence that the classifier exploited a real feature-label dependency.  [cross_validation.rst L964–966](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L964-L966)

## S13  What setting makes a parameter search stop with an exception as soon as fitting fails, and what score does a failed fit normally get?

Set error_score='raise'. The default failed-fit score is NaN.

- Set error_score='raise'. The default failed-fit score is NaN.  [grid_search.rst L664–668](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L664-L668)

## S14  In successive halving, how does factor=3 affect the nominal resource and candidate counts from one round to the next?

Multiply resources per candidate by three and divide the candidate count by three, up to integer rounding.

- Multiply resources per candidate by three and divide the candidate count by three, up to integer rounding.  [grid_search.rst L214–217](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L214-L217)

## S15  How do I express a grid where gamma varies for an RBF SVM but is never searched for the linear kernel?

Pass a list of two dictionaries as param_grid. Include gamma only in the dictionary for the RBF kernel.

- Pass a list of two dictionaries as param_grid. Include gamma only in the dictionary for the RBF kernel.  [grid_search.rst L55–67](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L55-L67)

## S16  How do ExtraTrees choose a numeric split threshold when growing a node?

Draw thresholds at random for the candidate features, then choose the best of these randomly generated splits.

- Draw thresholds at random for the candidate features, then choose the best of these randomly generated splits.  [ensemble.rst L1015–1021](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L1015-L1021)

## S17  For a BaggingClassifier, which two switches control sampling with replacement on the row axis and on the feature axis?

bootstrap controls replacement for rows and bootstrap_features controls it for columns.

- bootstrap controls replacement for rows and bootstrap_features controls it for columns.  [ensemble.rst L1281–1285](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L1281-L1285)

## S18  Two voters choose different labels in a tied, equally weighted hard vote. How is the winning class selected?

Break the tie by ascending class sort order, choosing the first tied class.

- Break the tie by ascending class sort order, choosing the first tied class.  [ensemble.rst L1342–1346](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L1342-L1346)

## S19  How do I encode increasing, decreasing and unconstrained input effects in histogram gradient boosting?

In monotonic_cst use 1 for increasing, -1 for decreasing and 0 for unconstrained features.

- In monotonic_cst use 1 for increasing, -1 for decreasing and 0 for unconstrained features.  [ensemble.rst L349–352](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L349-L352)

## S20  I need to compare document vectors by dot product after scaling each document individually. What does L2 normalization do to the rows?

Scale each nonzero sample vector to unit L2 norm. Normalization operates on individual samples.

- Scale each nonzero sample vector to unit L2 norm. Normalization operates on individual samples.  [preprocessing.rst L454–465](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L454-L465)

## S21  What happens to an unseen category with OneHotEncoder(handle_unknown='infrequent_if_exist') when an infrequent bucket exists, and when it does not?

Map it to the infrequent category if available. Otherwise output all zeros for that feature without raising an error.

- Map it to the infrequent category if available. Otherwise output all zeros for that feature without raising an error.  [preprocessing.rst L625–633](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L625-L633)

## S22  Can a feature transformer without a transform method sit between two steps in a Pipeline? What rule applies to the last step?

Every nonfinal step must implement transform. The last estimator may be a transformer, classifier or other estimator type.

- Every nonfinal step must implement transform. The last estimator may be a transformer, classifier or other estimator type.  [compose.rst L50–52](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/compose.rst#L50-L52)

## S23  In a multiclass confusion matrix, does entry [2, 0] count items actually in class 0 or actually in class 2, assuming labels ordered 0,1,2?

Rows are true classes and columns predicted classes. It counts true class 2 observations predicted as class 0.

- Rows are true classes and columns predicted classes. It counts true class 2 observations predicted as class 0.  [model_evaluation.rst L796–804](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L796-L804)

## S24  Why can an ordinary R-squared score on a nonconstant target be negative, and what score does predicting the evaluation target mean give?

It can be worse than the mean-prediction baseline. The constant evaluation-mean prediction scores zero.

- It can be worse than the mean-prediction baseline. The constant evaluation-mean prediction scores zero.  [model_evaluation.rst L2439–2443](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L2439-L2443)

## M01  In a multi-metric search for an imbalanced classifier, I want the winning model selected by equal weight per class. Which metric and refit setting accomplish that?

Balanced accuracy averages recall across classes. Include balanced accuracy among the scorers and set refit to its scoring key.

- Balanced accuracy averages recall across classes.  [model_evaluation.rst L686–690](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L686-L690)
- Include balanced accuracy among the scorers and set refit to its scoring key.  [grid_search.rst L572–581](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L572-L581)

## M02  I want calibrated probabilities for a soft voting classifier. How should I choose calibration data for each already trained voter, and how does weighted voting combine their probabilities?

Fit each calibrator using data independent of the base classifier's training examples. Weight each voter's class probabilities and predict the class with the highest weighted average.

- Fit each calibrator using data independent of the base classifier's training examples.  [calibration.rst L129–139](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L129-L139)
- Weight each voter's class probabilities and predict the class with the highest weighted average.  [ensemble.rst L1388–1395](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L1388-L1395)

## M03  I need an unbiased per-row prediction feature for stacking. What restriction must my splitter satisfy, and what input does the stack's final estimator consume?

Each example must appear in a test fold exactly once for cross_val_predict. The final estimator uses the base estimators' predictions as its input features.

- Each example must appear in a test fold exactly once for cross_val_predict.  [cross_validation.rst L267–271](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L267-L271)
- The final estimator uses the base estimators' predictions as its input features.  [ensemble.rst L1553–1555](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L1553-L1555)

## M04  My median-imputed dataset hides which measurements were absent. How can I expose this to a linear model, and how could histogram boosting instead learn from NaNs directly?

Enable add_indicator to append binary missing-value indicators to the imputed features. Histogram gradient boosting natively supports NaNs and learns the routing direction at each split from the potential gain.

- Enable add_indicator to append binary missing-value indicators to the imputed features.  [impute.rst L267–275](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L267-L275)
- Histogram gradient boosting natively supports NaNs and learns the routing direction at each split from the potential gain.  [ensemble.rst L181–188](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L181-L188)

## M05  Outliers affect both sensor readings and prediction errors. Which scaler and which regression loss give me an outlier-resistant preprocessing and evaluation pair?

Use RobustScaler for more robust center and range estimates. Use median absolute error, the median of the absolute residuals.

- Use RobustScaler for more robust center and range estimates.  [preprocessing.rst L217–220](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L217-L220)
- Use median absolute error, the median of the absolute residuals.  [model_evaluation.rst L2678–2680](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L2678-L2680)

## M06  I want to scale sparse counts and eliminate features with a fixed number of survivors chosen by univariate scores. How can I do both without centering the input?

Use MaxAbsScaler or StandardScaler(with_mean=False) to preserve sparsity. Use SelectKBest with k set to the desired number of retained features.

- Use MaxAbsScaler or StandardScaler(with_mean=False) to preserve sparsity.  [preprocessing.rst L189–199](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L189-L199)
- Use SelectKBest with k set to the desired number of retained features.  [feature_selection.rst L55–63](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/feature_selection.rst#L55-L63)

## M07  We regress on a transformed target but report worst-case error in the target's original units. Which wrapper and metric fit those requirements?

TransformedTargetRegressor transforms y for training and inverse-transforms predictions. Use max_error to report the largest absolute residual in the original target space.

- TransformedTargetRegressor transforms y for training and inverse-transforms predictions.  [compose.rst L282–286](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/compose.rst#L282-L286)
- Use max_error to report the largest absolute residual in the original target space.  [model_evaluation.rst L2708–2712](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L2708-L2712)

## M08  I have to shortlist forest features by an importance threshold. Which selector accepts a fitted importance measure, and what bias could make an ID-like column look too valuable?

Use SelectFromModel with estimator importances and a threshold. Impurity-based forest importances favor high-cardinality features and can overstate the value of an ID-like column.

- Use SelectFromModel with estimator importances and a threshold.  [feature_selection.rst L161–169](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/feature_selection.rst#L161-L169)
- Impurity-based forest importances favor high-cardinality features and can overstate the value of an ID-like column.  [ensemble.rst L1145–1152](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L1145-L1152)

## M09  In a stratified evaluation of a calibrated model, why should I check class presence in every fold even after choosing a class-aware splitter?

StratifiedKFold approximately preserves each class proportion. With ensemble calibration a class missing from training gets zero probability for that pair; missing from test leaves no positive examples for its calibrator.

- StratifiedKFold approximately preserves each class proportion.  [cross_validation.rst L538–540](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L538-L540)
- With ensemble calibration a class missing from training gets zero probability for that pair; missing from test leaves no positive examples for its calibrator.  [calibration.rst L170–177](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L170-L177)

## M10  I can afford exactly 14 sampled settings for a pipeline step named clf. How do I limit the randomized search and refer to that step's C parameter?

Set RandomizedSearchCV n_iter=14 to sample 14 candidates, assuming enough possible settings. Use clf__C to address the nested parameter.

- Set RandomizedSearchCV n_iter=14 to sample 14 candidates, assuming enough possible settings.  [grid_search.rst L118–128](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L118-L128)
- Use clf__C to address the nested parameter.  [compose.rst L157–161](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/compose.rst#L157-L161)

## M11  I want to compare a categorical histogram boosting model to one-hot inputs. How does the default one-hot representation expand one field, and why might the native tree use fewer levels?

One field with k known categories becomes k binary columns under the default encoding. Native categorical handling can split on nonordered categories; one-hot encoding can require greater tree depth for an equivalent split.

- One field with k known categories becomes k binary columns under the default encoding.  [preprocessing.rst L580–586](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L580-L586)
- Native categorical handling can split on nonordered categories; one-hot encoding can require greater tree depth for an equivalent split.  [ensemble.rst L259–269](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L259-L269)

## M12  A fitted ensemble is used to rank five candidate classes per query, and a case counts if its true class is in the top two. Which metric implements this and how does ensemble-mode CalibratedClassifierCV aggregate fold probabilities before ranking?

Use top_k_accuracy_score with k=2 for multiclass predictions. CalibratedClassifierCV with ensemble=True averages the probabilities of its fitted classifier-calibrator pairs.

- Use top_k_accuracy_score with k=2 for multiclass predictions.  [model_evaluation.rst L648–654](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L648-L654)
- CalibratedClassifierCV with ensemble=True averages the probabilities of its fitted classifier-calibrator pairs.  [calibration.rst L159–167](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L159-L167)

## M13  I want all preprocessing branches to see the same inputs and to compare several transformation choices with a grid. What merges their outputs, and where do I obtain a table of search results?

FeatureUnion fits branches independently and concatenates their output columns. Read cv_results_ from the fitted search and convert it to a pandas DataFrame.

- FeatureUnion fits branches independently and concatenates their output columns.  [compose.rst L360–365](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/compose.rst#L360-L365)
- Read cv_results_ from the fitted search and convert it to a pandas DataFrame.  [grid_search.rst L502–506](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L502-L506)

## M14  My dataset has very many postal codes. What does stronger smoothing do in binary target encoding, and how can I compare several smoothing values within a named preprocessing pipeline step enc?

A larger smoothing factor puts more weight on the global target mean. Use the nested parameter name enc__smooth for the step. Supply the candidate values in GridSearchCV's param_grid.

- A larger smoothing factor puts more weight on the global target mean.  [preprocessing.rst L905–910](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L905-L910)
- Use the nested parameter name enc__smooth for the step.  [compose.rst L157–161](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/compose.rst#L157-L161)
- Supply the candidate values in GridSearchCV's param_grid.  [grid_search.rst L55–57](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L55-L57)

## M15  I want one CV call to report fit time and negative MSE as well as another score. Which function returns those results and why does it negate MSE?

Use cross_validate with multiple scorers; its result contains per-scorer test values and fit_time. Scorers follow a higher-is-better convention so neg_mean_squared_error negates the loss.

- Use cross_validate with multiple scorers; its result contains per-scorer test values and fit_time.  [cross_validation.rst L206–220](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L206-L220)
- Scorers follow a higher-is-better convention so neg_mean_squared_error negates the loss.  [model_evaluation.rst L204–209](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L204-L209)

## M16  For an imbalanced multilabel tagger, can I replace exact-set accuracy with top-k accuracy to give partial credit? What alternative counts individual label mistakes?

Subset accuracy requires an exact label-set match. Top-k accuracy is for binary or multiclass, not multilabel targets. Hamming loss counts individual incorrect labels averaged over examples and labels.

- Subset accuracy requires an exact label-set match.  [model_evaluation.rst L607–609](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L607-L609)
- Top-k accuracy is for binary or multiclass, not multilabel targets.  [model_evaluation.rst L648–654](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L648-L654)
- Hamming loss counts individual incorrect labels averaged over examples and labels.  [model_evaluation.rst L902–912](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L902-L912)

## M17  For a polynomial regression with two numeric inputs, what six columns do default degree-two features generate, and how can I name the transformed features going into the pipeline's regressor?

The columns are 1, x1, x2, x1 squared, x1*x2 and x2 squared. Slice off the final estimator and call pipe[:-1].get_feature_names_out().

- The columns are 1, x1, x2, x1 squared, x1*x2 and x2 squared.  [preprocessing.rst L1165–1172](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L1165-L1172)
- Slice off the final estimator and call pipe[:-1].get_feature_names_out().  [compose.rst L129–142](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/compose.rst#L129-L142)

## M18  For a multiclass experiment I want a baseline that always predicts the majority class but reports class priors as probabilities. How can I also retain each fitted baseline and its test indices for later inspection during CV?

Use DummyClassifier(strategy='prior'), which selects the most frequent class and returns class priors as probabilities. Request return_estimator=True and return_indices=True with cross_validate.

- Use DummyClassifier(strategy='prior'), which selects the most frequent class and returns class priors as probabilities.  [model_evaluation.rst L3120–3125](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L3120-L3125)
- Request return_estimator=True and return_indices=True with cross_validate.  [cross_validation.rst L222–227](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L222-L227)

## M19  After halving tunes a gradient booster, I want to extend its fitted sequence of trees. How does halving allocate resources across candidates and which setting permits additional weak learners later?

Start many candidates at low resources; promote selected candidates and give the survivors more resources. Use warm_start=True with the fitted GradientBoosting estimator to add estimators.

- Start many candidates at low resources; promote selected candidates and give the survivors more resources.  [grid_search.rst L186–195](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L186-L195)
- Use warm_start=True with the fitted GradientBoosting estimator to add estimators.  [ensemble.rst L587–589](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L587-L589)

## M20  A sensor pipeline uses distance-based imputation. Can neighbors differ for two missing measurements in one row, and how do I evaluate the imputed-data classifier repeatedly on the exact same randomized folds across calls?

Yes. For each feature, neighbors need an observed value for that feature, so the sets can differ. For a randomized CV splitter pass an integer random_state so repeated split calls give the same folds.

- Yes. For each feature, neighbors need an observed value for that feature, so the sets can differ.  [impute.rst L193–201](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L193-L201)
- For a randomized CV splitter pass an integer random_state so repeated split calls give the same folds.  [common_pitfalls.rst L263–270](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/common_pitfalls.rst#L263-L270)

## M21  A regression pipeline is judged by squared loss but my report needs a number in the same units as y. What metric should I report and which samples should be used after selecting hyperparameters?

Report RMSE, the square root of MSE, in the units of the target. Evaluate on held-out samples that were not used in grid search.

- Report RMSE, the square root of MSE, in the units of the target.  [model_evaluation.rst L2577–2578](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L2577-L2578)
- Evaluate on held-out samples that were not used in grid search.  [grid_search.rst L644–648](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L644-L648)

## M22  A classifier supplies no feature coefficients. How could I still greedily select a subset, and how can a splitter produce separately shuffled train/test draws with repeatable randomness?

SequentialFeatureSelector can evaluate subsets without coef_ or feature_importances_. Use ShuffleSplit with an explicit random_state seed.

- SequentialFeatureSelector can evaluate subsets without coef_ or feature_importances_.  [feature_selection.rst L309–314](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/feature_selection.rst#L309-L314)
- Use ShuffleSplit with an explicit random_state seed.  [cross_validation.rst L488–494](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L488-L494)

## M23  A sample can lack an integer-coded reading. I want to inspect missingness for every column before checking whether features with few observed values look spuriously important in a forest. How do I encode -1 and keep every indicator? What independent importance check does the guide suggest?

Use MissingIndicator with missing_values=-1. Specify features="all" so every input has an indicator. Use permutation importance on held-out data to check the training-based impurity ranking.

- Use MissingIndicator with missing_values=-1.  [impute.rst L277–286](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L277-L286)
- Specify features="all" so every input has an indicator.  [impute.rst L300–304](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L300-L304)
- Use permutation importance on held-out data to check the training-based impurity ranking.  [ensemble.rst L1145–1152](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L1145-L1152)

## M24  For a class-probability service with limited memory, how can I keep a single calibrated model and use CV predictions to fit its calibrator? What makes shuffled validation risky for timestamped articles?

Use ensemble=False. The calibrator learns from out-of-fold predictions, and one full-data classifier-calibrator pair serves predictions. Randomly shuffling timestamped articles can make train and validation examples artificially similar in time, inflating validation performance.

- Use ensemble=False. The calibrator learns from out-of-fold predictions, and one full-data classifier-calibrator pair serves predictions.  [calibration.rst L179–194](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L179-L194)
- Randomly shuffling timestamped articles can make train and validation examples artificially similar in time, inflating validation performance.  [cross_validation.rst L911–918](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/cross_validation.rst#L911-L918)

## U01  A GridSearchCV object was saved after trying 30 SVM configurations. Which exact parameter dictionary won my run?

Insufficient evidence. The guide explains how the winning configuration is selected. Its identity requires the fitted search result or the run's scores.

- Related context only  [grid_search.rst L69–71](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L69-L71)

## U02  My deployed text model encodes the merchant field with OneHotEncoder. Give the exact output column index for merchant QX-917.

Insufficient evidence. Learned categories depend on the training data. The fitted encoder, its ordering and configuration are missing.

- Related context only  [preprocessing.rst L599–600](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L599-L600)

## U03  A KNN imputer is filling the first glucose reading in my CSV. What exact floating-point value will it write?

Insufficient evidence. The value depends on the row, fitted training neighbors and weighting. Their values are absent.

- Related context only  [impute.rst L193–201](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L193-L201)

## U04  Will switching this deployed classifier to isotonic calibration raise its AUROC by at least 0.02 on next month's traffic?

Insufficient evidence. The method can change ranking through ties. A numerical change on future traffic requires predictions and labels from that population.

- Related context only  [calibration.rst L256–264](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L256-L264)

## U05  A production report shows balanced accuracy of 0.82. How many false positives were there in its positive-versus-negative confusion matrix?

Insufficient evidence. Balanced accuracy averages two rates. The single score does not identify the individual rates or class counts.

- Related context only  [model_evaluation.rst L693–702](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L693-L702)

## U06  A 200-tree model has held-out R-squared of 0.70. What was its mean squared error in dollars squared?

Insufficient evidence. R-squared gives a ratio to target variation. Target variation and the corresponding sample normalization or the observed residuals are missing.

- Related context only  [model_evaluation.rst L2448–2456](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/model_evaluation.rst#L2448-L2456)

## U07  For HistGradientBoostingClassifier, which child receives a missing measurement at node 17 of my fitted tree?

Insufficient evidence. Training learns routing per split. The direction at this node requires the fitted tree or its training information.

- Related context only  [ensemble.rst L181–188](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/ensemble.rst#L181-L188)

## U08  My search used n_jobs=-1 on four hosts. How many seconds will the next 12-configuration run take?

Insufficient evidence. Parallel fitting is documented, but workload size, hardware, scheduling and measured fit times for this run are missing.

- Related context only  [grid_search.rst L653–659](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/grid_search.rst#L653-L659)

## U09  Which scikit-learn release after 1.6.1 first changed the default for the account-tier encoder in our internal fork?

Insufficient evidence. The snapshot describes upstream encoding behavior. A later release history and the internal fork's changes are outside the corpus.

- Related context only  [preprocessing.rst L580–586](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/preprocessing.rst#L580-L586)

## U10  My stored calibration diagram has one point per bin. How many positive cases were in bin three if all I know is that the fraction of positives there was 0.6?

Insufficient evidence. The y coordinate supplies a fraction. The number of examples in that bin is missing.

- Related context only  [calibration.rst L53–56](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/calibration.rst#L53-L56)

## U11  The deployed selector kept four input columns. What were their original names in yesterday's lab result?

Insufficient evidence. Names can be inspected from a fitted preprocessing pipeline. The actual fitted selector and input feature names are missing.

- Related context only  [compose.rst L129–142](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/compose.rst#L129-L142)

## U12  Our team says missing entries were encoded by a negative integer before imputation. Which sentinel did our ingestion job actually use?

Insufficient evidence. The placeholder is configurable and minus one is only an example. The ingestion configuration or observed schema is missing.

- Related context only  [impute.rst L277–280](https://github.com/scikit-learn/scikit-learn/blob/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc/modules/impute.rst#L277-L280)

