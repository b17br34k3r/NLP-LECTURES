TITLE = "Lecture 5 - Text Classification: ML Basics & Classification Metrics"
FILENAME = "Lecture 5 - Text Classification and Metrics.mp4"

SLIDES = [
dict(title="Lecture 5: Text Classification",
     bullets=["What machine learning is and where it is used",
              "Supervised learning with labelled text",
              "The six-stage machine learning process",
              "Features (X), labels (y) and the train/test split",
              "The confusion matrix: TP, TN, FP, FN",
              "Accuracy, error rate, precision, recall, F1 - and when each one matters"],
     say="Welcome to the final lecture in this series: text classification. We start with what machine learning is, then supervised learning, the six stage machine learning process, and the train test split. "
         "Then the part that appears in almost every exam: the confusion matrix and the classification metrics, accuracy, error rate, precision, recall and F1 score, and how to choose between them in a real scenario."),

dict(title="What is machine learning?",
     bullets=["A method of data analysis that AUTOMATES analytical model building",
              "Algorithms learn ITERATIVELY from data, finding hidden insights without being explicitly programmed where to look"],
     table=[["Where ML is used", ""],
            ["Fraud detection", "Recommendation engines (Netflix, YouTube)"],
            ["Web search results", "Customer segmentation"],
            ["Real-time ads on web pages", "TEXT SENTIMENT ANALYSIS"],
            ["Credit scoring", "Predicting customer churn"],
            ["Predicting equipment failure", "Pattern and image recognition"],
            ["Network intrusion detection", "EMAIL SPAM FILTERING"]],
     colw=[5, 5],
     say="Machine learning is a method of data analysis that automates analytical model building. Using algorithms that learn iteratively from data, it lets computers find hidden insights without being explicitly programmed where to look. "
         "Think about spam. You could try writing rules by hand: if the message contains free prize, mark it as spam. But spammers change their words every week. A machine learning model learns the patterns from thousands of examples instead. "
         "It is used everywhere: fraud detection in banks, web search results, real time ads, credit scoring, predicting equipment failures, network intrusion detection, recommendation engines like Netflix and YouTube, customer segmentation, predicting which customers will leave, image recognition, and the two that matter most for us: text sentiment analysis and email spam filtering."),

dict(title="Supervised learning",
     bullets=["Trained on LABELLED examples - inputs where the correct output is already known",
              "- an email labelled spam / legitimate (ham)",
              "- a movie review labelled positive / negative",
              "The algorithm compares its output with the correct output, finds the ERRORS, and MODIFIES the model",
              "Used where historical data predicts likely future events"],
     box=("Real-world analogy", ["A student solving past papers with the answer key: attempt, check against the key, learn from mistakes, repeat. The past papers are the labelled training data; the real exam is the test data."]),
     say="The kind of machine learning we use is called supervised learning. Supervised learning algorithms are trained using labelled examples, meaning inputs where the desired output is already known. "
         "For text, that could be an email labelled spam or legitimate, or a movie review labelled positive or negative. "
         "The algorithm receives the inputs along with the correct outputs. It compares its own output with the correct output to find errors, and then modifies the model accordingly. "
         "Supervised learning is used where historical data can predict likely future events. "
         "A good analogy: a student solving past papers with the answer key. You attempt a question, check it against the key, learn from your mistakes, and repeat. The past papers are the labelled training data. The real exam, which you've never seen, is the test data."),

dict(title="The machine learning process",
     table=[["Stage", "What happens", "In an SMS spam project"],
            ["1. Data acquisition", "Get your data", "collect 5,000 SMS messages labelled ham / spam"],
            ["2. Data cleaning", "Clean and format; for text, VECTORIZE (turn into numbers)", "preprocessing from Lecture 1 + vectorizer"],
            ["3. Train / test split", "Divide into training data and test data", "e.g. 70% train, 30% test"],
            ["4. Model training & building", "Fit the model on the TRAINING data", "the model learns spam patterns"],
            ["5. Model testing", "Evaluate on the TEST data; adjust and repeat if needed", "compute accuracy, precision, recall"],
            ["6. Model deployment", "Use the final model on new real-world data", "filter live SMS on the network"]],
     colw=[2.8, 3.8, 3.8],
     say="Here is the machine learning process from your slides, with a real example: an SMS spam filter for a mobile network. "
         "Stage one, data acquisition. Get your data, for example five thousand SMS messages labelled ham or spam. Stage two, data cleaning. Clean and format the data. For text, this includes the preprocessing from lecture one and vectorization, which turns text into numbers, because a model can't read, it can only count. "
         "Stage three, split the data into a training set and a test set, for example seventy percent and thirty percent. Stage four, model training and building: fit the model on the training data only. "
         "Stage five, model testing: evaluate the model on the test data. If the results are poor, adjust the model and repeat stages four and five. Stage six, deployment: use the final model on new real world messages arriving on the network."),

dict(title="Features, labels and the train/test split",
     bullets=["X = FEATURES - the input (e.g. the text of the message)",
              "y = LABEL - the correct answer (e.g. ham or spam)",
              "We split the data BEFORE fitting the model - so we can test on data the model has NEVER seen",
              "After the split we ALWAYS have four components:"],
     code=["X_train   X_test   y_train   y_test",
           "",
           "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)"],
     box=("Why split first?", ["If you test on the training data, the model can just 'memorise' the answers - like getting the exact past paper in the final exam. A high score would tell you nothing about real performance."]),
     say="Before the split, every row of our data has features and a label. X is the features, the input, such as the text of the message. Y is the label, the correct answer, like ham or spam. "
         "Before we fit the model, we split the data. Why? So that we can test the model on data it has never seen. If you test on the training data, the model can simply memorise the answers. That's like getting exactly the same past paper in your final exam. A high score would tell you nothing about how well you actually understand. "
         "After a train test split, we always end up with four components: X train, X test, y train and y test. This is a very common short exam question, so remember all four names."),

dict(title="How one prediction is checked",
     code=["raw test SMS from X_test  ->  VECTORIZER  ->  vectorized message",
           "vectorized message  ->  TRAINED MODEL  ->  prediction: HAM",
           "compare with correct label from y_test:",
           "   HAM == HAM   ->  correct",
           "   HAM vs SPAM  ->  incorrect"],
     bullets=["Repeat for EVERY message in X_test -> count of correct and incorrect predictions"],
     box=("Two key realisations", ["1. In the real world, not all mistakes cost the same.",
                                   "2. A single metric never tells the whole story."]),
     say="How is one prediction checked? Take one raw test message from X test, for example, hi, how are you doing. It goes through the vectorizer, which converts it into numbers. The vectorized message goes into the trained model, which outputs a prediction, say HAM. "
         "We then compare the prediction with the correct label from y test. If the correct label is HAM, the prediction is correct. If the correct label is SPAM, the prediction is wrong. "
         "We repeat this for every message in X test, and at the end we have counts of correct and incorrect predictions. "
         "Now two key realisations from your slides. First, in the real world, not all mistakes cost the same. Second, a single metric never tells the whole story. Keep these in mind, they are the heart of the next slides."),

dict(title="The confusion matrix",
     table=[["", "Predicted POSITIVE", "Predicted NEGATIVE"],
            ["Actually POSITIVE", "TRUE POSITIVE (TP) - correctly said yes", "FALSE NEGATIVE (FN) - missed it"],
            ["Actually NEGATIVE", "FALSE POSITIVE (FP) - false alarm", "TRUE NEGATIVE (TN) - correctly said no"]],
     colw=[2.6, 3.7, 3.7],
     bullets=["First choose which class is 'positive' (e.g. SPAM, or 'has disease')",
              "Ham/spam slides: TRUE HAM, TRUE SPAM, FALSE HAM, FALSE SPAM",
              "All metrics compare predicted values with true values; what counts as 'good' depends on the situation"],
     box=("Memory trick", ["Second word = what the model SAID (Positive/Negative). First word = was it RIGHT (True/False). 'False Negative' = it said NO, and it was WRONG."]),
     say="We organise the predictions in a confusion matrix. First, decide which class is the positive class. For a spam filter, positive means spam. For a medical test, positive means has disease. "
         "Every test example then falls into one of four groups. True positive: it was positive, and the model correctly said yes. False negative: it was positive, but the model said no, so we missed it. "
         "False positive: it was negative, but the model said yes, a false alarm. True negative: it was negative, and the model correctly said no. "
         "In the ham spam slides, these are called true ham, true spam, false ham and false spam. "
         "Here is a memory trick. The second word is what the model said, positive or negative. The first word tells you if it was right, true or false. So a false negative means the model said no, and it was wrong."),

dict(title="The formulas",
     table=[["Metric", "Formula", "In words"],
            ["Accuracy", "(TP + TN) / Total", "How often is the model correct overall?"],
            ["Error rate", "(FP + FN) / Total  =  1 - Accuracy", "How often is it wrong overall?"],
            ["Precision", "TP / (TP + FP)", "Of everything predicted positive, how much really was? (finds ONLY relevant cases)"],
            ["Recall", "TP / (TP + FN)", "Of all real positives, how many did we find? (finds ALL relevant cases)"],
            ["F1-score", "2 x (P x R) / (P + R)", "Harmonic mean of precision and recall"]],
     colw=[2, 3.6, 5],
     box=("Simple example from the slides", ["100 test messages, 80 predicted correctly -> accuracy = 80 / 100 = 0.8 = 80%."]),
     say="Now the formulas. Learn them exactly. Accuracy is true positives plus true negatives, divided by the total. How often is the model correct overall? For example, if there are a hundred test messages and the model gets eighty right, accuracy is eighty over a hundred, point eight, or eighty percent. "
         "Error rate, also called misclassification rate, is false positives plus false negatives, divided by the total. It's the same as one minus accuracy. "
         "Precision is true positives divided by true positives plus false positives. Of everything the model predicted as positive, how much really was positive? Precision is the ability to identify only the relevant cases. "
         "Recall is true positives divided by true positives plus false negatives. Of all the real positives, how many did we find? Recall is the ability to find all the relevant cases. "
         "F1 score is two times precision times recall, divided by precision plus recall. It is the harmonic mean of precision and recall."),

dict(title="Worked example: disease test (165 patients)",
     table=[["n = 165", "Predicted NO", "Predicted YES"],
            ["Actual NO", "TN = 50", "FP = 10"],
            ["Actual YES", "FN = 5", "TP = 100"]],
     colw=[3, 3, 3],
     code=["Accuracy   = (100 + 50) / 165        = 150/165 = 0.91",
           "Error rate = (10 + 5) / 165          = 15/165  = 0.09",
           "Precision  = 100 / (100 + 10)        = 0.91",
           "Recall     = 100 / (100 + 5)         = 0.95",
           "F1         = 2(0.91)(0.95)/(0.91+0.95) = 0.93"],
     say="Let's work through the example from your slides. A disease test on one hundred and sixty five patients. Positive means yes, has disease. "
         "True negatives are fifty, false positives ten, false negatives five, and true positives one hundred. Always first check they add up: fifty plus ten plus five plus a hundred is one sixty five. Good. "
         "Accuracy: true positives plus true negatives, a hundred plus fifty, is one fifty, over one sixty five, gives point nine one. "
         "Error rate: false positives plus false negatives, ten plus five, fifteen over one sixty five, point zero nine. Notice point nine one plus point zero nine equals one. "
         "Precision: a hundred over a hundred plus ten, which is point nine one. Recall: a hundred over a hundred plus five, which is point nine five. "
         "F1: two times point nine one times point nine five, divided by point nine one plus point nine five, which gives about point nine three. In the exam, always write the formula first, then substitute."),

dict(title="When accuracy fails: unbalanced classes",
     bullets=["Accuracy is fine when classes are BALANCED (about as many spam as ham)",
              "Imagine 99 ham and 1 spam. A useless 'model' that ALWAYS says HAM:"],
     code=["TP = 0   FN = 1   FP = 0   TN = 99",
           "Accuracy = (0 + 99) / 100 = 99%     <- looks amazing!",
           "Recall   = 0 / (0 + 1)    = 0       <- catches NO spam at all"],
     box=("Real world", ["Credit-card fraud is about 1 in 1,000 transactions. A model that says 'never fraud' is 99.9% accurate - and completely useless. That is why banks look at RECALL and PRECISION, not accuracy."]),
     say="When does accuracy fail? Accuracy is useful when the classes are balanced, roughly the same number of spam and ham messages. But accuracy is not a good choice with unbalanced classes. "
         "Imagine ninety nine legitimate ham messages and one spam message. A useless model that always predicts ham gets ninety nine right. That's ninety nine percent accuracy! "
         "But look at recall. True positives are zero, and there is one false negative, so recall is zero over one, which is zero. It catches no spam at all. "
         "A real world example: credit card fraud is roughly one in a thousand transactions. A model that always says not fraud is ninety nine point nine percent accurate and completely useless. That's why banks look at recall and precision instead of accuracy."),

dict(title="Precision or recall - which matters more?",
     table=[["Focus on PRECISION when...", "Focus on RECALL when..."],
            ["Wrongly saying 'yes' (a false positive) is costly, frustrating or wasteful", "MISSING a real positive (a false negative) is dangerous, irreversible or very expensive"],
            ["EMAIL SPAM FILTER: sending an important bank or work email to spam is worse than letting a few spam messages through", "DISEASE SCREENING: missing cancer in a sick patient can be life-threatening; a false alarm just means a follow-up test"],
            ["Also: YouTube 'kids safe' recommendations, a court flagging people as guilty", "Also: airport security scanning, fraud detection, earthquake warnings"]],
     colw=[5, 5],
     box=("How to decide in an exam", ["Ask: 'What does a FALSE POSITIVE cost here? What does a FALSE NEGATIVE cost?' Prioritise the metric that protects you from the MORE expensive mistake."]),
     say="Which matters more, precision or recall? It depends on which mistake is more expensive. "
         "Focus on precision when wrongly saying yes, a false positive, is costly, frustrating or wasteful. The slide example is an email spam filter. Sending an important bank or work email to the spam folder is much worse than letting a few spam messages reach your inbox. "
         "Focus on recall when missing a real positive, a false negative, is dangerous, irreversible or extremely expensive. The slide example is medical disease screening. Failing to detect cancer in a sick patient can be life threatening, while a false alarm just leads to a follow up test. "
         "More examples: airport security and fraud detection prioritise recall, you'd rather check a few innocent bags than miss a weapon. "
         "Here's how to decide in any exam scenario. Ask: what does a false positive cost here, and what does a false negative cost? Prioritise the metric that protects you from the more expensive mistake."),

dict(title="Why F1 uses the harmonic mean",
     bullets=["F1 combines precision and recall into ONE score - useful when you want an optimal blend of both",
              "The harmonic mean PUNISHES extreme values"],
     code=["Precision = 1.0, Recall = 0.0",
           "Simple average = (1.0 + 0.0) / 2         = 0.5   <- looks OK",
           "F1 = 2 x (1.0 x 0.0) / (1.0 + 0.0)        = 0     <- the truth"],
     box=("Meaning", ["F1 is high ONLY when BOTH precision and recall are good. A model can't hide a terrible recall behind a perfect precision."]),
     say="The F1 score combines precision and recall into one number. It's useful when you want the best blend of both. But why the harmonic mean and not the simple average? "
         "Because the harmonic mean punishes extreme values. Take a model with precision one point zero and recall zero. The simple average is one plus zero over two, which is point five. That looks like an okay model. "
         "But F1 is two times one times zero, which is zero, divided by one, giving zero. And zero is the truth. A model with zero recall finds nothing. "
         "So F1 is high only when both precision and recall are good. A model cannot hide a terrible recall behind a perfect precision."),

dict(title="Worked scenario: SMS spam filter (1,000 messages)",
     table=[["n = 1,000", "Predicted SPAM", "Predicted HAM"],
            ["Actual SPAM", "TP = 40", "FN = 20"],
            ["Actual HAM", "FP = 30", "TN = 910"]],
     colw=[3, 3, 3],
     code=["Accuracy  = (40 + 910)/1000 = 0.95      Error = (30 + 20)/1000 = 0.05",
           "Precision = 40/(40 + 30) = 0.57        Recall = 40/(40 + 20) = 0.67",
           "F1 = 2(0.57)(0.67)/(0.57 + 0.67) = 0.62",
           "'Always HAM' model: (0 + 940)/1000 = 0.94 accuracy, recall = 0"],
     box=("Interpretation", ["95% accuracy looks great, but only 57% of flagged messages are really spam (30 real customer SMS blocked!) and a third of spam gets through. For a spam filter, raise PRECISION first."]),
     say="Let's solve the full exam style scenario. A mobile operator tests a spam filter on one thousand messages. Spam is positive. Forty spam messages were caught, true positives. Twenty spam got through, false negatives. Thirty real messages were wrongly blocked, false positives. Nine hundred and ten real messages passed, true negatives. "
         "Accuracy: forty plus nine ten over a thousand, point nine five. Error rate: thirty plus twenty over a thousand, point zero five. "
         "Precision: forty over forty plus thirty, which is forty over seventy, point five seven. Recall: forty over forty plus twenty, forty over sixty, point six seven. F1: two times point five seven times point six seven, over their sum, about point six two. "
         "Now the trap. The always ham model: there are sixty spam and nine forty ham, so it gets nine forty right, ninety four percent accuracy, with zero recall. Almost the same accuracy as the real model! "
         "Interpretation: ninety five percent accuracy looks great, but only fifty seven percent of flagged messages are really spam, which means thirty real customer messages were blocked, and a third of spam still gets through. For a spam filter, a false positive is the expensive mistake, so we should improve precision first."),

dict(title="How to solve ANY classification-metrics scenario",
     bullets=["1. Decide the POSITIVE class; label the four cells TP, FN, FP, TN; check they add up to the total",
              "2. Write each formula FIRST, then substitute, then round to 2 decimals",
              "3. Check: accuracy + error rate = 1",
              "4. Check class balance - compute the 'always majority class' accuracy to expose the trap",
              "5. Cost question: what does an FP cost? an FN cost? -> precision vs recall",
              "6. Use F1 when both matter; explain the harmonic mean with P = 1, R = 0",
              "7. For process questions: 6 stages, X and y, split BEFORE fitting, 4 parts, vectorizer -> model -> compare with y_test"],
     box=("You're ready", ["Together, Lectures 1-5 cover every topic in your notes. Pause the videos, redo the worked scenarios yourself, then check against the narration."]),
     say="Here's the recipe for any metrics scenario. One, decide the positive class, label the four cells, and check they add up to the total. Two, write each formula first, then substitute the numbers, then round to two decimals. Three, check that accuracy plus error rate equals one. "
         "Four, check the class balance. Compute what a model that always predicts the majority class would score, to expose the accuracy trap. "
         "Five, for any cost question, ask what a false positive costs and what a false negative costs, and choose precision or recall. Six, use F1 when both matter, and explain the harmonic mean with the precision one, recall zero example. "
         "And seven, for process questions, give the six stages, X and y, why we split before fitting, the four parts, and how a test message goes through the vectorizer and model and is compared with y test. "
         "Together, these five lectures cover every topic in your notes. A good way to study: pause the video at each worked scenario, solve it yourself, then play the narration to check your answer. Best of luck in your exams!"),
]
