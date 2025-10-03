// CSV Data - This contains all your processed contacts
const csvData = `property_address,property_type,building_size_sqft,lot_size_acres,company_name,first_name,last_name,full_name,phone_number,email,batch_number,batch_day,email1_sent,email1_sent_date,email2_sent,email2_sent_date,email3_sent,email3_sent_date,responded,response_date
"2151 Michelson Dr - 2151 Michelson, Irvine, CA 92612",Office,105505,5,Simplex Realty Service Inc,Roger,Doebke,Roger Doebke,(949) 833-8455 (p),rogerdoebke@simplexrealty.com,1,1,False,,False,,False,,False,
"5650 El Camino Real - Carlsbad Gateway Center, Carlsbad, CA 92008",Office,50071,13,Judson Cornish,Judson,Cornish,Judson Cornish,(858) 454-7167 (p),judc@me.com,1,1,False,,False,,False,,False,
"915 W Imperial Hwy, Brea, CA 92821",Office,82250,4,Healthcare Property Advisors,James,McGrade,James McGrade,(714) 871-8886 (p),james.mcgrade@ii-hpa.com,1,1,False,,False,,False,,False,
"2560-2566 Catamaran Way, Chula Vista, CA 91914",Office,12790,13,Tav Parsad LLC,Jasneet,Sabharwal,Jasneet Sabharwal,(858) 761-1566 (p),jasneets@hotmail.com,1,1,False,,False,,False,,False,
"870 N Mountain Ave, Upland, CA 91786",Office,72466,9,"Sunny Hills Management Company, Inc.",Donald,Lam,Donald Lam,(626) 430-9066 (p),dlam@sunnyhillspalladium.com,1,1,False,,False,,False,,False,
"25950 Acero - Highpointe II, Mission Viejo, CA 92691",Office,49335,4,"Dolphin Partners, Inc.",Kevin,Pitts,Kevin Pitts,(949) 852-9230 X3 (p); (702) 277-5537 (m),kevinp@dolphin-partners.com,1,1,False,,False,,False,,False,
"1410 3rd St - Interchange Business Center - Bldg A, Riverside, CA 92507",Office,14720,5,"Wilson Property Services, Inc.",Michael,Wilson,Michael Wilson,(480) 874-2600 (p),mwilson@wilsonps.net,1,1,False,,False,,False,,False,
"5624 Philadelphia St - Building A, Chino, CA 91710",Office,39749,4,"Milton & MIlton Preferred Properties Inc.,",YuTu,Milton,YuTu Milton,(626) 233-9303 (p),yutumilton927@gmail.com,1,1,False,,False,,False,,False,
"24021 Alessandro Blvd, Moreno Valley, CA 92553",Office,6622,4,"Investment Concepts, Inc.",George,Albert,George Albert,(714) 283-5800 X250 (p); (714) 457-6444 (m),georgea@icicorporate.com,1,1,False,,False,,False,,False,
"23807 Aliso Creek Rd, Laguna Niguel, CA 92677",Office,26140,6,"Dunhill Partners, Inc.",Tim,Denker,Tim Denker,(214) 441-7474 X138 (p),tdenker@kobaltinvestco.com,1,1,False,,False,,False,,False,
"840 Apollo St - Cross Campus, El Segundo, CA 90245",Office,75337,4,Continental Development Corporation,Sherry,Kramer,Sherry Kramer,(310) 640-1520 (p),skramer@continentaldevelopment.com,1,1,False,,False,,False,,False,
"340 E Avenue I, Lancaster, CA 93535",Office,28600,4,Robert M Young,Robert,Young,Robert Young,(661) 665-0885 (p); (661) 742-1342 (m),robertmyounglaw@gmail.com,1,1,False,,False,,False,,False,
"1540 Bridgegate Dr - Gateway Corporate Center, Diamond Bar, CA 91765",Office,51840,5,"Ono Hawaiian BBQ, Inc",Joshua,Liang,Joshua Liang,(909) 594-3388 X168 (p); (626) 890-1019 (m),jliang_misc@yahoo.com,1,1,False,,False,,False,,False,
"43218 Business Park Dr, Temecula, CA 92590",Office,22930,6,Emmanuel Alvarez,Emmanuel,Alvarez,Emmanuel Alvarez,(818) 486-4882 (p),malvarez18@socal.rr.com,1,1,False,,False,,False,,False,
"23901 Calabasas Rd - Calabasas Business Park 2, Calabasas, CA 91302",Office,101087,4,"Adler Realty Investments, Inc.",Michael,Adler,Michael Adler,(208) 506-7170 (p); (818) 480-5503 (m),adler@adler-realty.com,1,1,False,,False,,False,,False,
"18029 Calle Ambiente - Bldg-5, Rancho Santa Fe, CA 92067",Office,29659,4,PE Management Group,Nicolas,Biancamano,Nicolas Biancamano,(858) 779-9095 (p); (858) 245-2271 (m),nbiancamano@pemginc.com,1,1,False,,False,,False,,False,
"3838 Camino del Rio N - 3838 CDRN, San Diego, CA 92108",Office,94612,5,William Dyck,William,Dyck,William Dyck,(559) 288-3925 (p),will@summafresno.com,1,1,False,,False,,False,,False,
"10350-10390 Commerce Center Dr, Rancho Cucamonga, CA 91730",Office,79738,4,MGR Real Estate,Michael,Rademaker,Michael Rademaker,(909) 579-1340 (p); (909) 230-0009 (m),mrademaker@mgrrealestate.com,1,1,False,,False,,False,,False,
"23119 Cottonwood Ave - Building C, Moreno Valley, CA 92553",Office,30656,6,"Regional Properties, Inc.",Mark,Rubin,Mark Rubin,(310) 553-1776 (p),markrubin@regionalpropertiesinc.com,1,1,False,,False,,False,,False,
"3625 Del Amo Blvd - Mariner Court, Torrance, CA 90503",Office,100030,4,"Surf Management, Inc.",Steve,Fechner,Steve Fechner,(310) 533-5900 (p),steve@surfmanagement.com,1,1,False,,False,,False,,False,
"1170 Durfee Ave, South El Monte, CA 91733",Office,15290,4,Hager Pacific Properties,Moshe,Hager,Moshe Hager,(818) 501-7411 (p),mhager@hagerpacific.com,1,1,False,,False,,False,,False,
"21450 Golden Springs Dr, Walnut, CA 91789",Office,10344,4,Pinefalls LLC,Muljono,Loekman,Muljono Loekman,(909) 594-7070 (p),luke@pralumex.com,1,1,False,,False,,False,,False,
"12900 Garden Grove Blvd - Cedarbrook Business Park - Bldg B, Garden Grove, CA 92843",Office,24468,7,The Seligman Group,Stephanie,Zimmerman,Stephanie Zimmerman,(248) 862-8000 (p),szimmerman@seligmangroup.com,1,1,False,,False,,False,,False,
"1325 N Grand Ave - Bldg A, Covina, CA 91724",Office,42790,13,"NSB Associates, Inc.",Lisa,Field,Lisa Field,(310) 550-1570 X222 (p),lfield@nsbinc.com,1,1,False,,False,,False,,False,
"19701 Hamilton Ave - The H, Torrance, CA 90502",Office,122277,5,Brookfield Properties,Joonas,Partanen,Joonas Partanen,(212) 417-7000 (p),joonas.partanen@brookfieldproperties.com,1,1,False,,False,,False,,False,
"3207 Grey Hawk Ct - Forum at Carlsbad, Carlsbad, CA 92010",Office,77666,5,"Hill Companies, LLC",Taylor,Turano,Taylor Turano,(303) 771-4004 X1002 (p); (303) 870-8565 (m),tturano@albdev.com,1,1,False,,False,,False,,False,
"20101 Hamilton Ave - Hamilton Place, Torrance, CA 90502",Office,236690,10,Omninet Capital,Neil,Kadisha,Neil Kadisha,(310) 300-4100 (p),neil@omninet.com,1,1,False,,False,,False,,False,
"1235 N Harbor Blvd, Fullerton, CA 92832",Office,30000,8,DMP Properties,Mark,Perlmutter,Mark Perlmutter,(949) 720-8166 X225 (p); (949) 370-1022 (m),mark@dmpproperties.com,1,1,False,,False,,False,,False,
"3230 E Imperial Hwy - Brea Corporate Plaza, Brea, CA 92821",Office,121092,6,David & Carol Zaslow,David,Zaslow,David Zaslow,(310) 478-4148 (p),zaslowd@bellsouth.com,1,1,False,,False,,False,,False,
"5515 E La Palma Ave, Anaheim, CA 92807",Office,155880,8,"Klein Investments Family, LP",Carolyn,Klein,Carolyn Klein,(949) 640-2226 (p),cjklein@yahoo.com,1,1,False,,False,,False,,False,
"5515 E La Palma Ave, Anaheim, CA 92807",Office,155880,8,"Klein Investments Family, LP",William,Klein,William Klein,(949) 640-2226 (p); (949) 466-9364 (m),wklein5095@aol.com,1,1,False,,False,,False,,False,
"2461-2463 W La Palma Ave - Bldg 6, Anaheim, CA 92801",Office,200000,7,Living Stream Ministry,John,Pester,John Pester,(714) 991-4681 (p),jpester@lsm.org,1,1,False,,False,,False,,False,
"27651 Lincoln Pl - Vista Canyon, Santa Clarita, CA 91387",Office,57556,39,JSB Development,James,Backer,James Backer,(661) 255-3275 X102 (p),jbacker@jsbdev.com,1,1,False,,False,,False,,False,
"16071 Mojave Dr - Bldg A, Victorville, CA 92395",Office,27342,6,SRCC QUALIFIED OPPORTUNITY ZONE BUSINESS LLC,Peter,Bauman,Peter Bauman,(949) 495-4212 (p); (949) 842-1720 (m),bauman.p@gmail.com,1,1,False,,False,,False,,False,
"800 Magnolia Ave, Corona, CA 92879",Office,23265,4,Guochang International Inc,Huihong,Zhang,Huihong Zhang,(626) 538-4606 (p),icua@yahoo.com,1,1,False,,False,,False,,False,
"2301-2305 Melrose Dr, Vista, CA 92081",Office,6280,4,Spinezone,Kamshad,Raiszadeh,Kamshad Raiszadeh,(858) 337-6909 (p),kam@spinezone.com,1,1,False,,False,,False,,False,
"9927-9931 Muirlands Blvd - Bldg. C, Irvine, CA 92618",Office,7463,4,Kna Structural Engineers Inc,Larry,Kaprielian,Larry Kaprielian,(949) 462-3200 (p),lkaprielian@knastructural.com,1,1,False,,False,,False,,False,
"23412 Moulton Pky - Lakeview Office Building, Laguna Hills, CA 92653",Office,14477,10,"Westport Properties, Inc.",Charles,Byerly,Charles Byerly,(949) 748-5959 (p),charlesb@westportproperties.net,1,1,False,,False,,False,,False,
"1901 Newport Blvd, Costa Mesa, CA 92627",Office,134471,4,"Jamison Services, Inc.",Stacy,Yu,Stacy Yu,(213) 201-1085 (p),stacyyu@jamisonservices.com,1,1,False,,False,,False,,False,
"150 Paularino Ave - Building D, Costa Mesa, CA 92626",Office,34224,4,Lincoln Property Company,Anthony,Zegers,Anthony Zegers,(949) 333-2111 (p),azegers@lpc.com,1,1,False,,False,,False,,False,
"21540-21622 Plummer St - Chatsworth Business Center, Chatsworth, CA 91311",Office,130064,6,Health Advocates LLC,Aaron,Leibovic,Aaron Leibovic,(310) 701-0428 (p),aaronl@healthadvocates.com,1,1,False,,False,,False,,False,
"27422 Portola Pky - Bldg A, Foothill Ranch, CA 92610",Office,105451,5,Global Edge Holdings and Management,Ramin,Saghian,Ramin Saghian,(310) 926-5050 (p),ramin@ramin.us,1,1,False,,False,,False,,False,
"3401 Rio Hondo Ave - Multi II Bldg, El Monte, CA 91731",Office,68230,6,Multi-Investment Associates GP,Brian,Lim,Brian Lim,(714) 397-1609 (p),brian.lim@belvproperties.com,1,1,False,,False,,False,,False,
"2173 Salk Ave - Ventana, Carlsbad, CA 92008",Office,78907,5,Brookwood Financial Partners LLC,Thomas,Brown,Thomas Brown,(978) 720-7500 (p),tbrown@brookwoodfinancial.com,1,1,False,,False,,False,,False,
"2990 S Sepulveda Blvd, Los Angeles, CA 90064",Office,22280,120,Northern Trust Corporation,Pedro,Castillo,Pedro Castillo,(312) 444-3229 (p),pedro.castillo@northerntrust.com,1,1,False,,False,,False,,False,
"40015 Sierra Hwy - Bldg B, Palmdale, CA 93550",Office,136073,4,The Abbey Management Company,Donald,Abbey,Donald Abbey,(562) 435-2100 (p),dga@theabbeyco.com,1,1,False,,False,,False,,False,
"550 Silver Spur Rd, Rancho Palos Verdes, CA 90275",Office,24997,11,Indra & Co.,Ashok,Pathi,Ashok Pathi,(310) 570-2380 (p); (818) 621-4274 (m),ash@indra.la,1,1,False,,False,,False,,False,
"184 Technology Dr - Spectrum Technology Center, Irvine, CA 92618",Office,19245,8,Olen Properties,Igor,Olenicoff,Igor Olenicoff,(949) 644-6536 (p),iolenicoff@olen.com,1,1,False,,False,,False,,False,
"24151 Ventura Blvd, Calabasas, CA 91302",Office,76496,16,Laskey Family Trust 6/14/71,Robert,Blonstein,Robert Blonstein,(818) 703-8833 (p),robert@blonstein.com,1,1,False,,False,,False,,False,
"1370 Valley Vista Dr, Diamond Bar, CA 91765",Office,87578,5,Anda Realty Capital,Andy,Carpiac,Andy Carpiac,(310) 383-3899 (p),andy@andarealty.com,1,1,False,,False,,False,,False,
"7001 Village Dr - Bldg 7, Buena Park, CA 90621",Office,55873,6,Stanton Road Capital,Timothy,Ronan,Timothy Ronan,(310) 427-3198 (p); (646) 957-6015 (m),tronan@stantonroadcapital.com,1,1,False,,False,,False,,False,
"10801 Walker St, Cypress, CA 90630",Office,108000,6,CFT NV Developments,Grace,Kang,Grace Kang,(626) 799-9898 X8233 (p),grace.kang@pandarg.com,1,1,False,,False,,False,,False,
"10801 Walker St, Cypress, CA 90630",Office,108000,6,Cherng Family Trust,Andrew,Cherng,Andrew Cherng,(626) 799-9898 (p),andrew.cherng@pandarg.com,1,1,False,,False,,False,,False,
"790 Via Lata - Centerpointe Business Park Bldg B, Colton, CA 92324",Office,12000,4,Robert L & Joyce Oltman,Robert,Oltman,Robert Oltman,(626) 405-0166 (p); (626) 440-9863 (m),gottman@pacbell.net,1,1,False,,False,,False,,False,
"500 S Anaheim Hills Rd - Anaheim Hills Medical Bldg, Anaheim, CA 92807",Office,43614,5,Ethan Christopher LLC,Mark,Hamermesh,Mark Hamermesh,(818) 986-9174 X3 (p); (818) 458-9576 (m),mhamermesh@ethanchristopher.com,1,1,False,,False,,False,,False,
"265 E 4th St - County of San Bernardino, San Bernardino, CA 92415",Office,52828,4,"The Krausz Companies, LLC",Ron,Krausz,Ron Krausz,(415) 732-5600 (p),ron@krauszco.com,1,1,False,,False,,False,,False,
"3200 E Carson St, Lakewood, CA 90712",Office,141900,4,AARP,Cate,Rooney,Cate Rooney,(202) 434-6184 (p),crooney@aarp.org,1,1,False,,False,,False,,False,
"500 E Carson Plaza Dr, Carson, CA 90746",Office,79535,5,Cal-American Real Estate Management,Jacqueline,Miller,Jacqueline Miller,(888) 208-0826 (p); (310) 863-2674 (m),jacquelinem@calamerican.com,1,1,False,,False,,False,,False,
"23465 Civic Center Way, Malibu, CA 90265",Office,18609,5,Pacific Equity Properties,Bryan,Gordon,Bryan Gordon,(310) 255-0050 X210 (p),bgordon@pacequity.com,1,1,False,,False,,False,,False,
"5855 Copley Dr - Copley Corporate Center, San Diego, CA 92111",Office,118763,5,Nuveen,Lauren,Everett,Lauren Everett,(949) 809-2657 (p),lauren.everett@nuveen.com,1,1,False,,False,,False,,False,
"17870 Castleton St - Puente Hills Business Center, City Of Industry, CA 91748",Office,110840,4,James Campbell Company LLC,Arndt,Nicklisch,Arndt Nicklisch,(212) 858-0855 (p),anicklisch1@aecp.com,1,1,False,,False,,False,,False,
"6250 El Camino Real - Tri-City Wellness Center, Carlsbad, CA 92009",Office,58000,5,Tri-City Healthcare District,Steven,Dietlin,Steven Dietlin,(760) 724-8411 (p),sdietlin@tcmc.com,1,1,False,,False,,False,,False,
"2305 Historic Decatur Rd - Liberty Station Building 902, San Diego, CA 92106",Office,107456,4,Kilroy Realty Corporation,Lea,Sandoval,Lea Sandoval,(310) 481-8400 (p),lea.sandoval@kilroyrealty.com,1,1,False,,False,,False,,False,
"9110 Irvine Center Dr - Bldg 7, Irvine, CA 92618",Office,6000,21,Julander Brown & Bollard,Richard,Brown,Richard Brown,(949) 477-2100 (p),rlb@jbblaw.com,1,1,False,,False,,False,,False,
"9431 Haven Ave - Bldg 4, Rancho Cucamonga, CA 91730",Office,20000,4,The Executive Suite at Haven,Karen,Althaus,Karen Althaus,(909) 912-1900 (p),kalthaus@execsuite.net,2,2,False,,False,,False,,False,
"5551 Katella Ave, Cypress, CA 90630",Office,83106,8,Richard Launder,Richard,Launder,Richard Launder,(949) 375-0110 (p),launderjack@gmail.com,2,2,False,,False,,False,,False,
"11600 Indian Hills Rd - GREATER VALLEY MEDICAL GROUP, Mission Hills, CA 91345",Office,59281,6,Providence,Rod,Hochman,Rod Hochman,(888) 432-5464 (p),rod.hochman@providence.org,2,2,False,,False,,False,,False,
"19126 Magnolia St - Magnolia & Garfield Center, Huntington Beach, CA 92646",Office,20000,5,"Levy Affiliated Holdings, LLC",Shaoul,Levy,Shaoul Levy,(310) 883-7900 (p); (310) 429-1000 (m),shaoul@levyaffiliated.com,2,2,False,,False,,False,,False,
"13160 Mindanao Way - Marina Business Center, Marina Del Rey, CA 90292",Office,125000,5,Hankey Capital,Don,Hankey,Don Hankey,(323) 692-4022 (p),dhankey@hankeygroup.com,2,2,False,,False,,False,,False,
"21 Rancho Camino Dr, Pomona, CA 91766",Office,38978,5,"Castleton Real Estate & Development, Inc.",Justin,Huang,Justin Huang,(626) 444-6668 (p); (626) 786-8718 (m),justinh@ykamerica.com,2,2,False,,False,,False,,False,
"18708 Readiness St - SCLA Bldg. 720, Ste. 101-102, Victorville, CA 92394",Office,31532,310,Freeman Holdings Group,Mike,Meurer,Mike Meurer,(913) 951-5600 (p),mikem@treat-america.com,2,2,False,,False,,False,,False,
"537 Queensland Cir - Bldgs 6, Corona, CA 92879",Office,3413,4,Steven S Sidney,Steven,Sidney,Steven Sidney,(310) 546-1512 (p); (310) 614-9863 (m),steven@sidneyproperties.com,2,2,False,,False,,False,,False,
"16465 Sierra Lakes Pky - Sierra San Antonio Medical Plaza, Fontana, CA 92336",Office,60000,9,"Universal Health Services, Inc.",Alan,Miller,Alan Miller,(610) 768-3300 (p),alan.miller@uhsinc.com,2,2,False,,False,,False,,False,
"12898 Towne Center Dr - Cerritos Towne Center IV, Cerritos, CA 90703",Office,80821,4,Cress Capital LLC,Ryan,Parkin,Ryan Parkin,(949) 274-8782 (p); (310) 321-4989 (m),ryan@cresscapital.com,2,2,False,,False,,False,,False,
"27051 Towne Centre Dr - Foothill Corporate Plaza II, Foothill Ranch, CA 92610",Office,104686,7,Nabeel Gareeb,Nabeel,Gareeb,Nabeel Gareeb,(636) 579-1112 (p); (949) 715-9311 (m),ngareeb@memc.com,2,2,False,,False,,False,,False,
"27042 Towne Centre Dr, Lake Forest, CA 92610",Office,83218,5,Kingsbarn Realty Capital,Jeff,Pori,Jeff Pori,(702) 454-9000 (p); (702) 501-4050 (m),jpori@kingsbarn.com,2,2,False,,False,,False,,False,
"113 Waterworks Way - Irvine Medical Arts, Irvine, CA 92618",Office,63430,4,Digestive Disease Consultants,Paul,Lee,Paul Lee,(949) 612-9090 (p),pgahng@hotmail.com,2,2,False,,False,,False,,False,
"1360 W 6th St - North Bldg, San Pedro, CA 90732",Office,37000,8,Kopple Financial Inc,Robert,Kopple,Robert Kopple,(310) 475-1444 (p),rkopple@kandklaw.com,2,2,False,,False,,False,,False,
"29899 Agoura Rd, Agoura Hills, CA 91301",Office,78590,4,"Realty Bancorp Equities, LLC",Norman,Kravetz,Norman Kravetz,(818) 251-9915 (p); (818) 489-4360 (m),nkravetz@rbellc.com,2,2,False,,False,,False,,False,
"1800 Aston Ave - Aston Point, Carlsbad, CA 92008",Office,48310,4,CheckerProp,Terence,Scheckter,Terence Scheckter,(970) 618-4967 (p),tscheckter@checkerprop.com,2,2,False,,False,,False,,False,
"16052 Beach Blvd - Huntington Executive Park, North Bldg, Huntington Beach, CA 92647",Office,28516,5,Huntington Capital Corp,Steve,Dodge,Steve Dodge,(714) 847-2531 (p),stephendodge@msn.com,2,2,False,,False,,False,,False,
"11545 W Bernardo Ct - Bernardo Regency Centre, San Diego, CA 92127",Office,48027,4,Providence Real Estate Group,Kyle,Nelson,Kyle Nelson,(858) 592-7800 (p),knelson@providencereg.com,2,2,False,,False,,False,,False,
"2947 Bradley St - Pasadena Tech Center, Pasadena, CA 91107",Office,127712,6,Eightfold Real Estate Capital,Kevin,Wodicka,Kevin Wodicka,(305) 503-4049 (p); (305) 588-8316 (m),kwodicka@eightfoldcapital.com,2,2,False,,False,,False,,False,
"2947 Bradley St - Pasadena Tech Center, Pasadena, CA 91107",Office,127712,6,Graymark Capital,Brian,Hecktman,Brian Hecktman,(415) 310-7717 (p),bhecktman@graymarkcapital.com,2,2,False,,False,,False,,False,
"801 Corporate Center Dr - University Corporate Center, Pomona, CA 91768",Office,107672,5,First California Investment,Peter,Ching,Peter Ching,(213) 388-5400 (p),firstinvestments.peter@gmail.com,2,2,False,,False,,False,,False,
"1299 Columbia Ave - Hunter Park, Riverside, CA 92507",Office,9000,4,"Hunsaker Management, Inc.",R.,Brian Hunsaker,R. Brian Hunsaker,(949) 863-1390 X212 (p); (949) 697-2440 (m),bhunsaker@hundevco.com,2,2,False,,False,,False,,False,
"550 Continental Blvd, El Segundo, CA 90245",Office,97445,4,"Legend Real Estate Management, Inc",Leon,Neman,Leon Neman,(213) 765-0100 (p),leon@neman.com,2,2,False,,False,,False,,False,
"100 Corporate Pointe - 100 Corporate Pointe, Culver City, CA 90230",Office,111421,4,Bantry Holdings,Chris,Ewing,Chris Ewing,(626) 441-9100 (p); (626) 221-9100 (m),chris@bantryholdings.com,2,2,False,,False,,False,,False,
"1821 E Dyer Rd - Irvine Corporate Center, Santa Ana, CA 92705",Office,126251,6,MX3 Ventures LLC,Sebastian,Moshayedi,Sebastian Moshayedi,(949) 631-6276 (p),sebastian@mx3ventures.com,2,2,False,,False,,False,,False,
"1821 E Dyer Rd - Irvine Corporate Center, Santa Ana, CA 92705",Office,126251,6,"MSM Global Ventures, LLC",Mark,Moshayedi,Mark Moshayedi,(949) 335-7476 (p); (949) 350-4019 (m),mark@msmglobal.com,2,2,False,,False,,False,,False,
"2350 Empire Ave, Burbank, CA 91504",Office,102076,4,Prospect Ridge,Brahm,Cramer,Brahm Cramer,(212) 655-7100 (p),brahm.cramer@prospectridge.com,2,2,False,,False,,False,,False,
"1525 Faraday Ave - Emerald Lake Corporate Centre, Carlsbad, CA 92008",Office,83915,8,Newport National Corporation,Scott,Brusseau,Scott Brusseau,(760) 607-4282 X102 (p),sbrusseau@newportnational.biz,2,2,False,,False,,False,,False,
"15345 Fairfield Ranch Rd - Bldg 4, Chino Hills, CA 91709",Office,34648,10,Rivendell Land Company,William,Griffith,William Griffith,(949) 496-1316 (p); (714) 974-2119 (m),wgriffith3@gmail.com,2,2,False,,False,,False,,False,
"6333 Greenwich Dr, San Diego, CA 92122",Office,65000,7,The Regents of the University of California,Janet,Napolitano,Janet Napolitano,(510) 987-9200 (p),president@ucop.edu,2,2,False,,False,,False,,False,
"2386 Faraday Ave - One Carlsbad, Carlsbad, CA 92008",Office,39373,4,"Coseo Properties, Inc",Calvin,Coseo,Calvin Coseo,(858) 487-7100 X105 (p),cal@coseoenterprises.com,2,2,False,,False,,False,,False,
"5740 Fleet St - The Quad, Carlsbad, CA 92008",Office,42000,5,Regent Properties,Eric,Fleiss,Eric Fleiss,(310) 806-9800 (p),efleiss@regentproperties.com,2,2,False,,False,,False,,False,
"6100 Innovation Way - Bldg J, Lots 24-28, Phase I, Carlsbad, CA 92009",Office,3474,20,Swift Kick Martial Arts,Brian,Cowell,Brian Cowell,(858) 385-1600 (p); (760) 715-7503 (m),info@swiftkickma.com,2,2,False,,False,,False,,False,
"1224 E Katella Ave - Merchants Centre, Orange, CA 92867",Office,26254,4,Allen & Annie Ko,Allen,Ko,Allen Ko,(909) 860-8295 (p); 1 (778) 997-8388 (m),allen@estatebock.com,2,2,False,,False,,False,,False,
"1561 E Orangethorpe Ave, Fullerton, CA 92831",Office,41095,7,Windell Investments,Sofia,Stieve,Sofia Stieve,(949) 223-9250 (p),sofia.stieve@windell-investments.com,2,2,False,,False,,False,,False,
"2716 Ocean Park Blvd, Santa Monica, CA 90405",Office,101440,4,"Watt Companies, Inc.",Allison,Lynch,Allison Lynch,(310) 314-5069 (p),alynch@wattcompanies.com,2,2,False,,False,,False,,False,
"924 Overland Ct, San Dimas, CA 91773",Office,98504,6,Nautilus Global Investment LLC,Kefei,Wang,Kefei Wang,(510) 717-5092 (p),wangkefei@gmail.com,2,2,False,,False,,False,,False,
"20955 Pathfinder Rd - Pathfinder Professional Building, Diamond Bar, CA 91765",Office,68715,4,"Access Property Services, Inc.",Jonathan,Feucht,Jonathan Feucht,(949) 487-1186 (p),jjf@accessps.com,2,2,False,,False,,False,,False,
"1529 E Palmdale Blvd, Palmdale, CA 93550",Office,43511,4,Leon Neman,Leon,Neman,Leon Neman,(213) 765-0100 (p),leonneman@comcast.net,2,2,False,,False,,False,,False,
"6311 Romaine St - Echelon at Television Center, Los Angeles, CA 90038",Office,238325,6,BARDAS Investment Group,Collin,Monsour,Collin Monsour,(323) 461-8815 (p),cmonsour@bardasig.com,2,2,False,,False,,False,,False,
"8885 Rio San Diego Dr - Rio Vista Bldg, San Diego, CA 92108",Office,110556,5,"MIG Real Estate, LLC",Greg,Merage,Greg Merage,(949) 474-5800 (p),gmerage@migref.com,2,2,False,,False,,False,,False,
"17744 Sky Park Cir - Skypark Business Center, Irvine, CA 92614",Office,21554,4,William Chiyang Kun,William,Kun,William Kun,(310) 918-9652 (p); (310) 918-3723 (m),wkun@yahoo.com,2,2,False,,False,,False,,False,
"1900 E 1st St, Santa Ana, CA 92705",Office,39905,5,"Easterly Government Properties, Inc.",Andrew,Pulliam,Andrew Pulliam,(202) 595-9500 (p); (202) 841-7711 (m),apulliam@easterlyreit.com,2,2,False,,False,,False,,False,
"16842 Von Karman Ave - Von Karman Tech Center, Irvine, CA 92606",Office,101161,4,Dayani Partners,H,Sean Dayani,H Sean Dayani,(323) 651-3654 (p); (310) 858-6402 (m),hdayani@dayanipartners.com,2,2,False,,False,,False,,False,
"1684 9th St, Coachella, CA 92236",Office,2398,4,Imperial Irrigation District,Patty,Casillas,Patty Casillas,(760) 339-9239 (p),casillas@iid.com,3,3,False,,False,,False,,False,
"2555 W 190th St, Torrance, CA 90504",Office,157198,9,Travelers,Michael,Elnicky,Michael Elnicky,(651) 310-7911 (p),melnicky@spt.com,3,3,False,,False,,False,,False,
"2015 W 190th St - Carver Center Torrance, Torrance, CA 90504",Office,111281,4,Sares-Regis Group,Peter,Rooney,Peter Rooney,(949) 756-5959 (p),prooney@sares-regis.com,3,3,False,,False,,False,,False,
"30440-30500 Agoura Rd, Agoura Hills, CA 91301",Office,22256,12,BendPak Inc,Donald,Henthorn,Donald Henthorn,(805) 933-9970 (p); (562) 866-7428 (m),donald.henthorn@bendpak.com,3,3,False,,False,,False,,False,
"30101 Agoura Ct, Agoura Hills, CA 91301",Office,70754,4,Isaac Alchalel,Isaac,Alchalel,Isaac Alchalel,(858) 395-5084 (p); (323) 397-9859 (m),isaac_alchalel@gmail.com,3,3,False,,False,,False,,False,
"9125 Archibald Ave, Rancho Cucamonga, CA 91730",Office,12904,8,Scheu Management,Allyn,Scheu,Allyn Scheu,(909) 982-8933 X220 (p); (909) 286-2662 (m),allyns@scheuco.com,3,3,False,,False,,False,,False,
"5130 Avenida Encinas, Carlsbad, CA 92008",Office,7988,22,Greenleaf Rent A Car,Nick,Prestininzi,Nick Prestininzi,(760) 547-2228 (p),einfo@greenleafrent.com,3,3,False,,False,,False,,False,
"607 W Avenue Q - Bldg C, Palmdale, CA 93551",Office,8400,6,Ray R. Hashman,Ray,Hashman,Ray Hashman,(661) 310-8886 (p),rayhashman@yahoo.com,3,3,False,,False,,False,,False,
"28490 Avenue Stanford, Santa Clarita, CA 91355",Office,76833,4,Vallarta Supermarkets Inc.,Karen,Saitta,Karen Saitta,(818) 898-0088 X1321 (p); (818) 491-6420 (m),karen.saitta@vallartasupermarkets.com,3,3,False,,False,,False,,False,
"777 S Aviation Blvd - 777 Aviation, El Segundo, CA 90245",Office,359348,12,"Lionstone Partners, LLC",Aaron,Russell,Aaron Russell,(713) 533-5820 (p); (515) 988-8224 (m),arussell@lionstoneinvestments.com,3,3,False,,False,,False,,False,
"16470 Bake Pky - Bldg 33, Irvine, CA 92618",Office,4960,17,Red Rock Realty Investments,John,Chen,John Chen,(949) 954-0108 (p); (949) 354-8989 (m),john.chen@redrockri.com,3,3,False,,False,,False,,False,
"9951 Banana Ave, Fontana, CA 92335",Office,16860,9,Knight Transportation,David,Jackson,David Jackson,(602) 269-2000 (p),david@knighttrans.com,3,3,False,,False,,False,,False,
"19582 Beach Blvd, Huntington Beach, CA 92648",Office,53000,4,Hoag,Robert,Braithwaite,Robert Braithwaite,(949) 764-4624 (p),rbraithwaite@hoaghospital.org,3,3,False,,False,,False,,False,
"14180 Beach Blvd, Westminster, CA 92683",Office,27749,5,GJ Property Services Inc.,Don,Johnson,Don Johnson,(562) 370-1120 X123 (p); (562) 212-1151 (m),donj@gjpropertyservices.com,3,3,False,,False,,False,,False,
"16340 W Bernardo Dr - Building A, San Diego, CA 92127",Office,94794,4,Drawbridge Realty,Mark,Whiting,Mark Whiting,(415) 391-8300 X4410 (p),mwhiting@drawbridgerealty.com,3,3,False,,False,,False,,False,
"16456 Bernardo Center Dr, San Diego, CA 92128",Office,11477,4,TalentZök,Travis,Medley,Travis Medley,(858) 487-0507 (p),info@talentzok.com,3,3,False,,False,,False,,False,
"16935 W Bernardo Dr - Rancho Bernardo Courtyard, San Diego, CA 92127",Office,78861,5,Alan Yaghdjian,Alan,Yaghdjian,Alan Yaghdjian,(858) 674-9700 (p),alanyag@pacbell.net,3,3,False,,False,,False,,False,
"35100 Bob Hope Dr, Rancho Mirage, CA 92270",Office,24383,4,H.N. & Frances C. Berger Foundation,Jennifer,Brock,Jennifer Brock,(760) 341-5293 X221 (p); (760) 900-0411 (m),jennifer@hnberger.org,3,3,False,,False,,False,,False,
"1440 Bridgegate Dr - Bridgegate Plaza, Diamond Bar, CA 91765",Office,409249,4,Niagara Bottling,Andrew,Peykoff,Andrew Peykoff,(909) 230-5000 (p),apeykoff@niagarawater.com,3,3,False,,False,,False,,False,
"6023 Bristol Pky - Park Place Bldg 4, Culver City, CA 90230",Office,8768,5,Xander Bicycle Corporation,Ely,Khakshouri,Ely Khakshouri,(310) 622-2777 (p),ekhakshouri@gmail.com,3,3,False,,False,,False,,False,
"17390 Brookhurst St - Fountain Valley City Centre 3, Fountain Valley, CA 92708",Office,103406,4,MemorialCare,Rick,Graniere,Rick Graniere,(714) 377-2900 (p),rgraniere@memorialcare.org,3,3,False,,False,,False,,False,
"43398 Business Park Dr - Temecula Office Centre, Temecula, CA 92590",Office,6434,4,New Venture Escrow,Casey,LeBlanc,Casey LeBlanc,(619) 327-2201 (p),casey@newventureescrow.com,3,3,False,,False,,False,,False,
"38625 Calistoga Dr - Calistoga Summit, Murrieta, CA 92563",Office,15309,5,"BPM Investments, LLC",Benjamin,Shaffer,Benjamin Shaffer,(949) 349-7000 (p); (949) 683-6316 (m),ben@massoninvestments.com,3,3,False,,False,,False,,False,
"1311 Calle Batido - Talega Business Park, San Clemente, CA 92673",Office,92893,8,Calvary Chapel San Juan Capistrano,John,Randall,John Randall,(949) 443-2572 (p),office@calvarysouthoc.com,3,3,False,,False,,False,,False,
"1950 Camino Vida Roble - fu-sion, Carlsbad, CA 92008",Office,121541,7,"RAF Pacifica Group, Inc.",Adam,Robinson,Adam Robinson,(858) 314-3116 (p),adam@rafpg.com,3,3,False,,False,,False,,False,
"10737 Camino Ruiz, San Diego, CA 92126",Office,28000,4,Mesa Centers,Brett,Feuerstein,Brett Feuerstein,(858) 271-4682 (p),brett.f@mesacenters.com,3,3,False,,False,,False,,False,
"2737 Campus Dr - Bldg 6, Irvine, CA 92612",Office,14000,8,Garden Communities California,Stuart,Posnock,Stuart Posnock,(858) 558-9573 (p),stuartp@gardencommunitiesca.com,3,3,False,,False,,False,,False,
"34551 Casitas Pl, Dana Point, CA 92629",Office,1668,23,County Of Orange,Thomas,Miller,Thomas Miller,(855) 886-5400 (p),thomas.miller@ocgov.com,3,3,False,,False,,False,,False,
"3341-3363 Cerritos Ave - Bldg 6, Los Alamitos, CA 90720",Office,11314,8,The Warmington Group Of Companies,Dave,Clark,Dave Clark,(714) 557-5511 (p); (714) 434-4411 (m),david.clark@warmingtongroup.com,3,3,False,,False,,False,,False,
"400 Citadel Dr - Bldg F, Commerce, CA 90040",Office,42000,12,Craig Realty Group,Steven,Craig,Steven Craig,(949) 224-4100 (p); (949) 224-4115 (m),steve@craigrealtygroup.com,3,3,False,,False,,False,,False,
"14343 Civic Dr - City Hall Offices, Victorville, CA 92392",Office,59077,7,City of Victorville,Planning,Department,Planning Department,(760) 955-5000 (p),pdepartment@victorvilleca.gov,3,3,False,,False,,False,,False,
"10500 Civic Center Dr, Rancho Cucamonga, CA 91730",Office,49233,5,City of Rancho Cucamonga,Valerie,Victorino,Valerie Victorino,(909) 477-2700 (p),valerie.victorino@cityofrc.us,3,3,False,,False,,False,,False,
"2401 Colorado Ave - Building A, Santa Monica, CA 90404",Office,195594,7,"BXP, Inc.",Thomas,O'Connor,Thomas O'Connor,(617) 236-3300 (p),toconnor@bostonproperties.com,3,3,False,,False,,False,,False,
"28368 Constellation Rd - C4/390, Valencia, CA 91355",Office,4574,20,Ice Recovery & Wellness,Troy,Yudin,Troy Yudin,(661) 904-3717 (p); (661) 313-1407 (m),tyudin17@hotmail.com,3,3,False,,False,,False,,False,
"9401 Corbin Ave, Northridge, CA 91324",Office,120500,5,Oakfield Realty Partners LLC,Andy,Carpiac,Andy Carpiac,(310) 820-0570 (p),acarpiac@oakfieldrealty.com,3,3,False,,False,,False,,False,
"901 Corporate Center Dr, Pomona, CA 91768",Office,96365,9,Korda Group,Robert,Korda,Robert Korda,(310) 842-4600 (p),korda.bob@gmail.com,3,3,False,,False,,False,,False,
"400 W Covina Blvd, San Dimas, CA 91773",Office,148896,11,Majestic Realty Co.,Edward,P. Roski,Edward P. Roski,(562) 692-9581 (p); (562) 948-4366 (m),eroski@majesticrealty.com,3,3,False,,False,,False,,False,
"25200-25202 Crenshaw Blvd - Airport Office Plaza, Torrance, CA 90505",Office,11000,449,Medical Asset Management,Jeffrey,Cunningham,Jeffrey Cunningham,(310) 517-4860 (p); (310) 779-3807 (m),jeffc@medicalasset.com,3,3,False,,False,,False,,False,
"724-730 N Diamond Bar Blvd, Diamond Bar, CA 91765",Office,5673,6,"V Holdings, Inc.",Bin,Li,Bin Li,(626) 202-6653 (p),bli@libinlaw.com,3,3,False,,False,,False,,False,
"4910 Directors Pl - Pacific Medical Plaza, San Diego, CA 92121",Office,50925,4,"The Ron Kaufman Companies, LLC",Ronald,Kaufman,Ronald Kaufman,(415) 982-5702 (p),rkaufman@ronkaufmancompanies.com,3,3,False,,False,,False,,False,
"2800 Donald Douglas Loop N, Santa Monica, CA 90405",Office,117000,28,Atlantic Aviation,Gregory,Wain,Gregory Wain,(310) 396-6770 (p),gregory.wain@atlanticaviation.com,3,3,False,,False,,False,,False,
"1 Dole Dr - One Dole Drive, Westlake Village, CA 91362",Office,178357,10,Conrad N. Hilton Foundation,Steven,Hilton,Steven Hilton,(818) 851-3700 (p),steven@hiltonfoundation.org,3,3,False,,False,,False,,False,
"3715 Doolittle Dr, Redondo Beach, CA 90278",Office,126336,6,"CMI Management, Inc.",Eric,Guefen,Eric Guefen,(310) 859-0000 X109 (p),woblob@yahoo.com,3,3,False,,False,,False,,False,
"3701 Doolittle Dr - Redondo Beach Business Court, Redondo Beach, CA 90278",Office,124400,5,Miramar Capital,Paul,Fuhrman,Paul Fuhrman,(424) 581-6001 (p),pfuhrman@miramarcapital.com,3,3,False,,False,,False,,False,
"445 N Douglas St - LA4, El Segundo, CA 90245",Office,196767,11,Equinix,Jon,Lin,Jon Lin,(650) 598-6000 (p); (703) 623-6086 (m),jlin@equinix.com,3,3,False,,False,,False,,False,
"1221 E Dyer Rd - Bldg 5, Santa Ana, CA 92705",Office,75180,4,Greenlaw Partners,Wilbur,Smith,Wilbur Smith,(949) 331-1300 (p),wil@greenlawpartners.com,3,3,False,,False,,False,,False,
"52301 Enterprise Way - Anthony Vineyards, Coachella, CA 92236",Office,1700,4,"Anthony Vineyards, Inc.",Paul,Loeffel,Paul Loeffel,(661) 858-6211 (p),ploeffel@anthonyvineyards.com,4,4,False,,False,,False,,False,
"26250 Enterprise Way, Lake Forest, CA 92630",Office,76978,4,Western Realco,Jeremy,Mape,Jeremy Mape,(949) 720-3787 X3 (p); (949) 375-6854 (m),jmape@westernrealco.com,4,4,False,,False,,False,,False,
"23401 El Toro Rd, Lake Forest, CA 92630",Office,8362,13646,Lincoln Financial,Dennis,Glass,Dennis Glass,(484) 583-1400 (p),dennis.glass@lfg.com,4,4,False,,False,,False,,False,
"8403 Fallbrook Ave, West Hills, CA 91304",Office,38795,5,"Kennedy Wilson, Inc.",William,McMorrow,William McMorrow,(310) 887-6400 (p),wmcmorrow@kennedywilson.com,4,4,False,,False,,False,,False,
"8501 Fallbrook Ave - Corporate Pointe At West Hills, West Hills, CA 91304",Office,164225,6,"Kennedy Wilson, Inc.",David,Jamal,David Jamal,(310) 887-6400 (p); (914) 980-7479 (m),djamal@kennedywilson.com,4,4,False,,False,,False,,False,
"500 S Figueroa St - Plaza Bldg, Los Angeles, CA 90071",Office,65633,4,CommonWealth Partners,John,Bendetti,John Bendetti,(213) 629-9333 (p); (213) 220-4448 (m),jbendetti@cwp-ms.com,4,4,False,,False,,False,,False,
"14351 Firestone Blvd, La Mirada, CA 90638",Office,28201,4,"IQAir North America, Inc",Glory,Dolphin,Glory Dolphin,(562) 903-7600 (p),gdolphin@iqair.com,4,4,False,,False,,False,,False,
"12385 First American Way, Poway, CA 92064",Office,79000,5,General Atomics,Neal,Blue,Neal Blue,(858) 455-3000 (p),james.blue@ga.com,4,4,False,,False,,False,,False,
"1401 Flower St, Glendale, CA 91201",Office,30000,5,The Walt Disney Company,Jack,Carver,Jack Carver,(818) 560-1000 X5102 (p),jack.carver@disney.com,4,4,False,,False,,False,,False,
"850 E Foothill Blvd, Rialto, CA 92376",Office,107000,9,"GERALD W BEARD REALTY, INC.",Scott,Beard,Scott Beard,(909) 875-2210 X106 (p); (909) 578-6780 (m),scottcbeard@gwbri.com,4,4,False,,False,,False,,False,
"1175 W Foothill Blvd, Rialto, CA 92376",Office,36179,4,The Wonderful Company,Stewart,Resnick,Stewart Resnick,(310) 966-5700 (p),stewart.resnick@wonderful.com,4,4,False,,False,,False,,False,
"10776 Fremont St, Yucaipa, CA 92399",Office,28598,11,Trinity Youth Services,John,Neiuber,John Neiuber,(760) 247-9840 (p),jneiuber@trinityys.org,4,4,False,,False,,False,,False,
"10243 Genetic Center Dr - Sorrento Rim Corporate Center, San Diego, CA 92121",Office,102875,6,LaSalle Investment Management,Derek,Lopez,Derek Lopez,(312) 915-2900 (p),dlopez@gemrc.com,4,4,False,,False,,False,,False,
"5565 Grossmont Center Dr - Bldg 1, La Mesa, CA 91942",Office,31034,4,Cush Enterprises,Stephen,Cushman,Stephen Cushman,(619) 549-2874 (p); (702) 927-1681 (m),scushman@cushnet.net,4,4,False,,False,,False,,False,
"835 N Hacienda Blvd, La Puente, CA 91744",Office,2500,12,Haeri LLC,Dong,Rok Oh,Dong Rok Oh,(213) 383-7224 (p),ohdongrok@hotmail.com,4,4,False,,False,,False,,False,
"27995 Highland Ave, Highland, CA 92346",Office,68500,12,San Manuel Band of Mission Indians,James,Ramos,James Ramos,(909) 864-8933 (p),jramos@sanmanuel-nsn.gov,4,4,False,,False,,False,,False,
"1627 E Holt Blvd - County of San Bernardino Office Bldg, Ontario, CA 91761",Office,33000,6,Esri,Dan,Primavera,Dan Primavera,(909) 793-2853 X2373 (p),dprimavera@esri.com,4,4,False,,False,,False,,False,
"10769 Hole Ave - River Pointe, Riverside, CA 92505",Office,59731,4,Inland Empire Health Plan,Jack,Mansour,Jack Mansour,(909) 890-2000 (p); (323) 823-0100 (m),jack.mansour@iehp.org,4,4,False,,False,,False,,False,
"13440 Imperial Hwy, Santa Fe Springs, CA 90670",Office,21378,4,Robert Roepsch,Robert,Roepsch,Robert Roepsch,(515) 289-0118 (p),eroepsch@aol.com,4,4,False,,False,,False,,False,
"2824 Hyans St, Los Angeles, CA 90026",Office,4396,17,"Occidental Entertainment Group Holdings, Inc.",Albert,Sweet,Albert Sweet,(323) 464-0055 (p),sweet@occidentalentertainment.com,4,4,False,,False,,False,,False,
"3151 E Imperial Hwy, Brea, CA 92821",Office,115583,5,Colyear Development Corporation,Richard,Colyear,Richard Colyear,(626) 579-0521 X104 (p),colyear@colyeardevelopment.com,4,4,False,,False,,False,,False,
"5455 A Industrial Pky, San Bernardino, CA 92407",Office,3276,5,"Burrtec Waste Industries, Inc.",Cole,Burr,Cole Burr,(909) 429-4200 (p),barstowcs@burrtec.com,4,4,False,,False,,False,,False,
"20371 Irvine Ave - The Jetty, Newport Beach, CA 92660",Office,36673,4,Circle Vision,Laura,Manuel,Laura Manuel,(714) 630-0299 (p),laura@circlevision.com,4,4,False,,False,,False,,False,
"2001 Iowa Ave, Riverside, CA 92507",Office,41409,4,Saban Real Estate LLC,Haim,Saban,Haim Saban,(310) 557-5100 (p),haim@saban.com,4,4,False,,False,,False,,False,
"4781 Irwindale Ave, Irwindale, CA 91706",Office,121827,9,"Charter Communications, Inc.",Kathy,Carrington,Kathy Carrington,(314) 965-0555 (p),kcarrington@chartercom.com,4,4,False,,False,,False,,False,
"26395 Jefferson Ave, Murrieta, CA 92562",Office,6830,8,Frome Investments,Walter,Frome,Walter Frome,(714) 641-1130 (p),wfrome@fromeinc.com,4,4,False,,False,,False,,False,
"10559 Jefferson Blvd, Culver City, CA 90232",Office,12626,11,"eOffices, Inc",Harvey,Lind,Harvey Lind,(310) 566-7001 (p); (310) 717-0091 (m),hlind@eoffices.com,4,4,False,,False,,False,,False,
"10549 Jefferson Blvd, Culver City, CA 90232",Office,11520,11,"eOffices, Inc",Harvey,Lind,Harvey Lind,(310) 566-7000 (p),harveylind@me.com,4,4,False,,False,,False,,False,
"3016 Kansas Ave - Building 1, Riverside, CA 92507",Office,10740,18,Ima Family Trust,Kenji,Ima,Kenji Ima,(619) 228-9595 (p),ima99494@att.net,4,4,False,,False,,False,,False,
"16071 Kasota Rd, Apple Valley, CA 92307",Office,25332,4,St Mary Medical Center,Edward,Wong,Edward Wong,(760) 242-2311 (p),ewong@ii4change.com,4,4,False,,False,,False,,False,
"3320 E La Palma Ave, Anaheim, CA 92806",Office,109787,6,"Dominion Holdings, Inc.",Joel,Landau,Joel Landau,(310) 664-7140 (p),ra@dominionllc.com,4,4,False,,False,,False,,False,
"1265 Laurel Tree Ln - 24 Hour Fitness, Carlsbad, CA 92011",Office,85000,8,"Pacific Development Partners, LLC",Ronald,Recht,Ronald Recht,(310) 393-4141 X104 (p); (310) 994-8102 (m),rar@pdpllc.net,4,4,False,,False,,False,,False,
"10931 Lawson Ave, Adelanto, CA 92301",Office,6877,4,The Foursquare Church,Randy,Remington,Randy Remington,(213) 989-4234 (p),rremington@foursquare.org,4,4,False,,False,,False,,False,
"3525 Lomita Blvd - South Torrance Business Center, Torrance, CA 90505",Office,20000,9,W.G. Symington Co.,Bill,Symington,Bill Symington,(310) 326-0801 (p); (310) 210-5099 (m),symingtoncompany@gmail.com,4,4,False,,False,,False,,False,
"4450 MacArthur Blvd, Newport Beach, CA 92660",Office,21311,16,"Mark IV Capital, Inc.",Paul,Cate,Paul Cate,(949) 509-1444 (p),pcate@markiv.com,4,4,False,,False,,False,,False,
"1421 S Manhattan Ave, Fullerton, CA 92831",Office,131250,7,Albertsons,Bradley,Beckstrom,Bradley Beckstrom,(208) 395-6200 (p); (818) 914-6758 (m),brad.beckstrom@albertsons.com,4,4,False,,False,,False,,False,
"18231 W McDurmott - gen2, Irvine, CA 92614",Office,46182,5,Bixby Land Company,Martin,O'Hea,Martin O'Hea,(949) 336-7000 X217 (p),mohea@bixbyland.com,4,4,False,,False,,False,,False,
"10052 Mesa Ridge Ct - Mesa Ridge Corporate Center, San Diego, CA 92121",Office,44851,7,Microbiologics Inc,Michael,Prasch,Michael Prasch,(320) 253-7400 (p),michael.prasch@pacelabs.com,4,4,False,,False,,False,,False,
"4082 Mesa Dr, Twentynine Palms, CA 92277",Office,1838,5,Desert Land Sale,John,Melendez,John Melendez,(866) 770-1454 (p),johnm@landvesting.com,4,4,False,,False,,False,,False,
"3337 Michelson Dr, Irvine, CA 92612",Office,250000,11,PIMCO Prime Real Estate,Joshua,Stein,Joshua Stein,(212) 776-1500 (p); (332) 214-7808 (m),joshua.stein@azoa.com,4,4,False,,False,,False,,False,
"1111 E Mill St - Bldg 2, San Bernardino, CA 92408",Office,70617,4,Jian Torkan,Jian,Torkan,Jian Torkan,(323) 932-7777 (p),jian@icodevelopment.com,4,4,False,,False,,False,,False,
"16461 Mojave Dr, Victorville, CA 92395",Office,24144,4,"WS Realty, Inc.",Jayneen,Thornton,Jayneen Thornton,(760) 843-6719 (p); (626) 488-2863 (m),ca.nv.developers@gmail.com,5,5,False,,False,,False,,False,
"1154 N Mountain Ave, Upland, CA 91786",Office,18300,4,Lewis Commercial,Kerri,Brown,Kerri Brown,(909) 981-4466 (p); (909) 346-3478 (m),kbrown@mgrrealestate.com,5,5,False,,False,,False,,False,
"40355 Murrieta Hot Springs Rd, Murrieta, CA 92563",Office,3600,7,Bing Udinsky,Bing,Udinsky,Bing Udinsky,(510) 655-3253 (p),bingudinsky@gmail.com,5,5,False,,False,,False,,False,
"14511 Myford Rd, Tustin, CA 92780",Office,43562,4,New American Funding,Rick,Arvielo,Rick Arvielo,(800) 450-2010 X7301 (p),rick@nafinc.com,5,5,False,,False,,False,,False,
"13450 Nomwaket Rd - Bldg. B, Apple Valley, CA 92308",Office,13462,4,Town of Apple Valley,Orlando,Acevedo,Orlando Acevedo,(760) 240-7000 X7920 (p),oacevedo@applevalley.org,5,5,False,,False,,False,,False,
"3672-3682 Ocean Ranch Blvd, Oceanside, CA 92056",Office,13725,8,Pacific View Charter School,Sandy,Benson,Sandy Benson,(760) 757-0161 X118 (p),sbenson@pacificview.org,5,5,False,,False,,False,,False,
"3211 Olympic Blvd, Santa Monica, CA 90404",Office,10246,5,"Vista Investment Group, LLC",Jonathan,Barach,Jonathan Barach,(424) 268-4953 (p); (310) 367-8395 (m),jbarach@vistainvestmentgroup.com,5,5,False,,False,,False,,False,
"3000 W Olympic Blvd - Lantana Center, Santa Monica, CA 90404",Office,232000,5,"Skydance Productions, LLC",David,Ellison,David Ellison,(310) 314-9900 X3410 (p),dellison@davidellison.org,5,5,False,,False,,False,,False,
"4730 Ontario Mills Pky - Parkway Business Center East Bldg 4, Ontario, CA 91764",Office,10250,16,THE BATES COMPANY,Gilbert,Bates,Gilbert Bates,(626) 305-5338 X230 (p); (626) 278-3124 (m),gil@thebatescompany.com,5,5,False,,False,,False,,False,
"1303 W Optical Dr - The Atrium, Azusa, CA 91702",Office,98772,4,OneLegacy,Prasad,Garimella,Prasad Garimella,(213) 229-5600 (p),pgarimella@onelegacy.org,5,5,False,,False,,False,,False,
"4700 Ontario Mills Pky - Parkway Business Center East Bldg 3, Ontario, CA 91764",Office,6504,16,"Bowden Development, Inc.",Diane,Bowden,Diane Bowden,(626) 303-7917 (p),dbowden@bowdendevelopment.com,5,5,False,,False,,False,,False,
"2084 Otay Lakes Rd - Building A, Chula Vista, CA 91915",Office,5216,4,Kettering Rose Insurance,Robyn,Kettering,Robyn Kettering,(619) 291-7777 (p),robynk@krinsure.com,5,5,False,,False,,False,,False,
"2088 Otay Lakes Rd - Building B, Chula Vista, CA 91915",Office,5771,4,SIMNSA Health Plans,Francisco,Carrillo,Francisco Carrillo,(619) 407-4082 (p),fcarrillo@simnsa.com,5,5,False,,False,,False,,False,
"8095 Othello Ave, San Diego, CA 92111",Office,7000,4,"Sunbelt Investment Holdings, Inc.",Todd,Holzer,Todd Holzer,(858) 495-4901 (p),tholzer@sunbeltinv.com,5,5,False,,False,,False,,False,
"14732 Oxnard St, Van Nuys, CA 91411",Office,10000,5,Elbar Investments LP,Barry,Pyle,Barry Pyle,(818) 785-3207 X4 (p),bpyle@elbargroup.com,5,5,False,,False,,False,,False,
"2086 Otay Lakes Rd, Chula Vista, CA 91915",Office,8191,4,Trima,Ana,Madrigal,Ana Madrigal,(619) 719-3066 (p),trimallc@gmail.com,5,5,False,,False,,False,,False,
"690 Oxford St, Chula Vista, CA 91911",Office,77200,7,Crescent Heights,Sonny,Kahn,Sonny Kahn,(305) 374-5700 (p),skahn@crescentheights.com,5,5,False,,False,,False,,False,
"2332 Pacific Coast Hwy, El Segundo, CA 90245",Office,98910,9,The Aerospace Corporation,Steven,Isakowitz,Steven Isakowitz,(310) 336-5000 (p),sisakowitz@aero.org,5,5,False,,False,,False,,False,
"2200 E Park Pl - Continental Park, El Segundo, CA 90245",Office,120000,5,Asset Preservation Incorporated,Javier,Van De Steeg,Javier Van De Steeg,(916) 791-5991 X3531 (p),javier@apiexchange.com,5,5,False,,False,,False,,False,
"6185 Paseo del Norte - NextMed Center of Carlsbad, Carlsbad, CA 92011",Office,42295,4,Scott Leggett,Scott,Leggett,Scott Leggett,(760) 602-7872 (p); (760) 918-9878 (m),live4legacy@gmail.com,5,5,False,,False,,False,,False,
"5022 N Parkway Calabasas, Calabasas, CA 91302",Office,2426,4,Seaview Capital,Paul,Jennings,Paul Jennings,(310) 231-1000 (p),paul.jennings@teampcs.com,5,5,False,,False,,False,,False,
"681 S Parker St - Building B, Orange, CA 92868",Office,71946,12,Milan Capital Management,Claus,Dieckell,Claus Dieckell,(714) 687-0000 (p),claus@milancap.com,5,5,False,,False,,False,,False,
"10201 W Pico Blvd, Los Angeles, CA 90064",Office,40000,53,FOX Corporation,James,Murdoch,James Murdoch,(212) 852-7000 (p),james@thewaltdisneycompany.com,5,5,False,,False,,False,,False,
"1281 Pier G Way, Long Beach, CA 90802",Office,45858,97,City of Long Beach,Mary,Torres,Mary Torres,(562) 570-6846 (p),mary.torres@longbeach.gov,5,5,False,,False,,False,,False,
"24487 Prielipp Way, Wildomar, CA 92595",Office,85444,17,MG Properties,Mark,Gleiberman,Mark Gleiberman,(858) 366-6500 (p),mgleiberman@mgproperties.com,5,5,False,,False,,False,,False,
"19950 Rinaldi St - Porter Ranch Plaza, Porter Ranch, CA 91326",Office,60215,6,"Shapell Properties, Inc.",William,West,William West,(323) 655-7330 X7506 (p); (323) 336-0719 (m),bwest@shapell.com,5,5,False,,False,,False,,False,
"101 Riverview Pky - Santee Corporate Center, Santee, CA 92071",Office,76876,8,Orion Office REIT,Paul,McDowell,Paul McDowell,(212) 413-9100 (p),pmcdowell@onlreit.com,5,5,False,,False,,False,,False,
"4300 Rose Dr - St. Jude Heritage Medical Office Bld., Yorba Linda, CA 92886",Office,87800,4,PMB Real Estate Services,Stephen,King,Stephen King,(858) 794-1900 (p),admin@pmbres.com,5,5,False,,False,,False,,False,
"25104 Rye Canyon Loop - Bldg 4, Valencia, CA 91355",Office,21806,5,Intertex Companies,Dale,Donohoe,Dale Donohoe,(661) 702-2222 (p),ddonohoe@intertexcompanies.com,5,5,False,,False,,False,,False,
"17600 S Santa Fe Ave, Rancho Dominguez, CA 90221",Office,139659,8,Metropolis Partners,David,Agger,David Agger,(415) 591-0800 X11 (p),info@metromezz.com,5,5,False,,False,,False,,False,
"12278 Scripps Summit Dr, San Diego, CA 92131",Office,198880,16,Dart Interests,Christopher,Kelsey,Christopher Kelsey,(214) 615-8590 X2 (p),ckelsey@thirdpalm.com,5,5,False,,False,,False,,False,
"26491-26495 Summit Cir - Bldg 2, Santa Clarita, CA 91350",Office,4680,4,Vance Wealth,John,Vance,John Vance,(888) 775-0950 (p),john.vance@vancewealth.com,5,5,False,,False,,False,,False,
"23883 Sunnymead Blvd, Moreno Valley, CA 92553",Office,4238,17,UNIMAT Commercial,Kam,Mateen,Kam Mateen,(310) 234-8970 (p),kmateen@cannonmgt.com,5,5,False,,False,,False,,False,
"3601 W Sunflower Ave, Santa Ana, CA 92704",Office,53574,4,AltaMed,Milan,de la Rocha,Milan de la Rocha,(323) 725-8751 X2323 (p); (562) 396-4526 (m),mdelarocha@la.altamed.org,5,5,False,,False,,False,,False,
"9890 Towne Centre Dr, San Diego, CA 92121",Office,63412,10,The Irvine Company,Marc,Ley,Marc Ley,(949) 720-2000 (p),mley@irvinecompany.com,5,5,False,,False,,False,,False,
"9655 Towne Centre Dr - Towne Center Research Bldg, San Diego, CA 92121",Office,40000,5,Whitaker Investment Corporation,Ryan,Whitaker,Ryan Whitaker,(619) 238-1832 X111 (p),ryan@whitakercorp.com,5,5,False,,False,,False,,False,
"74996 US Highway 111, Indian Wells, CA 92210",Office,8115,6,"Warren Properties, Inc",Joanne,Warren,Joanne Warren,(760) 480-6211 (p),woodland@warrenproperties.com,5,5,False,,False,,False,,False,
"20601 US Highway 18, Apple Valley, CA 92307",Office,2000,28,Lakritz Family Partnership,Ophira,Lakritz,Ophira Lakritz,(714) 987-6543 (p),jucidred@hotmail.com,5,5,False,,False,,False,,False,
"27226 Via Industria, Temecula, CA 92590",Office,6912,4,Justin D Hodson,Justin,Hodson,Justin Hodson,(714) 646-4545 (p),justin@hodsonpi.com,6,6,False,,False,,False,,False,
"27274 Via Industria - I, Temecula, CA 92590",Office,3312,4,Manyuan Gao,Manyuan,Gao,Manyuan Gao,(818) 597-9768 (p); (818) 500-5579 (m),dfgrr@ca.ca,6,6,False,,False,,False,,False,
"505 S Vulcan Ave - Encinitas Civic Center, Encinitas, CA 92024",Office,48294,5,City of Encinitas,Bill,Wilson,Bill Wilson,(760) 633-2846 (p),bwilson@cityofencinitas.org,6,6,False,,False,,False,,False,
"191 N Vineyard Ave, Ontario, CA 91764",Office,16460,4,The Fulcrum Group,Allen,Guirguis,Allen Guirguis,(909) 949-2528 (p),aguirguis@thefulcrumgroup.org,6,6,False,,False,,False,,False,
"444 Washington Blvd, Marina Del Rey, CA 90292",Office,4600,24,County of Los Angeles,Jesus,Cajulis,Jesus Cajulis,(213) 974-3123 (p),jcajul@assessor.lacounty.gov,6,6,False,,False,,False,,False,
"22010 Wilmington Ave - Watson Corporate Office, Carson, CA 90745",Office,25829,4,Watson Land Company,Sarah,Sabet,Sarah Sabet,(310) 952-6408 (p),ssabet@watsonlandcompany.com,6,6,False,,False,,False,,False,
"5415 Wilson St, Jurupa Valley, CA 92509",Office,23758,14,CRST International,John,Smith,John Smith,(319) 396-4400 (p),jsmith@crst.com,6,6,False,,False,,False,,False,
"208-214 Yacht Club Way, Redondo Beach, CA 90277",Office,14580,38,City Of Redondo Beach,Bill,Brand,Bill Brand,(310) 372-1171 (p),bill.brand@redondo.org,6,6,False,,False,,False,,False,
"73510 Fred Waring Dr - City of Palm Desert, Palm Desert, CA 92260",Office,41334,58,City of Palm Desert,Robin,Mc Cormick,Robin Mc Cormick,(760) 346-0611 (p),rmccormick@cityofpalmdesert.org,6,6,False,,False,,False,,False,
"333 S La Cienega Blvd - The Fairbanks Center for Motion Picture Study, Beverly Hills, CA 90211",Office,30000,9,Academy of Motion Picture Arts and Sciences,Andrew,Horn,Andrew Horn,(310) 247-3000 X119 (p),ahorn@oscars.org,6,6,False,,False,,False,,False,
"5951 Hollywood Blvd, Los Angeles, CA 90028",Office,33346,14,Kenneth Mackenzie,Kenneth,Mackenzie,Kenneth Mackenzie,(323) 481-5988 (p),florentinegardens@yahoo.com,6,6,False,,False,,False,,False,
`;

