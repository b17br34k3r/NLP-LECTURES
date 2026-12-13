SAY = [
# 1
"इस series के आखिरी lecture में आपका स्वागत है: text classification। हम शुरू करेंगे कि machine learning क्या है, फिर supervised learning, six stage machine learning process, और train test split। "
"फिर वो हिस्सा जो लगभग हर exam में आता है: confusion matrix और classification metrics, यानी accuracy, error rate, precision, recall और F1 score, और किसी real scenario में इनके बीच कैसे choose करें।",
# 2
"Machine learning data analysis का एक तरीका है जो analytical model building को automate करता है। ऐसे algorithms use करके जो data से बार बार सीखते हैं, ये computers को hidden insights ढूँढने देता है, बिना ये explicitly program किए कि कहाँ देखना है। "
"Spam के बारे में सोचिए। आप हाथ से rules लिखने की कोशिश कर सकते हैं: अगर message में free prize है, तो उसे spam mark करो। लेकिन spammers हर हफ़्ते अपने words बदल लेते हैं। Machine learning model इसके बजाय हज़ारों examples से patterns सीखता है। "
"ये हर जगह use होता है: banks में fraud detection, web search results, real time ads, credit scoring, equipment failures predict करना, network intrusion detection, Netflix और YouTube जैसे recommendation engines, customer segmentation, कौन से customers छोड़कर जाएँगे ये predict करना, image recognition, और हमारे लिए सबसे important दो: text sentiment analysis और email spam filtering।",
# 3
"हम जिस तरह की machine learning use करते हैं उसे supervised learning कहते हैं। Supervised learning algorithms labelled examples से train होते हैं, यानी ऐसे inputs जिनका सही output पहले से पता है। "
"Text के लिए, ये spam या legitimate label वाला email हो सकता है, या positive या negative label वाला movie review। "
"Algorithm को inputs के साथ सही outputs भी मिलते हैं। वो अपने output को सही output से compare करके errors ढूँढता है, और फिर उसी हिसाब से model को modify करता है। "
"Supervised learning वहाँ use होती है जहाँ historical data से likely future events predict किए जा सकें। "
"एक अच्छी analogy: answer key के साथ past papers solve करता हुआ student। आप question attempt करते हैं, key से check करते हैं, गलतियों से सीखते हैं, और repeat करते हैं। Past papers labelled training data हैं। असली exam, जो आपने कभी नहीं देखा, test data है।",
# 4
"ये है slides का machine learning process, एक real example के साथ: mobile network के लिए SMS spam filter। "
"Stage one, data acquisition। अपना data लीजिए, जैसे पाँच हज़ार SMS messages जिन पर ham या spam label लगा है। Stage two, data cleaning। Data को clean और format कीजिए। Text के लिए इसमें lecture one वाली preprocessing और vectorization शामिल है, जो text को numbers में बदलता है, क्योंकि model पढ़ नहीं सकता, सिर्फ गिन सकता है। "
"Stage three, data को training set और test set में split कीजिए, जैसे सत्तर percent और तीस percent। Stage four, model training और building: model को सिर्फ training data पर fit कीजिए। "
"Stage five, model testing: model को test data पर evaluate कीजिए। अगर results खराब हैं, तो model adjust कीजिए और stages four और five repeat कीजिए। Stage six, deployment: final model को network पर आने वाले नए real world messages पर use कीजिए।",
# 5
"Split से पहले हमारे data की हर row में features और एक label होता है। X features है, यानी input, जैसे message का text। Y label है, यानी सही answer, जैसे ham या spam। "
"Model fit करने से पहले हम data split करते हैं। क्यों? ताकि model को ऐसे data पर test कर सकें जो उसने कभी नहीं देखा। अगर आप training data पर ही test करें, तो model बस answers रट लेगा। ये ऐसा है जैसे final exam में बिल्कुल वही past paper आ जाए। High score से ये बिल्कुल पता नहीं चलेगा कि आपको असल में कितना समझ आया। "
"Train test split के बाद हमेशा चार components बनते हैं: X train, X test, y train और y test। ये बहुत common short exam question है, तो चारों नाम याद रखिए।",
# 6
"एक prediction कैसे check होती है? X test से एक raw test message लीजिए, जैसे, hi, how are you doing। ये vectorizer से गुज़रता है, जो इसे numbers में बदलता है। Vectorized message trained model में जाता है, जो prediction देता है, मान लीजिए HAM। "
"फिर हम prediction को y test के सही label से compare करते हैं। अगर सही label HAM है, तो prediction सही है। अगर सही label SPAM है, तो prediction गलत है। "
"हम X test के हर message के लिए ये repeat करते हैं, और आखिर में हमारे पास सही और गलत predictions की गिनती होती है। "
"अब slides की दो key realisations। पहली, real world में सारी गलतियों की कीमत बराबर नहीं होती। दूसरी, एक अकेला metric कभी पूरी कहानी नहीं बताता। इन्हें याद रखिए, अगली slides का दिल यही है।",
# 7
"हम predictions को confusion matrix में organise करते हैं। पहले तय कीजिए कि positive class कौन सी है। Spam filter के लिए positive का मतलब spam। Medical test के लिए positive का मतलब बीमारी है। "
"फिर हर test example चार groups में से किसी एक में जाता है। True positive: वो positive था, और model ने सही में हाँ कहा। False negative: वो positive था, लेकिन model ने ना कहा, तो हमने उसे miss कर दिया। "
"False positive: वो negative था, लेकिन model ने हाँ कहा, यानी false alarm। True negative: वो negative था, और model ने सही में ना कहा। "
"Ham spam slides में इन्हें true ham, true spam, false ham और false spam कहा गया है। "
"एक memory trick। दूसरा word बताता है model ने क्या कहा, positive या negative। पहला word बताता है वो सही था या नहीं, true या false। तो false negative का मतलब है model ने ना कहा, और वो गलत था।",
# 8
"अब formulas। इन्हें बिल्कुल exactly याद कीजिए। Accuracy है true positives plus true negatives, divided by total। Model overall कितनी बार सही है? जैसे, अगर सौ test messages हैं और model अस्सी सही करता है, तो accuracy है अस्सी बटा सौ, point eight, यानी अस्सी percent। "
"Error rate, जिसे misclassification rate भी कहते हैं, है false positives plus false negatives, divided by total। ये one minus accuracy के बराबर है। "
"Precision है true positives divided by true positives plus false positives। Model ने जितनों को positive बताया, उनमें से कितने सच में positive थे? Precision सिर्फ relevant cases पहचानने की ability है। "
"Recall है true positives divided by true positives plus false negatives। सारे असली positives में से हमने कितने ढूँढे? Recall सारे relevant cases ढूँढने की ability है। "
"F1 score है two times precision times recall, divided by precision plus recall। ये precision और recall का harmonic mean है।",
# 9
"चलिए slides का example solve करते हैं। एक सौ पैंसठ patients पर एक disease test। Positive का मतलब है हाँ, बीमारी है। "
"True negatives पचास हैं, false positives दस, false negatives पाँच, और true positives सौ। हमेशा पहले check कीजिए कि total बनता है: पचास plus दस plus पाँच plus सौ, एक सौ पैंसठ। ठीक है। "
"Accuracy: true positives plus true negatives, सौ plus पचास, एक सौ पचास, बटा एक सौ पैंसठ, देता है point nine one। "
"Error rate: false positives plus false negatives, दस plus पाँच, पंद्रह बटा एक सौ पैंसठ, point zero nine। ध्यान दीजिए point nine one plus point zero nine बराबर one। "
"Precision: सौ बटा सौ plus दस, यानी point nine one। Recall: सौ बटा सौ plus पाँच, यानी point nine five। "
"F1: two times point nine one times point nine five, divided by point nine one plus point nine five, लगभग point nine three। Exam में हमेशा पहले formula लिखिए, फिर values substitute कीजिए।",
# 10
"Accuracy कब fail होती है? Accuracy तब useful है जब classes balanced हों, यानी spam और ham messages लगभग बराबर हों। लेकिन unbalanced classes के साथ accuracy अच्छा choice नहीं है। "
"सोचिए निन्यानवे legitimate ham messages और एक spam message। एक बेकार model जो हमेशा ham predict करता है, निन्यानवे सही करता है। यानी निन्यानवे percent accuracy! "
"लेकिन recall देखिए। True positives zero हैं, और एक false negative है, तो recall है zero बटा one, यानी zero। ये एक भी spam नहीं पकड़ता। "
"Real world example: credit card fraud लगभग हज़ार में से एक transaction में होता है। जो model हमेशा कहे fraud नहीं है, वो ninety nine point nine percent accurate है और पूरी तरह बेकार है। इसीलिए banks accuracy के बजाय recall और precision देखते हैं।",
# 11
"कौन ज़्यादा matter करता है, precision या recall? ये इस पर depend करता है कि कौन सी गलती ज़्यादा महँगी है। "
"Precision पर focus कीजिए जब गलत तरीके से हाँ कहना, यानी false positive, costly, frustrating या wasteful हो। Slide का example है email spam filter। किसी important bank या work email को spam folder में भेज देना, कुछ spam messages inbox तक पहुँच जाने से कहीं ज़्यादा बुरा है। "
"Recall पर focus कीजिए जब किसी असली positive को miss करना, यानी false negative, dangerous, irreversible या बहुत महँगा हो। Slide का example है medical disease screening। किसी बीमार patient में cancer detect न कर पाना जानलेवा हो सकता है, जबकि false alarm से बस एक follow up test होता है। "
"और examples: airport security और fraud detection recall को priority देते हैं, कुछ बेगुनाह bags check करना बेहतर है बजाय एक weapon miss करने के। "
"किसी भी exam scenario में decide ऐसे कीजिए। पूछिए: यहाँ false positive की कीमत क्या है, और false negative की कीमत क्या है? उस metric को priority दीजिए जो आपको ज़्यादा महँगी गलती से बचाता है।",
# 12
"F1 score precision और recall को एक number में combine करता है। ये तब useful है जब आपको दोनों का best blend चाहिए। लेकिन harmonic mean क्यों, simple average क्यों नहीं? "
"क्योंकि harmonic mean extreme values को punish करता है। एक model लीजिए जिसका precision one point zero है और recall zero। Simple average है one plus zero बटा two, यानी point five। ये एक ठीक ठाक model लगता है। "
"लेकिन F1 है two times one times zero, जो zero है, divided by one, यानी zero। और zero ही सच है। Zero recall वाला model कुछ भी नहीं ढूँढता। "
"तो F1 तभी high होता है जब precision और recall दोनों अच्छे हों। Model एक perfect precision के पीछे एक बहुत खराब recall छुपा नहीं सकता।",
# 13
"अब पूरा exam style scenario solve करते हैं। एक mobile operator एक हज़ार messages पर spam filter test करता है। Spam positive है। चालीस spam messages पकड़े गए, true positives। बीस spam निकल गए, false negatives। तीस असली messages गलती से block हुए, false positives। नौ सौ दस असली messages pass हुए, true negatives। "
"Accuracy: चालीस plus नौ सौ दस बटा हज़ार, point nine five। Error rate: तीस plus बीस बटा हज़ार, point zero five। "
"Precision: चालीस बटा चालीस plus तीस, यानी चालीस बटा सत्तर, point five seven। Recall: चालीस बटा चालीस plus बीस, चालीस बटा साठ, point six seven। F1: two times point five seven times point six seven, बटा उनका sum, लगभग point six two। "
"अब trap। Always ham model: साठ spam और नौ सौ चालीस ham हैं, तो ये नौ सौ चालीस सही करता है, चौरानवे percent accuracy, zero recall के साथ। असली model के लगभग बराबर accuracy! "
"Interpretation: पंचानवे percent accuracy बढ़िया लगती है, लेकिन flag हुए messages में से सिर्फ सत्तावन percent असल में spam हैं, यानी तीस असली customer messages block हुए, और एक तिहाई spam अभी भी निकल रहा है। Spam filter के लिए false positive महँगी गलती है, तो हमें पहले precision improve करनी चाहिए।",
# 14
"ये है किसी भी metrics scenario की recipe। एक, positive class decide कीजिए, चारों cells label कीजिए, और check कीजिए कि total बनता है। दो, हर formula पहले लिखिए, फिर numbers substitute कीजिए, फिर two decimals तक round कीजिए। तीन, check कीजिए कि accuracy plus error rate बराबर one है। "
"चार, class balance check कीजिए। Accuracy वाला trap expose करने के लिए calculate कीजिए कि हमेशा majority class predict करने वाला model कितना score करेगा। "
"पाँच, किसी भी cost question के लिए पूछिए कि false positive की कीमत क्या है और false negative की क्या, और precision या recall choose कीजिए। छह, जब दोनों matter करें तो F1 use कीजिए, और harmonic mean को precision one, recall zero वाले example से explain कीजिए। "
"और सात, process questions के लिए six stages, X और y, fit करने से पहले split क्यों, चारों parts, और test message कैसे vectorizer और model से गुज़रकर y test से compare होता है, ये सब बताइए। "
"ये पाँचों lectures मिलकर आपके notes का हर topic cover करते हैं। पढ़ने का एक अच्छा तरीका: हर worked scenario पर video pause कीजिए, खुद solve कीजिए, फिर narration चलाकर अपना answer check कीजिए। Exams के लिए बहुत सारी शुभकामनाएँ!",
]
