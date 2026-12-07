"""Original, explicitly fictional tabloid stories for the local FRAME showcase.

Each piece is a humorous interpretation of one user-supplied image. No headline
describes a real production, person, announcement, or event.
"""

# (headline, standfirst, article paragraphs)
STORIES = {
    "demo-film-trailer": {
        "cover": "caldrukidrolkaki ahh.jpeg",
        "ru": (
            "Трейлер боевика «Не моргай» закончился за секунду: героя ударили до титров",
            "Постановщик обещал самый динамичный экшен года. Зрители моргнули и пропустили весь сюжет.",
            (
                "Студия «Резкий кадр» показала трейлер боевика «Не моргай». Главный герой торжественно вышел в кадр, вдохнул перед первой репликой и немедленно получил удар. На этом ролик закончился. Даже логотип студии не успел появиться.",
                "Режиссёр объяснил хронометраж новым творческим подходом: «Мы убрали всё лишнее: диалоги, экспозицию и надежду персонажа». Звукорежиссёр потратил три месяца на единственный шлепок, зато теперь его можно услышать даже на выключенных колонках.",
                "Зрители требуют режиссёрскую версию, в которой герой хотя бы успевает спросить «За что?». Продюсеры уже обсуждают сиквел «Не моргай 2: Я предупреждал» — по слухам, он будет на две секунды длиннее.",
            ),
        ),
        "en": (
            "Action trailer for 'Don't Blink' ends in one second: hero gets hit before the credits",
            "The director promised the year's fastest action. Anyone who blinked missed the entire plot.",
            (
                "Studio 'Sharp Cut' unveiled the trailer for 'Don't Blink'. The hero stepped into frame, inhaled to deliver his first line and immediately took a punch. The trailer ended before the studio logo could appear.",
                "The director called it a bold new approach: 'We removed all the filler: dialogue, exposition and the protagonist's optimism.' The sound designer spent three months perfecting the single slap, which can apparently be heard through muted speakers.",
                "Viewers are demanding a director's cut in which the hero at least gets to ask 'Why?' A sequel, 'Don't Blink 2: I Warned You', is rumored to be a full two seconds longer.",
            ),
        ),
        "ky": (
            "«Көз ирмебе» боевигинин трейлери бир секундда бүттү: каарман титрге жетпей сокку жеди",
            "Режиссёр жылдын эң ылдам экшенин убада кылган. Көз ирмегендер сюжетти толугу менен өткөрүп жиберишти.",
            (
                "«Чукул кадр» киностудиясы «Көз ирмебе» тасмасынын трейлерин көрсөттү. Башкы каарман кадрга чыгып, биринчи сөзүн айтайын дегенде эле сокку жеди. Трейлер бүттү, студиянын белгиси да көрүнгөн жок.",
                "Режиссёр муну жаңы ыкма деп атады: «Ашыкча нерсенин баарын алып салдык: диалогду, түшүндүрмөнү жана каармандын үмүтүн». Үн режиссёру жалгыз соккунун үнүн үч ай иштеп чыккан имиш.",
                "Көрүүчүлөр каарман жок дегенде «Эмне үчүн?» деп сураган узун версияны талап кылууда. «Көз ирмебе 2: Эскертпедим беле» аттуу уландысы эки секундга созулушу мүмкүн.",
            ),
        ),
    },
    "demo-series-announcement": {
        "cover": "_ (5).jpeg",
        "ru": (
            "Герой сериала узнал финал по лицу друга — сценаристов отправили переписывать сезон",
            "Одна ухмылка, один испуганный взгляд и три года работы сценарной комнаты насмарку.",
            (
                "В комедийном сериале «Не делай такое лицо» главный герой собирался расследовать загадку целый сезон. Но его приятель слишком выразительно улыбнулся, а второй свидетель посмотрел так, будто уже видел финальные титры. Тайна раскрылась на четвёртой минуте пилота.",
                "Шоураннер признался, что актёрам запрещали читать последнюю страницу сценария, но забыли запретить им пользоваться бровями. В результате главный злодей выдал себя одной интонацией, а массовка начала аплодировать раньше развязки.",
                "Новый план студии — выдавать персонажам солнцезащитные очки и снимать все подозрительные сцены со спины. Поклонники уже спорят, станет ли второй сезон детективом или курсом по контролю мимики.",
            ),
        ),
        "en": (
            "TV hero guesses the ending from his friend's face; writers ordered to redo the season",
            "One smug grin and one horrified stare ruined three years of plotting.",
            (
                "In the comedy series 'Don't Make That Face', the hero was meant to investigate a mystery for an entire season. Instead, a friend smiled far too knowingly and a witness looked as though the finale had already aired. The case was solved four minutes into the pilot.",
                "The showrunner said the cast had been forbidden from reading the final page of the script, but nobody thought to ban expressive eyebrows. The villain gave himself away with a single tone of voice while extras applauded before the reveal.",
                "The studio now plans to give every character sunglasses and shoot suspicious scenes from behind. Fans can't decide whether season two will be a detective story or an acting class about facial control.",
            ),
        ),
        "ky": (
            "Сериалдын каарманы досунун жүзүнөн финалды билип алды — сценарий кайра жазылат",
            "Бир жылмаюу жана бир корккон көз караш үч жылдык табышмакты жокко чыгарды.",
            (
                "«Антип караба» деген сериалда башкы каарман сырды бүт сезон бою ачмак. Бирок досу шектүү жылмайып, күбө финалды көрүп келгендей тиктеп койду. Табышмак биринчи сериянын төртүнчү мүнөтүндө чечилди.",
                "Продюсер актёрлорго сценарийдин акыркы барагын окууга тыюу салынганын, бирок кашын кыймылдатууга тыюу салынбаганын айтты. Жаман каарман бир гана үнү менен сырын ачып салды.",
                "Эми студия бардык каармандарга кара көз айнек кийгизип, шектүү учурларды артынан тартмакчы. Көрүүчүлөр экинчи сезон детектив болобу же мимика боюнча сабак болобу деп талашууда.",
            ),
        ),
    },
    "demo-anime-review": {
        "cover": "Kula diamond.jpeg",
        "ru": (
            "В новом аниме ввели налог на комбо: герой задолжал бюджету 47 ударов",
            "Один пинок с разворота стоил студии больше, чем вся спокойная жизнь персонажа.",
            (
                "В боевом аниме «Последний хит» герои решили выяснять отношения честно: каждый удар сначала надо согласовать с бухгалтерией. Первый боец не прочитал правила, выполнил комбо из 47 движений и моментально ушёл в минус.",
                "Аниматоры признались, что особенно дорогим оказался удар ногой в прыжке. На его прорисовку ушло столько кадров, что для разговора после боя персонажам оставили неподвижный фон и один мигающий глаз.",
                "По сюжету следующий противник предлагает рассрочку на спецприёмы. Фанаты уже придумали запрещённую технику «Возврат НДС»: она наносит двойной урон, но требует заполнить декларацию в трёх экземплярах.",
            ),
        ),
        "en": (
            "New fighting anime taxes combos: hero owes the studio 47 punches",
            "One flying kick cost more to animate than the hero's entire peaceful childhood.",
            (
                "In the action anime 'Final Hit', every punch must be approved by accounting. The first fighter forgot to read the rules, launched a 47-hit combo and immediately went into debt.",
                "Animators admitted that a single airborne kick consumed so many frames that the following conversation had to take place against a still background, with only one blinking eye moving.",
                "The next opponent is offering installments on special attacks. Fans have invented a forbidden technique called 'Tax Refund': double damage, provided you file three copies of the paperwork first.",
            ),
        ),
        "ky": (
            "Жаңы анимеде комбинацияга салык салынды: каарман 47 сокку үчүн карыз болуп калды",
            "Бир секирип тепкен кыймыл бүтүндөй сериянын бюджетин жеп койду.",
            (
                "«Акыркы сокку» деген мушташ анимесинде ар бир соккуну бухгалтерия бекитиши керек. Биринчи мушкер эрежени окубай, 47 соккудан турган комбинация жасап, дароо карызга батты.",
                "Аниматорлор асмандагы бир тепкиге ушунча көп кадр кеткенин айтышты: андан кийинки сүйлөшүүдө фон кыймылдабай, каармандын бир көзү гана ирмелет.",
                "Кийинки атаандаш атайын ыкмаларды бөлүп төлөөнү сунуштайт. Күйөрмандар «Салыкты кайтаруу» деген жашыруун ыкманы ойлоп табышты: зыяны эки эсе, бирок үч нуска документ толтуруу керек.",
            ),
        ),
    },
    "demo-extra-animation-studio": {
        "cover": "_ (4).jpeg",
        "ru": (
            "Анимационная студия открыла отдел аниме-девочек — на собеседование пришёл пулемётчик",
            "Охранник решил, что соискатель ошибся дверью. Соискатель был уверен, что попал в нужный жанр.",
            (
                "Студия «Милота и патроны» разместила объявление о наборе персонажей в новый сериал. Возле двери с надписью «ANIME GIRLS» выстроилась очередь, но первым вошёл огромный боец с пулемётом и папкой резюме.",
                "На вопрос об опыте работы он ответил, что умеет защищать друзей, эффектно смотреть в камеру и очень громко произносить название любимого бутерброда. Отдел кадров поставил плюс за харизму, но попросил больше не проводить тестовую стрельбу рядом с принтером.",
                "Теперь студия меняет жанр проекта с романтической комедии на «романтическую комедию с укреплённым входом». Первую серию обещают посвятить тому, как герой учится тихо стучать в дверь.",
            ),
        ),
        "en": (
            "Animation studio opens anime-girl department; a machine gunner applies first",
            "Security thought the candidate had the wrong door. The candidate insisted it was the right genre.",
            (
                "A studio called 'Cuteness & Ammunition' announced auditions for a new series. A queue formed outside the door marked 'ANIME GIRLS', but the first applicant was a giant fighter carrying a machine gun and a neatly printed résumé.",
                "Asked about his skills, he listed protecting friends, staring dramatically into cameras and shouting the name of his favorite sandwich. Human resources praised his charisma but asked him not to fire a test round near the office printer.",
                "The studio is now reclassifying its romantic comedy as 'a romantic comedy with reinforced doors'. Episode one will reportedly follow the fighter as he learns how to knock quietly.",
            ),
        ),
        "ky": (
            "Анимация студиясы аниме кыздар бөлүмүн ачты — маекке пулемёт көтөргөн жоокер келди",
            "Күзөтчү ал эшиктен жаңылды деп ойлоду. Талапкер болсо жанрды туура тандаганына ишенет.",
            (
                "«Мээрим жана ок-дары» студиясы жаңы сериалга каармандарды чакырды. «ANIME GIRLS» деген эшиктин алдына кезек түзүлдү, бирок биринчи болуп пулемёт жана резюме көтөргөн чоң жоокер кирди.",
                "Өнөрүн сурашканда ал досторун коргой аларын, камерага сүрдүү карарын жана сүйүктүү бутербродунун атын катуу айтарын билдирди. Кадр бөлүмү мүнөзүн жактырды, бирок принтердин жанында ок атууну токтотууну суранды.",
                "Эми студия романтикалык комедиясын «бекем эшиктери бар романтикалык комедия» деп өзгөртүүдө. Биринчи серияда жоокер эшикти акырын тыкылдатканды үйрөнөт.",
            ),
        ),
    },
    "demo-extra-drama-poster": {
        "cover": "57 (@kmnm_1403) on X.jpeg",
        "ru": (
            "В судебной дораме адвокаты так громко возражали, что судья перешёл на субтитры",
            "На заседании ещё не задали вопрос, а три человека уже встали и объявили протест.",
            (
                "Появился постер новой дорамы «Возражаю, ваша честь!». На нём юристы спорят одновременно, свидетель пытается вспомнить собственное имя, а судья смотрит на процесс как на финал шоу талантов.",
                "По сценарию каждое слово «Возражаю!» включало отдельный звуковой эффект. К третьей серии судья перестал слышать показания и распорядился выдавать участникам субтитры и номерки электронной очереди.",
                "Самый громкий адвокат требует ещё один сезон, чтобы закончить первую фразу. Зрители поддержали его, но попросили уменьшить громкость заставки и вернуть суду право хотя бы раз сказать «Следующий».",
            ),
        ),
        "en": (
            "Courtroom drama lawyers object so loudly the judge switches to subtitles",
            "Nobody has asked a question yet, but three people are already on their feet shouting objections.",
            (
                "The drama 'Objection, Your Honor!' has revealed its poster. The lawyers argue all at once, a witness tries to remember their own name, and the judge watches as though this is the finale of a talent show.",
                "The script gives every 'Objection!' its own sound effect. By episode three, the judge can no longer hear the testimony and orders subtitles and numbered queue tickets for everyone in court.",
                "The loudest attorney wants another season to finish his opening sentence. Viewers agree, but request a quieter theme song and at least one chance for the judge to say 'Next'.",
            ),
        ),
        "ky": (
            "Сот тууралуу дорамада адвокаттар катуу кыйкырып, судья субтитр колдонууга өттү",
            "Суроо али бериле элек, бирок үч киши ордунан туруп каршылык билдирип бүттү.",
            (
                "«Каршымын, урматтуу судья!» деген дораманын постери чыкты. Анда адвокаттар бир убакта талашып, күбө өз атын эстей албай, судья болсо таланттар шоусун көрүп отургандай тиктейт.",
                "Сценарийде ар бир «Каршымын!» деген сөзгө өзүнчө үн кошулат. Үчүнчү серияга келгенде судья көрсөтмөлөрдү уга албай, баарына субтитр жана кезек номери берилсин деп буйрук чыгарды.",
                "Эң катуу сүйлөгөн адвокат биринчи сүйлөмүн аяктоо үчүн дагы бир сезон сурап жатат. Көрүүчүлөр макул, бирок башкы музыканы акырындатууну өтүнүштү.",
            ),
        ),
    },
    "demo-extra-film-festival": {
        "cover": "A good team.jpeg",
        "ru": (
            "Фестиваль наградил лучший дуэт: пулемётчик и медик тянулись друг к другу 40 минут",
            "Критики назвали сцену вершиной киноискусства. Монтажёр назвал её причиной отпуска.",
            (
                "На фестивале «Кадр за кадром» главный приз неожиданно получил короткометражный фильм «Почти коснулись». Весь сюжет — большой пулемётчик на скале и медик, летящий к нему по воздуху, пытаются соприкоснуться пальцами.",
                "Режиссёр утверждает, что это размышление о дружбе, доверии и сложностях медицинской страховки в горах. Композитор написал для сцены сорок минут оркестровой музыки, а зрители успели заказать попкорн дважды.",
                "Жюри особенно отметило момент на тридцать девятой минуте, когда между пальцами осталось всего два сантиметра. Продолжение «Почти коснулись 2: Ещё ближе» уже анонсировано, но дату прикосновения создатели скрывают.",
            ),
        ),
        "en": (
            "Film festival awards best duo: gunner and medic reach for each other for 40 minutes",
            "Critics called it the height of cinema. The editor called it a reason to take a vacation.",
            (
                "At the 'Frame by Frame' festival, the grand prize went to a short film called 'Almost Touching'. The entire plot features a giant gunner sitting on a cliff and a medic flying toward him, their fingertips nearly meeting.",
                "The director says it's a meditation on friendship, trust and the challenges of mountain health insurance. The composer wrote a 40-minute orchestral score; the audience managed to order popcorn twice.",
                "The jury praised the moment at minute 39 when only two centimeters separated the fingers. A sequel, 'Almost Touching 2: Closer Than Ever', is planned, but the creators refuse to reveal when contact finally happens.",
            ),
        ),
        "ky": (
            "Кинофестиваль мыкты дуэтти тандады: пулемётчу менен дарыгер 40 мүнөт кол сунуп турушту",
            "Сынчылар муну кинонун туу чокусу дешти. Монтажёр болсо өргүү сурады.",
            (
                "«Кадр артынан кадр» фестивалында баш байгени «Аз калды» аттуу кыска тасма алды. Бүт окуя мындай: аскада пулемётчу отурат, дарыгер ага карай учат, экөө манжаларын тийгизе албай коюшат.",
                "Режиссёр муну достук, ишеним жана тоодогу медициналык камсыздандыруу тууралуу ой жүгүртүү деп атады. Композитор 40 мүнөттүк музыка жазды, ал эми көрүүчүлөр попкорнду эки жолу алып үлгүрүштү.",
                "Калыстар манжалардын ортосунда эки сантиметр калган 39-мүнөттү өзгөчө баалашты. «Аз калды 2: Андан да жакын» деген уландыда алар акыры кол тийгизеби — азырынча сыр.",
            ),
        ),
    },
    "demo-extra-anime-preview": {
        "cover": "𝘔𝘪𝘯𝘦_➥ 𝐀𝐤𝐚𝐦𝐞 𝐠𝐚 𝐊𝐢𝐥𝐥.jpeg",
        "ru": (
            "Героиня аниме установила в глаз сканер дедлайнов: понедельник стал финальным боссом",
            "Устройство видит просроченные задачи даже сквозь закрытый ноутбук. Теперь героиня боится смотреть на календарь.",
            (
                "В тизере аниме «Завтра точно сделаю» героиня активирует розовый киберглаз, который должен распознавать врагов. Но после обновления он начал показывать списки дел, непрочитанные письма и оставшиеся минуты до сдачи проекта.",
                "Первое испытание оказалось жестоким: сканер подсветил надпись «Понедельник, 08:00» краснее любого демона. Героиня попыталась закрыть глаз ладонью, но система вежливо предложила включить уведомления на втором глазу.",
                "В конце ролика появляется таинственный противник «Срочно, но неважно». Поклонники уверены: победить его можно только секретной техникой «Режим полёта», которую авторы берегут до финальной серии.",
            ),
        ),
        "en": (
            "Anime heroine installs deadline scanner in her eye; Monday becomes the final boss",
            "The device spots overdue tasks through a closed laptop. She no longer dares look at a calendar.",
            (
                "The teaser for anime 'I'll Do It Tomorrow' shows a heroine activating a pink cybernetic eye designed to spot enemies. After an update, however, it starts revealing to-do lists, unread messages and the minutes left until project submission.",
                "Her first challenge is brutal: 'Monday, 8:00 AM' glows redder than any demon. She tries covering the eye, but the device politely offers to enable notifications in the other one.",
                "The teaser ends with a mysterious enemy named 'Urgent But Unimportant'. Fans believe only a forbidden technique called 'Airplane Mode' can defeat it, and the writers are saving that move for the finale.",
            ),
        ),
        "ky": (
            "Аниме каарманы көзүнө дедлайн сканерин орнотту: дүйшөмбү акыркы босс болуп чыкты",
            "Сканер жабык ноутбуктун ичинен да бүтпөгөн тапшырмаларды көрөт. Эми каарман календарды ачуудан коркот.",
            (
                "«Эртең сөзсүз жасайм» деген анименин тизеринде кыз кызгылт киберкөзүн иштетет. Ал душманды табышы керек эле, бирок жаңыртуудан кийин тапшырмалар, окулбаган каттар жана дедлайнга калган мүнөттөрдү көрсөтө баштады.",
                "Биринчи сыноо оор болду: «Дүйшөмбү, 08:00» деген жазуу ар кандай желмогуздан да кызыл жанды. Кыз көзүн алаканы менен жапканда, система экинчи көзүнө да билдирме кошууну сунуштады.",
                "Тизердин аягында «Шашылыш, бирок маанисиз» аттуу душман пайда болот. Күйөрмандар аны «Учуу режими» деген жашыруун ыкма гана жеңет деп ойлошууда.",
            ),
        ),
    },
    "demo-extra-film-interview": {
        "cover": "_ (2).jpeg",
        "ru": (
            "Актёр пришёл на интервью с бриллиантами во рту — микрофон записал только блеск",
            "Ведущий задал первый вопрос, но камера автоматически переключилась на режим съёмки ювелирных изделий.",
            (
                "Исполнитель главной роли в криминальной комедии «Улыбка на миллион» появился на интервью с настолько сияющими зубами, что осветитель попросил выключить половину прожекторов. Огромные часы актёра тем временем показывали отдельный часовой пояс.",
                "На вопрос о подготовке к роли гость улыбнулся, и студийный микрофон начал ловить странный звон. Звукорежиссёр заявил, что драгоценности вступили в разговор раньше актёра, а оператору пришлось надеть солнцезащитные очки.",
                "Разговор закончился неожиданно: ведущий так и не узнал сюжет фильма, зато попросил контакты стоматолога. Продюсеры уже предлагают сделать улыбку отдельным персонажем и указать её первой в титрах.",
            ),
        ),
        "en": (
            "Actor arrives at interview with diamond teeth; microphone records nothing but sparkle",
            "The host asked one question before the camera switched itself to jewelry photography mode.",
            (
                "The star of the crime comedy 'Million-Dollar Smile' appeared at an interview with teeth so shiny the lighting technician asked to switch off half the lamps. The actor's enormous wristwatch appeared to display its own time zone.",
                "Asked how he prepared for the role, the guest smiled and the microphone began picking up a mysterious ringing sound. The sound engineer said the jewelry had started speaking first; the camera operator put on sunglasses.",
                "The host never learned the film's plot, but did ask for the dentist's number. Producers are now considering billing the smile as a separate character and listing it first in the credits.",
            ),
        ),
        "ky": (
            "Актёр маекке бриллиант тиш менен келди — микрофон жаркыраган үндү гана жазып алды",
            "Алып баруучу биринчи суроону бергенде камера өзү зер буюм тартуу режимине өттү.",
            (
                "«Миллиондук жылмаюу» деген комедиянын актёру маекке ушунчалык жалтыраган тиш менен келди: жарык берүүчү чырактардын жарымын өчүрүүнү суранды. Колундагы чоң саат болсо өзүнчө убакыт алкагын көрсөтүп тургандай сезилди.",
                "Ролго кантип даярданганы суралганда конок жылмайды, микрофон белгисиз шыңгыраган үн чыгара баштады. Үн режиссёру зер буюмдар актёрдон мурда сүйлөп жибергенин айтты, оператор кара көз айнек тагынды.",
                "Алып баруучу тасманын окуясын биле алган жок, бирок тиш доктурдун номерин сурады. Продюсерлер жылмаюуну өзүнчө каарман катары титрге биринчи жазууну ойлонуп жатышат.",
            ),
        ),
    },
    "demo-extra-series-premiere": {
        "cover": "_____.jpeg",
        "ru": (
            "Ковбой вызвал золотого воина на дуэль за место в кадре — сериал продлили на 80 сезонов",
            "Два персонажа из несовместимых жанров никак не поделят последнюю свободную сцену.",
            (
                "В сериале «Кто здесь главный герой?» обычный ковбой заметил, что в его кадре появился сияющий золотой боец с позой на целый разворот журнала. Ковбой попросил подвинуться, но соперник воспринял это как официальное объявление дуэли.",
                "Первый эпизод целиком ушёл на обмен грозными взглядами. Во втором ковбой предложил решить спор жребием, однако золотой воин успел произнести пафосный монолог на одиннадцать минут. Композитор от неожиданности включил сразу две главные темы.",
                "Студия объявила о продлении на 80 сезонов: по расчётам, только к сороковому персонажи договорятся, кому стоять слева. Финальную битву обещают снять, если кто-нибудь найдёт свободное место на съёмочной площадке.",
            ),
        ),
        "en": (
            "Cowboy challenges golden warrior for screen space; series renewed for 80 seasons",
            "Two characters from incompatible genres cannot agree who gets the last free spot in the shot.",
            (
                "In the series 'Who's the Main Character?', a cowboy discovers a gleaming golden fighter posing dramatically in the middle of his scene. He politely asks the stranger to move. The warrior interprets the request as a formal challenge to a duel.",
                "Episode one consists entirely of threatening stares. In episode two, the cowboy proposes drawing straws, but the golden fighter responds with an eleven-minute monologue. The composer accidentally plays both theme tunes at once.",
                "The studio has ordered 80 seasons: according to its calculations, the pair will only agree on who stands on the left by season 40. The final battle can begin once someone finds room on the set.",
            ),
        ),
        "ky": (
            "Ковбой алтын жоокерди кадрдагы орун үчүн дуэлге чакырды — сериал 80 сезонго узарды",
            "Эки башка жанрдын каарманы камеранын алдындагы бир бош орунду бөлүшө албай жатат.",
            (
                "«Бул жерде башкы каарман ким?» деген сериалда ковбой өзүнүн кадрында алтын түстүү, сүрдүү турган жоокерди көрдү. Ал андан бир аз жылууну суранды. Жоокер бул сөздү расмий дуэлге чакыруу катары кабыл алды.",
                "Биринчи серия бүтүндөй бири-бирин тиктөө менен өттү. Экинчи серияда ковбой чүчүкулак сунуштады, бирок алтын жоокер он бир мүнөттүк монолог баштады. Композитор жаңылышып эки башкы музыканы бир убакта койду.",
                "Студия сериалды 80 сезонго узартты: эсеп боюнча каармандар кыркынчы сезонго жеткенде гана ким сол жакта турарын чечишет. Акыркы кармаш үчүн тартуу аянтында бош орун табуу керек.",
            ),
        ),
    },
}
