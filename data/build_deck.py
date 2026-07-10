# -*- coding: utf-8 -*-
"""
開口練 · 內容工廠（Step 2）
把單字包補上：詞性變化 forms、搭配詞 collocations、例句 examples（en+zh）。
發音 audio 保持 null —— 由 App 執行時在瀏覽器端向字典 API 抓真人音檔、抓不到退回 TTS。

用法：python build_deck.py
會讀 decks/ceec-basic-01.json 的 word/pos/zh，合併下面 CONTENT，寫回同檔並驗證。
擴充新單字包：複製一份、換掉 DECK_FILE 與 CONTENT 即可。
"""
import json, os, sys

DECK_FILE = os.path.join(os.path.dirname(__file__), "decks", "ceec-basic-01.json")

# word -> (forms[], collocations[], examples[(en, zh)])
CONTENT = {
 "arrive": (["arrival (n.) 到達、抵達"], ["arrive at the airport 到達機場", "arrive in London 抵達倫敦"],
            [("We arrived at the hotel very late at night.", "我們在深夜很晚才到達飯店。"),
             ("The train will arrive on time.", "火車會準時抵達。")]),
 "begin": (["beginning (n.) 開始", "beginner (n.) 初學者"], ["begin with 以…開始", "begin to cry 開始哭"],
           [("The movie begins at seven.", "電影七點開始。"), ("Let's begin our lesson now.", "我們現在開始上課吧。")]),
 "borrow": ([], ["borrow money 借錢", "borrow a book 借書"],
            [("Can I borrow your pen?", "我可以借你的筆嗎？"), ("She borrowed some money from her friend.", "她向朋友借了一些錢。")]),
 "break": (["broken (adj.) 壞掉的", "breakable (adj.) 易碎的"], ["break a window 打破窗戶", "break the rules 違反規則"],
           [("Be careful not to break the glass.", "小心別打破玻璃杯。"), ("He broke his leg while playing soccer.", "他踢足球時弄斷了腿。")]),
 "bring": ([], ["bring an umbrella 帶傘", "bring good luck 帶來好運"],
           [("Please bring your book tomorrow.", "明天請帶你的書來。"), ("She brought some food to the party.", "她帶了一些食物來派對。")]),
 "build": (["building (n.) 建築物", "builder (n.) 建造者"], ["build a house 蓋房子", "build trust 建立信任"],
           [("They are building a new school.", "他們正在蓋一間新學校。"), ("It takes time to build a good friendship.", "建立好的友誼需要時間。")]),
 "buy": (["buyer (n.) 買家"], ["buy a gift 買禮物", "buy online 網購"],
         [("I want to buy a new phone.", "我想買一支新手機。"), ("She bought a dress for the party.", "她為派對買了一件洋裝。")]),
 "call": (["caller (n.) 來電者"], ["call someone 打電話給某人", "call for help 求救"],
          [("Please call me tonight.", "今晚請打給我。"), ("He called the police right away.", "他馬上報了警。")]),
 "carry": ([], ["carry a bag 提袋子", "carry on 繼續"],
           [("Can you carry this box for me?", "你能幫我搬這個箱子嗎？"), ("She carried her baby in her arms.", "她把寶寶抱在懷裡。")]),
 "catch": ([], ["catch a ball 接球", "catch a cold 感冒"],
           [("He ran fast to catch the bus.", "他跑得很快去趕公車。"), ("I caught a cold last week.", "我上週感冒了。")]),
 "change": (["changeable (adj.) 多變的"], ["change your mind 改變心意", "change clothes 換衣服"],
            [("The weather changes very quickly.", "天氣變得很快。"), ("She changed her plan at the last minute.", "她在最後一刻改變了計畫。")]),
 "choose": (["choice (n.) 選擇"], ["choose wisely 明智地選擇", "choose a color 選顏色"],
            [("You can choose any book you like.", "你可以選任何你喜歡的書。"), ("It's hard to choose between the two.", "在兩者之間選擇很難。")]),
 "cook": (["cook (n.) 廚師", "cooker (n.) 炊具"], ["cook dinner 煮晚餐", "cook rice 煮飯"],
          [("My mother cooks great food.", "我媽媽煮的食物很棒。"), ("He is cooking noodles for lunch.", "他正在煮麵當午餐。")]),
 "decide": (["decision (n.) 決定"], ["decide to go 決定去", "make a decision 做決定"],
            [("We decided to stay home.", "我們決定待在家。"), ("It's not easy to decide so fast.", "這麼快做決定不容易。")]),
 "draw": (["drawing (n.) 圖畫"], ["draw a picture 畫圖", "draw attention 引起注意"],
          [("The child likes to draw animals.", "這孩子喜歡畫動物。"), ("Can you draw a map for me?", "你能幫我畫張地圖嗎？")]),
 "drink": (["drink (n.) 飲料"], ["drink water 喝水", "drink coffee 喝咖啡"],
           [("You should drink more water.", "你應該多喝水。"), ("She drinks tea every morning.", "她每天早上喝茶。")]),
 "drive": (["driver (n.) 駕駛", "driving (n.) 開車"], ["drive a car 開車", "drive carefully 小心開車"],
           [("He drives to work every day.", "他每天開車上班。"), ("Please drive carefully in the rain.", "下雨時請小心開車。")]),
 "enjoy": (["enjoyable (adj.) 愉快的", "enjoyment (n.) 樂趣"], ["enjoy the party 享受派對", "enjoy yourself 玩得開心"],
           [("I really enjoy listening to music.", "我真的很享受聽音樂。"), ("They enjoyed their trip to Japan.", "他們很享受日本之旅。")]),
 "explain": (["explanation (n.) 解釋"], ["explain a problem 解釋問題", "explain clearly 清楚解釋"],
             [("Can you explain this word to me?", "你能跟我解釋這個字嗎？"), ("The teacher explained the rules again.", "老師又解釋了一次規則。")]),
 "feel": (["feeling (n.) 感覺"], ["feel happy 感到快樂", "feel tired 覺得累"],
          [("I feel much better today.", "我今天覺得好多了。"), ("She felt sad after the movie.", "看完電影她覺得難過。")]),
 "find": ([], ["find a job 找工作", "find out 查明"],
          [("I can't find my keys.", "我找不到我的鑰匙。"), ("She found a nice restaurant near her home.", "她在家附近找到一間不錯的餐廳。")]),
 "finish": ([], ["finish work 完成工作", "finish on time 準時完成"],
            [("Did you finish your homework?", "你的作業做完了嗎？"), ("We finished the project last night.", "我們昨晚完成了這個專案。")]),
 "forget": (["forgetful (adj.) 健忘的"], ["forget the name 忘記名字", "forget to call 忘了打電話"],
            [("Don't forget to lock the door.", "別忘了鎖門。"), ("I forgot his birthday again.", "我又忘了他的生日。")]),
 "give": ([], ["give a gift 送禮", "give up 放棄"],
          [("She gave me a nice present.", "她給了我一份很棒的禮物。"), ("Never give up your dream.", "永遠不要放棄你的夢想。")]),
 "grow": (["growth (n.) 成長"], ["grow up 長大", "grow vegetables 種菜"],
          [("Children grow up so fast.", "孩子長得好快。"), ("They grow rice on the farm.", "他們在農場種稻。")]),
 "happen": ([], ["happen to 碰巧", "what happened 發生什麼事"],
            [("What happened to your phone?", "你的手機怎麼了？"), ("The accident happened last night.", "意外發生在昨晚。")]),
 "hope": (["hopeful (adj.) 充滿希望的"], ["hope for the best 抱最好的希望", "I hope so 我希望如此"],
          [("I hope you feel better soon.", "希望你早點好起來。"), ("We hope to see you again.", "我們希望再見到你。")]),
 "join": ([], ["join a club 加入社團", "join us 加入我們"],
          [("Would you like to join us for dinner?", "你想跟我們一起吃晚餐嗎？"), ("She joined the school band last year.", "她去年加入了學校樂團。")]),
 "keep": ([], ["keep a promise 遵守承諾", "keep quiet 保持安靜"],
          [("Please keep the room clean.", "請保持房間乾淨。"), ("He always keeps his word.", "他總是信守承諾。")]),
 "learn": (["learner (n.) 學習者", "learning (n.) 學習"], ["learn English 學英文", "learn from mistakes 從錯誤中學習"],
           [("I want to learn how to swim.", "我想學游泳。"), ("We learn something new every day.", "我們每天學到新東西。")]),
 "leave": ([], ["leave home 離開家", "leave a message 留言"],
           [("She left home at eight.", "她八點離開家。"), ("Please leave a message after the beep.", "請在嗶聲後留言。")]),
 "lose": (["loss (n.) 損失", "loser (n.) 輸家"], ["lose weight 減重", "lose a game 輸掉比賽"],
          [("I don't want to lose you.", "我不想失去你。"), ("Our team lost the game yesterday.", "我們的隊伍昨天輸了比賽。")]),
 "meet": (["meeting (n.) 會議"], ["meet a friend 見朋友", "nice to meet you 很高興認識你"],
          [("Let's meet at the station.", "我們在車站碰面吧。"), ("I met an old friend today.", "我今天遇到一位老朋友。")]),
 "move": (["movement (n.) 動作、運動"], ["move house 搬家", "move slowly 慢慢移動"],
          [("They moved to a new city.", "他們搬到一座新城市。"), ("Please move your car.", "請移一下你的車。")]),
 "pay": (["payment (n.) 付款"], ["pay the bill 付帳單", "pay attention 注意"],
         [("I'll pay for dinner tonight.", "今晚晚餐我請客。"), ("Please pay attention in class.", "上課請專心。")]),
 "practice": ([], ["practice English 練習英文", "practice makes perfect 熟能生巧"],
              [("She practices the piano every day.", "她每天練鋼琴。"), ("You need more practice to get better.", "你需要多練習才會進步。")]),
 "prepare": (["preparation (n.) 準備"], ["prepare for a test 準備考試", "prepare dinner 準備晚餐"],
             [("We are preparing for the trip.", "我們正在為旅行做準備。"), ("She prepared a big meal for us.", "她為我們準備了一頓大餐。")]),
 "remember": ([], ["remember to do 記得做", "remember the day 記得那天"],
              [("Please remember to call me.", "請記得打給我。"), ("I remember his face clearly.", "我清楚記得他的臉。")]),
 "share": ([], ["share a room 共用一間房", "share ideas 分享想法"],
           [("They share a small apartment.", "他們合租一間小公寓。"), ("She likes to share food with friends.", "她喜歡跟朋友分享食物。")]),
 "understand": (["understanding (n.) 理解"], ["understand the question 理解問題", "hard to understand 難以理解"],
                [("I don't understand this sentence.", "我看不懂這個句子。"), ("Do you understand what I mean?", "你懂我的意思嗎？")]),
 "answer": (["answer (v.) 回答"], ["the right answer 正確答案", "answer the question 回答問題"],
            [("I don't know the answer.", "我不知道答案。"), ("Her answer was very clear.", "她的回答很清楚。")]),
 "beach": ([], ["go to the beach 去海灘", "a sandy beach 沙灘"],
           [("We played on the beach all day.", "我們在海灘玩了一整天。"), ("The beach is crowded in summer.", "夏天海灘很擁擠。")]),
 "book": (["bookstore (n.) 書店"], ["read a book 讀書", "a comic book 漫畫書"],
          [("This book is really interesting.", "這本書真的很有趣。"), ("She reads a book every week.", "她每週讀一本書。")]),
 "breakfast": ([], ["eat breakfast 吃早餐", "a big breakfast 豐盛的早餐"],
               [("I have breakfast at seven.", "我七點吃早餐。"), ("Breakfast is the most important meal.", "早餐是最重要的一餐。")]),
 "city": ([], ["a big city 大城市", "city life 城市生活"],
          [("Taipei is a busy city.", "台北是個繁忙的城市。"), ("He lives in a small city.", "他住在一座小城市。")]),
 "class": (["classmate (n.) 同學", "classroom (n.) 教室"], ["English class 英文課", "after class 下課後"],
           [("Our class starts at nine.", "我們的課九點開始。"), ("She is the best student in class.", "她是班上最好的學生。")]),
 "dinner": ([], ["have dinner 吃晚餐", "a family dinner 家庭聚餐"],
            [("Dinner is ready!", "晚餐好了！"), ("We had dinner together last night.", "我們昨晚一起吃晚餐。")]),
 "doctor": ([], ["see a doctor 看醫生", "a good doctor 好醫生"],
            [("You should see a doctor.", "你應該去看醫生。"), ("The doctor is very kind.", "這位醫生很親切。")]),
 "dream": (["dream (v.) 做夢", "dreamer (n.) 夢想家"], ["a sweet dream 美夢", "follow your dream 追逐夢想"],
           [("I had a strange dream last night.", "我昨晚做了個奇怪的夢。"), ("Her dream is to become a teacher.", "她的夢想是當老師。")]),
 "family": ([], ["a big family 大家庭", "family time 家庭時光"],
            [("I love my family very much.", "我非常愛我的家人。"), ("They are a happy family.", "他們是幸福的一家人。")]),
 "friend": (["friendly (adj.) 友善的", "friendship (n.) 友誼"], ["a close friend 摯友", "make friends 交朋友"],
            [("She is my best friend.", "她是我最好的朋友。"), ("It's easy to make friends here.", "在這裡很容易交朋友。")]),
 "fruit": ([], ["fresh fruit 新鮮水果", "eat fruit 吃水果"],
           [("Apples are my favorite fruit.", "蘋果是我最愛的水果。"), ("You should eat more fruit.", "你應該多吃水果。")]),
 "holiday": ([], ["summer holiday 暑假", "a national holiday 國定假日"],
             [("We are going to Japan for the holiday.", "我們假期要去日本。"), ("The children love the holiday.", "孩子們喜歡假期。")]),
 "hospital": ([], ["go to the hospital 去醫院", "a big hospital 大醫院"],
              [("My father is in the hospital.", "我爸爸住院了。"), ("The hospital is near my house.", "醫院離我家很近。")]),
 "idea": ([], ["a good idea 好點子", "have an idea 有個想法"],
          [("That's a great idea!", "那是個好主意！"), ("I have no idea what to do.", "我不知道該怎麼辦。")]),
 "job": ([], ["a good job 好工作", "find a job 找工作"],
         [("She has a new job.", "她有一份新工作。"), ("He is looking for a job.", "他正在找工作。")]),
 "letter": ([], ["write a letter 寫信", "a love letter 情書"],
            [("I got a letter from my friend.", "我收到朋友的一封信。"), ("She wrote a letter to her teacher.", "她寫了一封信給老師。")]),
 "market": ([], ["a night market 夜市", "go to the market 去市場"],
            [("We buy vegetables at the market.", "我們在市場買菜。"), ("The night market is very lively.", "夜市非常熱鬧。")]),
 "money": ([], ["save money 存錢", "spend money 花錢"],
           [("I don't have enough money.", "我的錢不夠。"), ("He saves money every month.", "他每個月存錢。")]),
 "morning": ([], ["in the morning 在早上", "good morning 早安"],
             [("I go jogging every morning.", "我每天早上慢跑。"), ("She feels fresh in the morning.", "她早上精神很好。")]),
 "mountain": ([], ["climb a mountain 爬山", "a high mountain 高山"],
              [("We climbed the mountain together.", "我們一起爬了那座山。"), ("The mountain is covered with snow.", "那座山被雪覆蓋。")]),
 "movie": ([], ["watch a movie 看電影", "a horror movie 恐怖片"],
           [("Let's watch a movie tonight.", "我們今晚看電影吧。"), ("This movie is really exciting.", "這部電影真刺激。")]),
 "music": (["musician (n.) 音樂家", "musical (adj.) 音樂的"], ["listen to music 聽音樂", "pop music 流行音樂"],
           [("I love listening to music.", "我愛聽音樂。"), ("Music makes me relax.", "音樂讓我放鬆。")]),
 "nature": (["natural (adj.) 自然的"], ["enjoy nature 享受大自然", "the beauty of nature 大自然之美"],
            [("We should protect nature.", "我們應該保護大自然。"), ("She loves being close to nature.", "她喜歡親近大自然。")]),
 "neighbor": (["neighborhood (n.) 鄰里"], ["a good neighbor 好鄰居", "next-door neighbor 隔壁鄰居"],
              [("My neighbor is very friendly.", "我的鄰居很友善。"), ("We help our neighbors often.", "我們常幫助鄰居。")]),
 "plan": (["plan (v.) 計畫"], ["make a plan 訂計畫", "a travel plan 旅行計畫"],
          [("What's your plan for the weekend?", "你週末有什麼計畫？"), ("We changed our plan.", "我們改變了計畫。")]),
 "problem": ([], ["solve a problem 解決問題", "no problem 沒問題"],
             [("We have a big problem.", "我們有個大問題。"), ("She solved the problem quickly.", "她很快解決了問題。")]),
 "question": ([], ["ask a question 問問題", "a good question 好問題"],
              [("Can I ask you a question?", "我可以問你一個問題嗎？"), ("That's a difficult question.", "那是個難題。")]),
 "restaurant": ([], ["a nice restaurant 不錯的餐廳", "a fast-food restaurant 速食店"],
                [("This restaurant serves great food.", "這家餐廳的食物很棒。"), ("We ate at a Japanese restaurant.", "我們在一家日本餐廳吃飯。")]),
 "river": ([], ["a long river 長河", "cross the river 過河"],
           [("The river is very clean.", "這條河很乾淨。"), ("Children are swimming in the river.", "孩子們在河裡游泳。")]),
 "school": ([], ["go to school 上學", "after school 放學後"],
            [("I walk to school every day.", "我每天走路上學。"), ("Our school is very big.", "我們學校很大。")]),
 "story": ([], ["tell a story 說故事", "a true story 真實故事"],
           [("Grandma told us a story.", "奶奶跟我們說了個故事。"), ("This is a sad story.", "這是個悲傷的故事。")]),
 "student": ([], ["a good student 好學生", "a college student 大學生"],
             [("She is a hardworking student.", "她是個用功的學生。"), ("The students are taking a test.", "學生們正在考試。")]),
 "teacher": (["teach (v.) 教"], ["a good teacher 好老師", "an English teacher 英文老師"],
             [("My teacher is very kind.", "我的老師很親切。"), ("He wants to be a teacher.", "他想當老師。")]),
 "weather": ([], ["good weather 好天氣", "bad weather 壞天氣"],
             [("The weather is nice today.", "今天天氣很好。"), ("We stayed home because of the bad weather.", "我們因為天氣不好待在家。")]),
 "afraid": ([], ["afraid of dogs 怕狗", "be afraid to speak 不敢說"],
            [("She is afraid of the dark.", "她怕黑。"), ("Don't be afraid to try.", "別害怕嘗試。")]),
 "angry": (["anger (n.) 憤怒", "angrily (adv.) 生氣地"], ["angry with someone 對某人生氣", "get angry 生氣"],
           [("My mom was angry with me.", "我媽對我生氣。"), ("He got angry very easily.", "他很容易生氣。")]),
 "beautiful": (["beauty (n.) 美", "beautifully (adv.) 美麗地"], ["a beautiful girl 美麗的女孩", "a beautiful view 美景"],
               [("What a beautiful day!", "多美好的一天！"), ("The garden looks beautiful in spring.", "花園在春天很美。")]),
 "busy": ([], ["busy with work 忙於工作", "a busy street 繁忙的街道"],
          [("I'm very busy today.", "我今天很忙。"), ("She is busy preparing for the test.", "她忙著準備考試。")]),
 "careful": (["carefully (adv.) 小心地", "care (n.) 小心"], ["be careful 小心", "a careful driver 小心的駕駛"],
             [("Be careful on the road.", "路上小心。"), ("He is careful with money.", "他用錢很小心。")]),
 "cheap": ([], ["cheap clothes 便宜的衣服", "a cheap ticket 便宜的票"],
           [("These shoes are very cheap.", "這雙鞋很便宜。"), ("We found a cheap hotel.", "我們找到一間便宜的旅館。")]),
 "clean": (["clean (v.) 打掃", "cleaner (n.) 清潔工"], ["a clean room 乾淨的房間", "keep clean 保持乾淨"],
           [("Her room is always clean.", "她的房間總是很乾淨。"), ("Please keep the table clean.", "請保持桌子乾淨。")]),
 "dangerous": (["danger (n.) 危險"], ["a dangerous place 危險的地方", "dangerous to swim 游泳很危險"],
               [("It's dangerous to drive fast.", "開快車很危險。"), ("This road is dangerous at night.", "這條路晚上很危險。")]),
 "delicious": ([], ["delicious food 美味的食物", "taste delicious 嚐起來美味"],
               [("The cake is delicious.", "蛋糕很好吃。"), ("My mom makes delicious soup.", "我媽煮的湯很好喝。")]),
 "difficult": (["difficulty (n.) 困難"], ["a difficult question 難題", "difficult to learn 難學"],
               [("This math problem is difficult.", "這道數學題很難。"), ("Learning a language can be difficult.", "學語言可能很難。")]),
 "easy": (["easily (adv.) 容易地"], ["an easy test 簡單的測驗", "easy to use 容易使用"],
          [("This game is very easy.", "這個遊戲很簡單。"), ("The phone is easy to use.", "這支手機很好用。")]),
 "expensive": ([], ["an expensive car 昂貴的車", "too expensive 太貴"],
               [("This bag is too expensive.", "這個包包太貴了。"), ("They stayed at an expensive hotel.", "他們住在一間昂貴的旅館。")]),
 "famous": (["fame (n.) 名聲"], ["a famous singer 有名的歌手", "famous for 以…聞名"],
            [("He is a famous actor.", "他是個有名的演員。"), ("This city is famous for its food.", "這座城市以美食聞名。")]),
 "free": (["freedom (n.) 自由", "freely (adv.) 自由地"], ["free time 空閒時間", "for free 免費"],
          [("Are you free this weekend?", "你這週末有空嗎？"), ("The concert is free.", "這場演唱會是免費的。")]),
 "happy": (["happily (adv.) 快樂地", "happiness (n.) 幸福"], ["happy birthday 生日快樂", "be happy to help 樂意幫忙"],
           [("I am so happy to see you again.", "再次見到你我好開心。"), ("The children are playing happily.", "孩子們正開心地玩耍。")]),
 "healthy": (["health (n.) 健康"], ["a healthy diet 健康的飲食", "stay healthy 保持健康"],
             [("Eating vegetables keeps you healthy.", "吃蔬菜讓你健康。"), ("She lives a healthy life.", "她過著健康的生活。")]),
 "hungry": (["hunger (n.) 飢餓"], ["feel hungry 覺得餓", "hungry for food 渴望食物"],
            [("I'm so hungry now.", "我現在好餓。"), ("The dog looks hungry.", "這隻狗看起來很餓。")]),
 "important": (["importance (n.) 重要性"], ["an important meeting 重要的會議", "important to know 重要而該知道"],
               [("Family is very important to me.", "家人對我很重要。"), ("This is an important decision.", "這是個重要的決定。")]),
 "interesting": (["interest (n.) 興趣", "interested (adj.) 感興趣的"], ["an interesting book 有趣的書", "sounds interesting 聽起來有趣"],
                 [("The story is very interesting.", "這故事很有趣。"), ("I find history interesting.", "我覺得歷史很有趣。")]),
 "kind": (["kindness (n.) 仁慈", "kindly (adv.) 親切地"], ["a kind person 善良的人", "kind to animals 善待動物"],
          [("She is kind to everyone.", "她對每個人都很親切。"), ("Thank you for being so kind.", "謝謝你這麼親切。")]),
 "lucky": (["luck (n.) 運氣", "luckily (adv.) 幸運地"], ["a lucky day 幸運的一天", "lucky to win 幸運獲勝"],
           [("You are so lucky!", "你真幸運！"), ("It was a lucky guess.", "那是個幸運的猜測。")]),
 "popular": (["popularity (n.) 受歡迎"], ["a popular song 流行歌曲", "popular with students 受學生歡迎"],
             [("This singer is very popular.", "這位歌手很受歡迎。"), ("The game is popular among kids.", "這遊戲在孩子間很受歡迎。")]),
 "quiet": (["quietly (adv.) 安靜地"], ["a quiet place 安靜的地方", "be quiet 安靜"],
           [("Please be quiet in the library.", "在圖書館請保持安靜。"), ("She lives in a quiet town.", "她住在一個安靜的小鎮。")]),
 "tired": (["tiring (adj.) 累人的"], ["feel tired 覺得累", "tired of waiting 厭倦等待"],
           [("I'm too tired to walk.", "我累到走不動。"), ("He looked tired after work.", "他下班後看起來很累。")]),
 "wonderful": (["wonder (n.) 奇蹟、驚奇"], ["a wonderful time 美好的時光", "wonderful news 好消息"],
               [("We had a wonderful time.", "我們度過了美好的時光。"), ("What a wonderful surprise!", "多棒的驚喜！")]),
}


def main():
    with open(DECK_FILE, encoding="utf-8") as f:
        deck = json.load(f)

    missing = []
    for card in deck["cards"]:
        w = card["word"]
        if w not in CONTENT:
            missing.append(w)
            continue
        forms, coll, ex = CONTENT[w]
        card["forms"] = list(forms)
        card["collocations"] = list(coll)
        card["examples"] = [{"en": e, "zh": z} for e, z in ex]
        # audio 保持 null：App 執行時在瀏覽器端向字典 API 抓真人音檔，抓不到退回 TTS

    if missing:
        print("WARNING: 缺內容的單字 =", missing, file=sys.stderr)

    filled = sum(1 for c in deck["cards"] if c["examples"])
    deck["meta"]["contentFilled"] = filled
    deck["meta"]["note"] = ("Step 2 完成：forms/collocations/examples 已由內容工廠補齊。"
                            "audio 為 null，由 App 執行時在瀏覽器端向字典 API 抓真人音檔、抓不到退回 TTS。")

    with open(DECK_FILE, "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, indent=2)

    print("done. cards=%d filled=%d missing=%d" % (len(deck["cards"]), filled, len(missing)))


if __name__ == "__main__":
    main()