// Parse CSV function
function parseCSV(csvText) {
  const lines = csvText.trim().split('\n');
  const headers = lines[0].split(',').map(h => h.trim().replace(/"/g, ''));
  const contacts = [];

  for (let i = 1; i < lines.length; i++) {
    const line = lines[i];
    if (!line.trim()) continue;

    // Handle CSV parsing with quoted fields
    const values = [];
    let currentValue = '';
    let inQuotes = false;

    for (let j = 0; j < line.length; j++) {
      const char = line[j];

      if (char === '"') {
        inQuotes = !inQuotes;
      } else if (char === ',' && !inQuotes) {
        values.push(currentValue.trim());
        currentValue = '';
      } else {
        currentValue += char;
      }
    }
    values.push(currentValue.trim()); // Add the last value

    const contact = {};
    headers.forEach((header, index) => {
      let value = values[index] || '';
      // Clean up the value
      value = value.replace(/^"|"$/g, '').trim();

      // Convert boolean strings
      if (value.toLowerCase() === 'false') value = false;
      if (value.toLowerCase() === 'true') value = true;

      // Convert numbers
      if (header === 'batch_number' || header === 'batch_day' || header === 'building_size_sqft' || header === 'lot_size_acres') {
        value = value ? parseInt(value) : 0;
      }

      contact[header] = value;
    });

    contacts.push(contact);
  }

  return contacts;
}

// Parse the CSV and return as n8n items
const contacts = parseCSV(csvData);
return contacts.map(contact => ({ json: contact }));