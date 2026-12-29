// water-phase.js
// AnyWidget: pressure-temperature phase diagrams of water and CO2, one at a
// time behind two tabs. Each shows the sublimation, melting, and
// vaporization lines, the triple and critical points, the supercritical
// region, and 1 atm. Water: drag a state point anywhere; the readouts give its phase, the
// boiling and melting points at its pressure, and a Clausius-Clapeyron
// estimate of the boiling point with an adjustable enthalpy of vaporization,
// drawn as a dashed line against the measured vaporization line. CO2: move a
// point down a storage geotherm (15 C at the surface, 25 C per km,
// hydrostatic pressure); the readouts give its phase and its density against
// the ideal gas. Static widget (redraws on input).
//
// Data: vaporization lines and the geotherm densities from the NIST Chemistry
// WebBook (SRD 69), the same tables as scripts/figures/nist/. Water melting
// and sublimation lines from IAPWS R14-08(2011); CO2 melting and sublimation
// lines from Span and Wagner, J. Phys. Chem. Ref. Data 25, 1509 (1996).
//
//   :::{anywidget} ../../widgets/water-phase.js
//   :::

const R = 8.314462618;
// NIST rows. WATER_SAT: T (K), P (MPa), h_l, h_v (kJ/kg). CO2_SAT: T (K), P (MPa).
// GEOTHERM: depth (m), T (K), P (MPa), density (kg/m3).
const WATER_SAT = [[274.15, 0.000657086, 4.18, 2502.73],[276.15, 0.000758081, 12.6, 2506.4],[278.15, 0.000872575, 21.02, 2510.06],[280.15, 0.00100209, 29.43, 2513.72],[282.15, 0.00114829, 37.82, 2517.38],[284.15, 0.00131297, 46.22, 2521.04],[286.15, 0.0014981, 54.6, 2524.69],[288.15, 0.00170579, 62.98, 2528.33],[290.15, 0.00193836, 71.36, 2531.98],[292.15, 0.00219827, 79.73, 2535.62],[294.15, 0.00248822, 88.1, 2539.25],[296.15, 0.00281107, 96.46, 2542.88],[298.15, 0.00316993, 104.83, 2546.51],[300.15, 0.00356811, 113.19, 2550.13],[302.15, 0.00400918, 121.55, 2553.74],[304.15, 0.00449693, 129.91, 2557.35],[306.15, 0.00503543, 138.27, 2560.95],[308.15, 0.00562902, 146.63, 2564.55],[310.15, 0.00628229, 154.99, 2568.14],[312.15, 0.00700016, 163.35, 2571.72],[314.15, 0.00778784, 171.71, 2575.3],[316.15, 0.00865083, 180.07, 2578.87],[318.15, 0.009595, 188.44, 2582.43],[320.15, 0.0106265, 196.8, 2585.98],[322.15, 0.0117519, 205.16, 2589.52],[324.15, 0.0129781, 213.52, 2593.05],[326.15, 0.0143123, 221.89, 2596.58],[328.15, 0.0157621, 230.26, 2600.09],[330.15, 0.0173356, 238.62, 2603.6],[332.15, 0.0190413, 247.0, 2607.09],[334.15, 0.0208879, 255.37, 2610.57],[336.15, 0.0228848, 263.74, 2614.05],[338.15, 0.0250416, 272.12, 2617.5],[340.15, 0.0273685, 280.49, 2620.95],[342.15, 0.029876, 288.87, 2624.38],[344.15, 0.0325752, 297.26, 2627.8],[346.15, 0.0354777, 305.64, 2631.21],[348.15, 0.0385954, 314.03, 2634.6],[350.15, 0.0419408, 322.42, 2637.98],[352.15, 0.045527, 330.81, 2641.34],[354.15, 0.0493673, 339.21, 2644.69],[356.15, 0.0534758, 347.61, 2648.02],[358.15, 0.057867, 356.01, 2651.33],[360.15, 0.0625559, 364.42, 2654.62],[362.15, 0.0675581, 372.83, 2657.9],[364.15, 0.0728898, 381.25, 2661.16],[366.15, 0.0785675, 389.67, 2664.4],[368.15, 0.0846085, 398.09, 2667.61],[370.15, 0.0910304, 406.52, 2670.81],[372.15, 0.0978517, 414.95, 2673.99],[374.15, 0.105091, 423.38, 2677.14],[376.15, 0.112768, 431.83, 2680.28],[378.15, 0.120903, 440.27, 2683.39],[380.15, 0.129516, 448.73, 2686.48],[382.15, 0.138628, 457.18, 2689.54],[384.15, 0.148262, 465.65, 2692.58],[386.15, 0.158439, 474.12, 2695.59],[388.15, 0.169182, 482.59, 2698.58],[390.15, 0.180516, 491.08, 2701.54],[392.15, 0.192463, 499.56, 2704.47],[394.15, 0.205049, 508.06, 2707.37],[396.15, 0.218299, 516.56, 2710.25],[398.15, 0.232238, 525.07, 2713.1],[400.15, 0.246894, 533.59, 2715.91],[402.15, 0.262293, 542.12, 2718.7],[404.15, 0.278463, 550.65, 2721.45],[406.15, 0.295432, 559.19, 2724.18],[408.15, 0.313229, 567.75, 2726.87],[410.15, 0.331884, 576.3, 2729.52],[412.15, 0.351426, 584.87, 2732.14],[414.15, 0.371886, 593.45, 2734.73],[416.15, 0.393295, 602.04, 2737.28],[418.15, 0.415685, 610.64, 2739.8],[420.15, 0.439088, 619.25, 2742.28],[422.15, 0.463537, 627.87, 2744.72],[424.15, 0.489066, 636.5, 2747.12],[426.15, 0.515709, 645.14, 2749.49],[428.15, 0.5435, 653.79, 2751.81],[430.15, 0.572475, 662.45, 2754.09],[432.15, 0.602669, 671.13, 2756.34],[434.15, 0.634119, 679.82, 2758.54],[436.15, 0.666862, 688.52, 2760.69],[438.15, 0.700934, 697.24, 2762.81],[440.15, 0.736375, 705.97, 2764.88],[442.15, 0.773223, 714.71, 2766.91],[444.15, 0.811517, 723.46, 2768.89],[446.15, 0.851297, 732.24, 2770.82],[448.15, 0.892602, 741.02, 2772.71],[450.15, 0.935474, 749.82, 2774.55],[452.15, 0.979954, 758.64, 2776.34],[454.15, 1.02608, 767.47, 2778.08],[456.15, 1.07391, 776.32, 2779.77],[458.15, 1.12346, 785.19, 2781.41],[460.15, 1.1748, 794.07, 2783.0],[462.15, 1.22796, 802.97, 2784.54],[464.15, 1.28299, 811.89, 2786.02],[466.15, 1.33992, 820.83, 2787.45],[468.15, 1.39882, 829.79, 2788.82],[470.15, 1.45972, 838.77, 2790.14],[472.15, 1.52267, 847.76, 2791.4],[474.15, 1.58772, 856.78, 2792.6],[476.15, 1.65491, 865.82, 2793.74],[478.15, 1.7243, 874.88, 2794.83],[480.15, 1.79592, 883.97, 2795.85],[482.15, 1.86984, 893.07, 2796.81],[484.15, 1.9461, 902.2, 2797.71],[486.15, 2.02475, 911.35, 2798.55],[488.15, 2.10584, 920.53, 2799.32],[490.15, 2.18942, 929.73, 2800.02],[492.15, 2.27555, 938.96, 2800.65],[494.15, 2.36428, 948.21, 2801.22],[496.15, 2.45565, 957.49, 2801.72],[498.15, 2.54972, 966.8, 2802.15],[500.15, 2.64655, 976.13, 2802.5],[502.15, 2.7462, 985.5, 2802.78],[504.15, 2.8487, 994.89, 2802.99],[506.15, 2.95413, 1004.32, 2803.12],[508.15, 3.06253, 1013.77, 2803.17],[510.15, 3.17396, 1023.26, 2803.15],[512.15, 3.28849, 1032.78, 2803.04],[514.15, 3.40616, 1042.33, 2802.85],[516.15, 3.52703, 1051.92, 2802.58],[518.15, 3.65117, 1061.55, 2802.22],[520.15, 3.77863, 1071.21, 2801.77],[522.15, 3.90947, 1080.9, 2801.24],[524.15, 4.04375, 1090.64, 2800.61],[526.15, 4.18154, 1100.42, 2799.89],[528.15, 4.32289, 1110.23, 2799.07],[530.15, 4.46786, 1120.09, 2798.16],[532.15, 4.61653, 1129.99, 2797.15],[534.15, 4.76894, 1139.94, 2796.03],[536.15, 4.92518, 1149.93, 2794.82],[538.15, 5.08529, 1159.96, 2793.49],[540.15, 5.24935, 1170.05, 2792.06],[542.15, 5.41742, 1180.18, 2790.51],[544.15, 5.58958, 1190.37, 2788.85],[546.15, 5.76588, 1200.61, 2787.07],[548.15, 5.94639, 1210.9, 2785.17],[550.15, 6.13119, 1221.25, 2783.14],[552.15, 6.32035, 1231.66, 2780.99],[554.15, 6.51393, 1242.13, 2778.71],[556.15, 6.71201, 1252.66, 2776.29],[558.15, 6.91466, 1263.25, 2773.73],[560.15, 7.12196, 1273.91, 2771.03],[562.15, 7.33398, 1284.64, 2768.18],[564.15, 7.55079, 1295.44, 2765.18],[566.15, 7.77248, 1306.32, 2762.02],[568.15, 7.99911, 1317.27, 2758.7],[570.15, 8.23079, 1328.3, 2755.21],[572.15, 8.46757, 1339.42, 2751.54],[574.15, 8.70955, 1350.62, 2747.69],[576.15, 8.95681, 1361.91, 2743.66],[578.15, 9.20943, 1373.3, 2739.43],[580.15, 9.46751, 1384.79, 2734.99],[582.15, 9.73113, 1396.38, 2730.35],[584.15, 10.0004, 1408.08, 2725.49],[586.15, 10.2754, 1419.89, 2720.39],[588.15, 10.5562, 1431.83, 2715.05],[590.15, 10.8429, 1443.89, 2709.47],[592.15, 11.1356, 1456.08, 2703.62],[594.15, 11.4345, 1468.41, 2697.49],[596.15, 11.7396, 1480.89, 2691.06],[598.15, 12.051, 1493.52, 2684.33],[600.15, 12.3689, 1506.33, 2677.27],[602.15, 12.6933, 1519.31, 2669.87],[604.15, 13.0245, 1532.48, 2662.1],[606.15, 13.3624, 1545.85, 2653.93],[608.15, 13.7073, 1559.45, 2645.35],[610.15, 14.0592, 1573.28, 2636.32],[612.15, 14.4184, 1587.38, 2626.8],[614.15, 14.7849, 1601.75, 2616.76],[616.15, 15.1589, 1616.44, 2606.14],[618.15, 15.5406, 1631.48, 2594.9],[620.15, 15.9301, 1646.91, 2582.98],[622.15, 16.3276, 1662.77, 2570.29],[624.15, 16.7333, 1679.14, 2556.75],[626.15, 17.1474, 1696.09, 2542.25],[628.15, 17.5701, 1713.72, 2526.65],[630.15, 18.0016, 1732.16, 2509.76],[632.15, 18.4422, 1751.55, 2491.36],[634.15, 18.8922, 1772.1, 2471.11],[636.15, 19.3517, 1794.05, 2448.55],[638.15, 19.8214, 1817.77, 2422.95],[640.15, 20.3016, 1843.83, 2393.08],[641.15, 20.5459, 1858.09, 2375.89],[642.15, 20.7932, 1873.53, 2356.62],[643.15, 21.0436, 1890.69, 2334.52],[644.15, 21.2971, 1910.57, 2308.31],[645.15, 21.5539, 1935.26, 2275.52],[646.15, 21.8142, 1969.67, 2229.81],[646.25, 21.8404, 1974.09, 2223.89],[646.28, 21.8483, 1975.48, 2222.03],[646.31, 21.8561, 1976.88, 2220.14],[646.34, 21.864, 1978.32, 2218.2],[646.37, 21.8719, 1979.79, 2216.22],[646.4, 21.8798, 1981.3, 2214.18],[646.43, 21.8877, 1982.83, 2212.1],[646.46, 21.8956, 1984.41, 2209.97],[646.49, 21.9035, 1986.03, 2207.77],[646.52, 21.9114, 1987.69, 2205.51],[646.55, 21.9193, 1989.4, 2203.18],[646.58, 21.9272, 1991.16, 2200.77],[646.61, 21.9351, 1992.99, 2198.28],[646.64, 21.943, 1994.87, 2195.7],[646.67, 21.9509, 1996.83, 2193.01],[646.7, 21.9589, 1998.88, 2190.21],[646.73, 21.9668, 2001.01, 2187.28],[646.76, 21.9747, 2003.25, 2184.2],[646.79, 21.9827, 2005.62, 2180.94],[646.82, 21.9906, 2008.14, 2177.48],[646.85, 21.9986, 2010.83, 2173.78],[646.88, 22.0065, 2013.75, 2169.78],[646.91, 22.0145, 2016.94, 2165.42],[646.94, 22.0225, 2020.51, 2160.56],[646.97, 22.0304, 2024.59, 2155.05],[647.0, 22.0384, 2029.44, 2148.56],[647.03, 22.0464, 2035.59, 2140.47],[647.06, 22.0544, 2044.51, 2129.11],[647.09, 22.0624, 2064.84, 2105.02]];
const CO2_SAT = [[216.6, 0.518145],[217.1, 0.529502],[217.6, 0.541047],[218.1, 0.552782],[218.6, 0.564707],[219.1, 0.576825],[219.6, 0.589138],[220.1, 0.601648],[220.6, 0.614357],[221.1, 0.627267],[221.6, 0.64038],[222.1, 0.653698],[222.6, 0.667223],[223.1, 0.680957],[223.6, 0.694901],[224.1, 0.709059],[224.6, 0.723431],[225.1, 0.738021],[225.6, 0.75283],[226.1, 0.767859],[226.6, 0.783112],[227.1, 0.79859],[227.6, 0.814296],[228.1, 0.83023],[228.6, 0.846397],[229.1, 0.862796],[229.6, 0.879431],[230.1, 0.896304],[230.6, 0.913416],[231.1, 0.93077],[231.6, 0.948369],[232.1, 0.966213],[232.6, 0.984305],[233.1, 1.00265],[233.6, 1.02124],[234.1, 1.04009],[234.6, 1.0592],[235.1, 1.07856],[235.6, 1.09819],[236.1, 1.11808],[236.6, 1.13823],[237.1, 1.15865],[237.6, 1.17934],[238.1, 1.20031],[238.6, 1.22154],[239.1, 1.24306],[239.6, 1.26485],[240.1, 1.28692],[240.6, 1.30927],[241.1, 1.33191],[241.6, 1.35484],[242.1, 1.37806],[242.6, 1.40156],[243.1, 1.42537],[243.6, 1.44946],[244.1, 1.47386],[244.6, 1.49855],[245.1, 1.52355],[245.6, 1.54886],[246.1, 1.57447],[246.6, 1.60039],[247.1, 1.62662],[247.6, 1.65317],[248.1, 1.68003],[248.6, 1.70722],[249.1, 1.73472],[249.6, 1.76255],[250.1, 1.7907],[250.6, 1.81918],[251.1, 1.84799],[251.6, 1.87714],[252.1, 1.90662],[252.6, 1.93644],[253.1, 1.96659],[253.6, 1.99709],[254.1, 2.02794],[254.6, 2.05913],[255.1, 2.09067],[255.6, 2.12256],[256.1, 2.15481],[256.6, 2.18742],[257.1, 2.22038],[257.6, 2.25371],[258.1, 2.2874],[258.6, 2.32146],[259.1, 2.35588],[259.6, 2.39068],[260.1, 2.42586],[260.6, 2.46141],[261.1, 2.49734],[261.6, 2.53365],[262.1, 2.57035],[262.6, 2.60743],[263.1, 2.64491],[263.6, 2.68278],[264.1, 2.72104],[264.6, 2.7597],[265.1, 2.79876],[265.6, 2.83823],[266.1, 2.8781],[266.6, 2.91838],[267.1, 2.95907],[267.6, 3.00018],[268.1, 3.0417],[268.6, 3.08364],[269.1, 3.12601],[269.6, 3.1688],[270.1, 3.21203],[270.6, 3.25568],[271.1, 3.29977],[271.6, 3.34429],[272.1, 3.38926],[272.6, 3.43467],[273.1, 3.48053],[273.6, 3.52684],[274.1, 3.5736],[274.6, 3.62082],[275.1, 3.66849],[275.6, 3.71663],[276.1, 3.76524],[276.6, 3.81431],[277.1, 3.86386],[277.6, 3.91388],[278.1, 3.96439],[278.6, 4.01538],[279.1, 4.06685],[279.6, 4.11881],[280.1, 4.17127],[280.6, 4.22423],[281.1, 4.27768],[281.6, 4.33165],[282.1, 4.38612],[282.6, 4.4411],[283.1, 4.4966],[283.6, 4.55263],[284.1, 4.60918],[284.6, 4.66626],[285.1, 4.72387],[285.6, 4.78202],[286.1, 4.84072],[286.6, 4.89996],[287.1, 4.95976],[287.6, 5.02011],[288.1, 5.08102],[288.6, 5.14251],[289.1, 5.20456],[289.6, 5.2672],[290.1, 5.33042],[290.6, 5.39423],[291.1, 5.45863],[291.6, 5.52364],[292.1, 5.58925],[292.6, 5.65548],[293.1, 5.72233],[293.6, 5.78981],[294.1, 5.85793],[294.6, 5.92669],[295.1, 5.99611],[295.6, 6.06618],[296.1, 6.13693],[296.6, 6.20836],[297.1, 6.28048],[297.6, 6.35331],[298.1, 6.42685],[298.6, 6.50112],[299.1, 6.57613],[299.6, 6.6519],[300.1, 6.72845],[300.6, 6.80579],[301.1, 6.88395],[301.6, 6.96296],[302.1, 7.04285],[302.6, 7.12366],[303.1, 7.20545],[303.6, 7.28832],[304.0, 7.35553],[304.01, 7.35722],[304.02, 7.35891],[304.03, 7.36061],[304.04, 7.3623],[304.05, 7.364],[304.06, 7.3657],[304.07, 7.36739],[304.08, 7.36909],[304.09, 7.37079],[304.1, 7.37249],[304.11, 7.3742],[304.12, 7.3759]];
const GEOTHERM = [[0, 288.15, 0.101325, 1.87185],[50, 289.4, 0.591825, 11.1961],[100, 290.65, 1.08232, 20.9933],[150, 291.9, 1.57282, 31.3222],[200, 293.15, 2.06332, 42.2543],[250, 294.4, 2.55382, 53.8779],[300, 295.65, 3.04433, 66.3042],[350, 296.9, 3.53483, 79.6754],[400, 298.15, 4.02532, 94.1792],[450, 299.4, 4.51583, 110.07],[500, 300.65, 5.00633, 127.709],[550, 301.9, 5.49683, 147.631],[600, 303.15, 5.98733, 170.694],[610, 303.4, 6.08542, 175.798],[620, 303.65, 6.18353, 181.1],[630, 303.9, 6.28163, 186.62],[640, 304.15, 6.37972, 192.38],[650, 304.4, 6.47783, 198.406],[660, 304.65, 6.57592, 204.729],[670, 304.9, 6.67403, 211.387],[680, 305.15, 6.77212, 218.423],[690, 305.4, 6.87022, 225.893],[700, 305.65, 6.96833, 233.863],[710, 305.9, 7.06643, 242.42],[720, 306.15, 7.16453, 251.673],[730, 306.4, 7.26262, 261.765],[740, 306.65, 7.36073, 272.89],[750, 306.9, 7.45883, 285.317],[760, 307.15, 7.55692, 299.427],[770, 307.4, 7.65503, 315.779],[780, 307.65, 7.75312, 335.199],[790, 307.9, 7.85123, 358.891],[800, 308.15, 7.94932, 388.457],[810, 308.4, 8.04743, 424.984],[820, 308.65, 8.14552, 463.044],[830, 308.9, 8.24362, 494.262],[840, 309.15, 8.34173, 518.081],[850, 309.4, 8.43983, 535.907],[860, 309.65, 8.53792, 549.601],[870, 309.9, 8.63603, 560.52],[880, 310.15, 8.73413, 569.513],[890, 310.4, 8.83222, 577.112],[900, 310.65, 8.93032, 583.661],[950, 311.9, 9.42083, 606.888],[1000, 313.15, 9.91132, 621.66],[1050, 314.4, 10.4018, 632.236],[1100, 315.65, 10.8923, 640.338],[1150, 316.9, 11.3828, 646.825],[1200, 318.15, 11.8733, 652.178],[1250, 319.4, 12.3638, 656.698],[1300, 320.65, 12.8543, 660.58],[1350, 321.9, 13.3448, 663.96],[1400, 323.15, 13.8353, 666.933],[1450, 324.4, 14.3258, 669.572],[1500, 325.65, 14.8163, 671.933],[1550, 326.9, 15.3068, 674.057],[1600, 328.15, 15.7973, 675.978],[1650, 329.4, 16.2878, 677.725],[1700, 330.65, 16.7783, 679.32],[1750, 331.9, 17.2688, 680.781],[1800, 333.15, 17.7593, 682.125],[1850, 334.4, 18.2498, 683.365],[1900, 335.65, 18.7403, 684.512],[1950, 336.9, 19.2308, 685.577],[2000, 338.15, 19.7213, 686.568],[2050, 339.4, 20.2118, 687.492],[2100, 340.65, 20.7023, 688.357],[2150, 341.9, 21.1928, 689.167],[2200, 343.15, 21.6833, 689.928],[2250, 344.4, 22.1738, 690.645],[2300, 345.65, 22.6643, 691.32],[2350, 346.9, 23.1548, 691.959],[2400, 348.15, 23.6453, 692.563],[2450, 349.4, 24.1358, 693.136],[2500, 350.65, 24.6263, 693.681],[2550, 351.9, 25.1168, 694.199],[2600, 353.15, 25.6073, 694.692],[2650, 354.4, 26.0978, 695.162],[2700, 355.65, 26.5883, 695.611],[2750, 356.9, 27.0788, 696.041],[2800, 358.15, 27.5693, 696.452],[2850, 359.4, 28.0598, 696.846],[2900, 360.65, 28.5503, 697.224],[2950, 361.9, 29.0408, 697.588],[3000, 363.15, 29.5313, 697.937]];

const WATER = { Tt: 273.16, Pt: 611.657e-6, Tc: 647.096, Pc: 22.064, M: 18.015, sat: WATER_SAT };
const CO2 = { Tt: 216.592, Pt: 0.51795, Tc: 304.1282, Pc: 7.3773, M: 44.010, sat: CO2_SAT };
const ATM = 0.101325;   // MPa

// melting and sublimation pressures, MPa
function waterMeltP(T) {
  const th = T / WATER.Tt;
  return WATER.Pt * (1 + 0.119539337e7 * (1 - th ** 3) + 0.808183159e5 * (1 - th ** 25.75) + 0.333826860e4 * (1 - th ** 103.75));
}
function waterSubP(T) {
  const th = T / WATER.Tt;
  return WATER.Pt * Math.exp((-0.212144006e2 * th ** 0.333333333e-2 + 0.273203819e2 * th ** 1.20666667 - 0.610598130e1 * th ** 1.70333333) / th);
}
function co2MeltP(T) { const x = T / CO2.Tt - 1; return CO2.Pt * (1 + 1955.5390 * x + 2055.4593 * x * x); }
function co2SubP(T) {
  const y = 1 - T / CO2.Tt;
  return CO2.Pt * Math.exp(CO2.Tt / T * (-14.740846 * y + 2.4327015 * y ** 1.9 - 5.3061778 * y ** 2.9));
}
// vapor pressure from the NIST rows, ln P linear in 1/T (MPa)
function psat(F, T) {
  const a = F.sat;
  if (T < a[0][0] || T > a[a.length - 1][0]) return NaN;
  let lo = 0, hi = a.length - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (a[m][0] <= T) lo = m; else hi = m; }
  const p = a[lo], q = a[hi], u = (1 / T - 1 / p[0]) / (1 / q[0] - 1 / p[0]);
  return Math.exp(Math.log(p[1]) + u * (Math.log(q[1]) - Math.log(p[1])));
}
// temperature at which an increasing (or decreasing) function f(T) reaches P
function invert(f, P, lo, hi) {
  const up = f(hi) > f(lo);
  for (let i = 0; i < 80; i++) { const m = 0.5 * (lo + hi); if ((f(m) < P) === up) lo = m; else hi = m; }
  return 0.5 * (lo + hi);
}
// boiling point (K) at P (MPa) from the NIST vaporization line
function tboil(F, P) {
  if (P < F.sat[0][1] || P > F.sat[F.sat.length - 1][1]) return NaN;
  return invert(T => psat(F, T), P, F.sat[0][0], F.sat[F.sat.length - 1][0]);
}
// enthalpy of vaporization (kJ/mol) at T on the water rows
function dHvap(T) {
  const a = WATER.sat;
  let lo = 0, hi = a.length - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (a[m][0] <= T) lo = m; else hi = m; }
  const p = a[lo], q = a[hi], t = (T - p[0]) / (q[0] - p[0]);
  return ((p[3] - p[2]) + t * ((q[3] - q[2]) - (p[3] - p[2]))) * WATER.M / 1000;
}
// Clausius-Clapeyron from the normal boiling point with constant dH (J/mol)
const TB1 = 373.12, PB1 = ATM;
const ccP = (T, dH) => PB1 * Math.exp(-dH / R * (1 / T - 1 / TB1));
const ccT = (P, dH) => 1 / (1 / TB1 - R * Math.log(P / PB1) / dH);
const waterMeltT = P => (P <= WATER.Pt ? NaN : invert(waterMeltP, P, 251.165, WATER.Tt));
const co2MeltT = P => (P <= CO2.Pt ? NaN : invert(co2MeltP, P, CO2.Tt, 400));

// phase of a pure substance at (T, P); P in MPa
function phase(which, T, P) {
  const F = which === "water" ? WATER : CO2;
  if (T >= F.Tc && P >= F.Pc) return "supercritical fluid";
  if (P < F.Pt) {
    const sub = which === "water" ? waterSubP(Math.min(T, F.Tt)) : co2SubP(Math.min(T, F.Tt));
    return T < F.Tt && P > sub ? "solid" : (T >= F.Tc ? "gas" : "vapor");
  }
  const Tm = which === "water" ? waterMeltT(Math.min(P, 208.566)) : co2MeltT(P);
  if (T < Tm) return "solid";
  if (T >= F.Tc) return "gas";
  const ps = T >= F.Tt ? psat(F, Math.max(T, F.sat[0][0])) : NaN;
  return !(P < ps) ? "liquid" : "vapor";
}

// storage geotherm: rows z (m), T (K), P (MPa), NIST density (kg/m3)
function geotherm(z) {
  const a = GEOTHERM;
  z = Math.max(0, Math.min(a[a.length - 1][0], z));
  let lo = 0, hi = a.length - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (a[m][0] <= z) lo = m; else hi = m; }
  const p = a[lo], q = a[hi], t = (z - p[0]) / (q[0] - p[0]);
  const T = 288.15 + 0.025 * z, P = 0.101325 + 1000 * 9.81 * z / 1e6;
  const rho = p[3] + t * (q[3] - p[3]);
  const rhoIG = P * 1e6 * CO2.M / 1000 / (R * T);
  return { z, T, P, rho, rhoIG, Z: rhoIG / rho, vol: 1000 / rho };
}

// Formulas and powers are written with _ for a subscript and ^ for a
// superscript, each taking a run of digits, one sign, or a {group}:
// "Cr_2O_3", "10^{−20}". html() escapes the text and turns them into <sub>
// and <sup>; rich() draws them on a canvas with a smaller, shifted glyph.
const TOK = /([_^])(\{[^}]*\}|[0-9]+|[+\-−])/g;
const html = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(TOK, (_, k, t) => {
  const tag = k === "_" ? "sub" : "sup";
  return `<${tag}>${t.replace(/^\{|\}$/g, "")}</${tag}>`;
});
function rich(g, s, x, y, measureOnly = false) {
  s = String(s);
  const font = g.font, fm = /([\d.]+)px/.exec(font), px = fm ? +fm[1] : 12;
  const small = font.replace(/[\d.]+px/, (px * 0.74).toFixed(1) + "px");
  const segs = [];
  let i = 0;
  s.replace(TOK, (all, k, t, at) => {
    if (at > i) segs.push([s.slice(i, at), 0]);
    segs.push([t.replace(/^\{|\}$/g, ""), k === "_" ? 0.3 * px : -0.4 * px]);
    i = at + all.length;
    return all;
  });
  if (i < s.length) segs.push([s.slice(i), 0]);
  let tw = 0;
  for (const [t, dy] of segs) { g.font = dy ? small : font; tw += g.measureText(t).width; }
  g.font = font;
  if (measureOnly) return tw;
  const al = g.textAlign;
  let tx = al === "center" ? x - tw / 2 : al === "right" || al === "end" ? x - tw : x;
  g.textAlign = "left";
  for (const [t, dy] of segs) { g.font = dy ? small : font; g.fillText(t, tx, y + dy); tx += g.measureText(t).width; }
  g.font = font; g.textAlign = al;
  return tw;
}

const pow10 = e => "10^{" + String(e).replace("-", "−") + "}";
function fmtBar(Pbar) {
  if (Pbar >= 100) return Pbar.toFixed(0) + " bar";
  if (Pbar >= 0.01) return Pbar.toPrecision(3) + " bar";
  let e = Math.floor(Math.log10(Pbar));
  if (+(Pbar / 10 ** e).toFixed(2) >= 10) e += 1;   // 9.999 shows as 1.00 × 10^(e+1)
  return (Pbar / 10 ** e).toFixed(2) + " × " + pow10(e) + " bar";
}
const W_psat = T => psat(WATER, T);
function fmtKPa(Pmpa) {
  const kPa = Pmpa * 1000;
  return kPa >= 100 ? (kPa / 100).toPrecision(4) + " bar" : kPa >= 0.1 ? kPa.toPrecision(3) + " kPa" : (kPa * 1000).toPrecision(3) + " Pa";
}
const degC = (TK, d = 1) => (TK - 273.15).toFixed(d).replace("-", "−") + " °C";

// the two diagrams: axis ranges (T in K, log10 of P in bar) and labels
const VIEWS = {
  water: { F: WATER, Tlo: 213.15, Thi: 693.15, lPlo: -5, lPhi: 4, tStep: 100,
    triple: ["triple point", "0.01 °C, 0.0061 bar"], critical: ["critical point", "374 °C, 221 bar"],
    regions: [["ice", 228, 30], ["liquid", 423, 1000], ["vapor", 473, 0.02]] },
  co2: { F: CO2, Tlo: 173.15, Thi: 373.15, lPlo: -1, lPhi: 3, tStep: 50,
    triple: ["triple point", "−56.6 °C, 5.18 bar"], critical: ["critical point", "31.0 °C, 73.8 bar"],
    regions: [["solid", 185, 300], ["liquid", 245, 400], ["vapor", 262, 0.4]] },
};

function render({ model, el }) {
  const prev = el._wpState;
  if (el._wpCleanup) el._wpCleanup();
  el.replaceChildren();
  const uid = "wp" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { --w-panel:#fff; --w-fg:#1a1a1a; --w-muted:#777; --w-border:#d8d5d0;
  --w-accent:rgb(204,0,0); font-family:system-ui,sans-serif; color:var(--w-fg);
  display:block; margin-bottom:30px; font-size:13px; }
.${uid}.w-dark { --w-panel:#221f1e; --w-fg:#eee; --w-muted:#999; --w-border:#3a3735;
  --w-accent:rgb(255,63,63); }
.${uid} canvas { background:var(--w-panel); border:1px solid var(--w-border);
  border-radius:8px; display:block; width:100%; cursor:crosshair; touch-action:none; }
.${uid} .w-tabs { display:flex; gap:0; margin-bottom:8px; }
.${uid} .w-tabs button { font:inherit; font-size:13px; font-weight:600; padding:4px 16px; cursor:pointer;
  background:var(--w-panel); color:var(--w-muted); border:1px solid var(--w-border); }
.${uid} .w-tabs button:first-child { border-radius:6px 0 0 6px; }
.${uid} .w-tabs button:last-child { border-radius:0 6px 6px 0; border-left:none; }
.${uid} .w-tabs button[aria-selected=true] { color:var(--w-accent); border-color:var(--w-accent);
  border-left:1px solid var(--w-accent); }
.${uid} .w-row { display:flex; gap:14px; flex-wrap:wrap; align-items:flex-start; }
.${uid} .w-plot { flex:1.3 1 330px; min-width:270px; }
.${uid} .w-side { flex:1 1 250px; min-width:240px; color:var(--w-muted); }
.${uid} .w-btns { display:flex; gap:5px; flex-wrap:wrap; }
.${uid} .w-btns button { font:inherit; font-size:12.5px; padding:3px 9px; border-radius:5px; cursor:pointer;
  background:var(--w-panel); color:var(--w-fg); border:1px solid var(--w-border); }
.${uid} .w-btns button.on { border-color:var(--w-accent); color:var(--w-accent); }
.${uid} label { display:block; margin-top:6px; }
.${uid} label b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} input[type=range] { width:100%; accent-color:var(--w-accent); margin:2px 0 0 0; }
.${uid} .w-box { background:var(--w-panel); border:1px solid var(--w-border); border-radius:6px;
  padding:5px 10px; margin-top:9px; line-height:1.6; font-size:12.5px; }
.${uid} .w-box div { display:flex; justify-content:space-between; gap:0 10px; flex-wrap:wrap; }
.${uid} .w-box b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; white-space:nowrap; }
.${uid} .w-box .w-big { color:var(--w-accent); }
.${uid} .w-note { margin-top:8px; font-size:12.5px; line-height:1.45; }
.${uid} sub, .${uid} sup { line-height:0; }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.innerHTML = `
<div class="w-tabs" role="tablist" aria-label="Substance">
  <button role="tab" data-tab="water">water</button><button role="tab" data-tab="co2">CO<sub>2</sub></button>
</div>
<div class="w-row">
  <div class="w-plot"><canvas class="w-cv" height="336"></canvas></div>
  <div class="w-side" role="tabpanel">
    <div class="w-pw">
      <div class="w-btns w-bw"></div>
      <label>pressure P <b class="w-pv"></b><input class="w-p" type="range" min="-4" max="3.3" step="0.01"></label>
      <label>temperature T <b class="w-tv"></b><input class="w-t" type="range" min="-60" max="400" step="0.5"></label>
      <label>ΔH<sub>vap</sub> of the dashed line <b class="w-hv"></b><input class="w-h" type="range" min="30" max="50" step="0.05"></label>
      <div class="w-box">
        <div><span>phase at the point</span><b class="w-ph w-big"></b></div>
        <div><span>boiling point at P (NIST)</span><b class="w-tb"></b></div>
        <div><span>boiling point, dashed line</span><b class="w-tcc"></b></div>
        <div><span>ΔH<sub>vap</sub> at the boiling point</span><b class="w-dh"></b></div>
        <div><span>melting point at P (IAPWS)</span><b class="w-tm"></b></div>
        <div><span>vapor pressure at T (NIST)</span><b class="w-ps"></b></div>
        <div><span>vapor pressure, dashed line</span><b class="w-pcc"></b></div>
      </div>
    </div>
    <div class="w-pc">
      <div class="w-btns w-bc"></div>
      <label>depth z <b class="w-zv"></b><input class="w-z" type="range" min="0" max="3000" step="10"></label>
      <div class="w-box">
        <div><span>temperature, pressure</span><b class="w-ctp"></b></div>
        <div><span>phase</span><b class="w-cph w-big"></b></div>
        <div><span>density (NIST)</span><b class="w-rho"></b></div>
        <div><span>density as an ideal gas</span><b class="w-rig"></b></div>
        <div><span>compressibility factor Z</span><b class="w-zf"></b></div>
        <div><span>volume per tonne of CO<sub>2</sub></span><b class="w-vol"></b></div>
      </div>
      <div class="w-note">Along this geotherm the temperature passes the critical temperature at 639 m and the pressure passes the critical pressure at 742 m. Below 742 m the CO<sub>2</sub> is a supercritical fluid.</div>
    </div>
  </div>
</div>`;
  el.appendChild(style);
  el.appendChild(root);
  const cap = document.createElement("div");
  cap.style.cssText = "margin:10px 2px 0 2px; font-size:13.5px; line-height:1.5; color:var(--w-muted);";
  cap.innerHTML = "<b style='color:var(--w-fg)'>Phase diagrams of water and CO<sub>2</sub>.</b> " +
    "Each tab shows the stable phase of one substance at each temperature and pressure, with pressure on a logarithmic axis. " +
    "The blue line is the sublimation line, the green line is the melting line, and the red line is the vaporization line, which ends at the critical point. " +
    "The shaded region is the supercritical fluid, and the dashed gray line is 1 atm. " +
    "On the water diagram, the dashed red line is the Clausius-Clapeyron line through the normal boiling point with the chosen ΔH<sub>vap</sub>, and the filled red dot, open red circle, and green dot mark the measured boiling point, the Clausius-Clapeyron boiling point, and the melting point at the pressure of the large point. " +
    "On the CO<sub>2</sub> diagram, the dashed gold line is a storage geotherm with 15 °C at the surface, 25 °C per km, and hydrostatic pressure, and the large point moves along it with depth. Drag the large point on either diagram.";
  root.appendChild(cap);

  const cv = root.querySelector(".w-cv");
  const inP = root.querySelector(".w-p"), inT = root.querySelector(".w-t"), inH = root.querySelector(".w-h"), inZ = root.querySelector(".w-z");
  const st = prev || { tab: "water", lp: Math.log10(1.01325), T: 25, dH: 40.65, z: 1000 };
  el._wpState = st;
  const sync = () => { inP.value = st.lp; inT.value = st.T; inH.value = st.dH; inZ.value = st.z; };
  sync();
  const mk = (box, label, on) => {
    const b = document.createElement("button"); b.innerHTML = html(label);
    b.onclick = () => { on(); sync(); draw(); };
    root.querySelector(box).appendChild(b); return b;
  };
  const bW = [
    ["1 atm", () => Math.abs(st.lp - Math.log10(1.01325)) < 1e-6, () => { st.lp = Math.log10(1.01325); }],
    ["pressure cooker, 2 bar", () => Math.abs(st.lp - Math.log10(2)) < 1e-6, () => { st.lp = Math.log10(2); st.T = 120; }],
    ["triple point", () => Math.abs(st.lp - Math.log10(6.11657e-3)) < 1e-6 && st.T === 0.01, () => { st.lp = Math.log10(6.11657e-3); st.T = 0.01; }],
    ["ΔH at 100 °C", () => st.dH === 40.65, () => { st.dH = 40.65; }],
  ].map(([n, isOn, f]) => [isOn, mk(".w-bw", n, f)]);
  const bC = [["surface", 0], ["500 m", 500], ["1 km", 1000], ["3 km", 3000]].map(([n, z]) => [z, mk(".w-bc", n, () => { st.z = z; })]);
  const tabs = [...root.querySelectorAll("[role=tab]")];
  for (const t of tabs) {
    t.onclick = () => { st.tab = t.dataset.tab; draw(); };
    t.onkeydown = e => {
      if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
      st.tab = st.tab === "water" ? "co2" : "water"; draw();
      tabs.find(b => b.dataset.tab === st.tab).focus();
    };
  }

  const dark = () => document.documentElement.classList.contains("dark");
  let isD = dark();
  const obs = new MutationObserver(() => { isD = dark(); draw(); });
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  function colors() {
    return {
      acc: isD ? "rgb(255,63,63)" : "rgb(204,0,0)",
      blue: isD ? "rgb(90,160,255)" : "rgb(40,110,200)",
      green: isD ? "rgb(80,190,110)" : "rgb(30,140,60)",
      gold: isD ? "rgb(232,180,50)" : "rgb(196,140,0)",
      gray: isD ? "#777" : "#aaa",
      fg: isD ? "#ddd" : "#333", mut: isD ? "#999" : "#777",
      grid: isD ? "#333" : "#eee", panel: isD ? "#221f1e" : "#fff",
      sc: isD ? "rgba(255,63,63,0.08)" : "rgba(204,0,0,0.06)",
    };
  }
  const H = 336;
  let geo = null;

  // axes, regions, coexistence lines, and the triple and critical points of one substance
  function diagram(g, w, V, k, lines) {
    const { F, Tlo, Thi, lPlo, lPhi } = V, m = { l: 52, r: 12, t: 12, b: 36 };
    const X = T => m.l + (T - Tlo) / (Thi - Tlo) * (w - m.l - m.r);      // T in K
    const Y = P => m.t + (lPhi - Math.log10(P * 10)) / (lPhi - lPlo) * (H - m.t - m.b);   // P in MPa
    geo = { X, Y, m, w, Tlo, Thi, lPlo, lPhi };
    g.strokeStyle = k.grid; g.lineWidth = 1; g.fillStyle = k.mut; g.textAlign = "center";
    for (let t = Math.ceil((Tlo - 273.15) / V.tStep - 1e-9) * V.tStep; t <= Thi - 273.15; t += V.tStep) {
      g.beginPath(); g.moveTo(X(t + 273.15), m.t); g.lineTo(X(t + 273.15), H - m.b); g.stroke();
      g.fillText(String(t).replace("-", "−"), X(t + 273.15), H - m.b + 14);
    }
    g.fillText("temperature T (°C)", m.l + (w - m.l - m.r) / 2, H - 5);
    g.textAlign = "right";
    for (let e = Math.ceil(lPlo); e <= lPhi; e++) {
      const P = 10 ** e / 10;
      g.beginPath(); g.moveTo(m.l, Y(P)); g.lineTo(w - m.r, Y(P)); g.stroke();
      rich(g, e >= 0 && e <= 3 ? String(10 ** e) : pow10(e), m.l - 5, Y(P) + 4);
    }
    g.save(); g.translate(13, m.t + (H - m.t - m.b) / 2); g.rotate(-Math.PI / 2);
    g.textAlign = "center"; g.fillText("pressure P (bar)", 0, 0); g.restore();
    g.textAlign = "left";
    g.save(); g.beginPath(); g.rect(m.l, m.t, w - m.l - m.r, H - m.t - m.b); g.clip();
    g.fillStyle = k.sc; g.fillRect(X(F.Tc), m.t, w - m.r - X(F.Tc), Y(F.Pc) - m.t);
    g.strokeStyle = k.gray; g.lineWidth = 1; g.setLineDash([5, 4]);
    g.beginPath(); g.moveTo(m.l, Y(ATM)); g.lineTo(w - m.r, Y(ATM)); g.stroke(); g.setLineDash([]);
    const poly = (pts, col, lw, dash) => {
      g.strokeStyle = col; g.lineWidth = lw; g.setLineDash(dash || []);
      g.beginPath(); pts.forEach(([T, P], i) => (i ? g.lineTo(X(T), Y(P)) : g.moveTo(X(T), Y(P)))); g.stroke();
      g.setLineDash([]);
    };
    lines(poly, X, Y);
    g.restore();
    // phase names, 1 atm, and the supercritical region
    g.font = "12px system-ui"; g.fillStyle = k.mut;
    for (const [name, T, Pbar] of V.regions) g.fillText(name, X(T), Y(Pbar / 10));
    g.textAlign = "right"; g.fillText("supercritical", w - m.r - 6, m.t + 14);
    g.font = "11px system-ui"; g.fillText("1 atm", w - m.r - 4, Y(ATM) - 4);
    // triple point (label below right) and critical point (label above left)
    g.fillStyle = k.fg;
    for (const [T, P] of [[F.Tt, F.Pt], [F.Tc, F.Pc]]) { g.beginPath(); g.arc(X(T), Y(P), 3.5, 0, 6.283); g.fill(); }
    g.fillStyle = k.mut; g.textAlign = "left";
    g.fillText(V.triple[0], X(F.Tt) + 7, Y(F.Pt) + 14); g.fillText(V.triple[1], X(F.Tt) + 7, Y(F.Pt) + 27);
    g.textAlign = "right";
    g.fillText(V.critical[0], X(F.Tc) - 5, Y(F.Pc) - 19); g.fillText(V.critical[1], X(F.Tc) - 5, Y(F.Pc) - 6);
    g.textAlign = "left"; g.font = "12px system-ui";
    return { X, Y, m };
  }
  const set = (q, t) => { root.querySelector(q).innerHTML = html(t); };
  const dot = (g, x, y, r, fill, ring) => {
    g.beginPath(); g.arc(x, y, r, 0, 6.283);
    if (fill) { g.fillStyle = fill; g.fill(); }
    if (ring) { g.strokeStyle = ring; g.lineWidth = 1.5; g.stroke(); }
  };

  function drawWater(g, w, k) {
    const P = 10 ** st.lp / 10, T = st.T + 273.15;   // MPa, K
    const sub = [], melt = [], vap = [], cc = [];
    for (let i = 0; i <= 80; i++) { const t = 213.15 + (WATER.Tt - 213.15) * i / 80; sub.push([t, waterSubP(t)]); }
    for (let i = 0; i <= 80; i++) { const p = WATER.Pt * 10 ** (i / 80 * Math.log10(208.566 / WATER.Pt)); melt.push([waterMeltT(p), p]); }
    melt[0] = [WATER.Tt, WATER.Pt];
    WATER.sat.forEach(r => vap.push([r[0], r[1]]));
    vap.unshift([WATER.Tt, WATER.Pt]); vap.push([WATER.Tc, WATER.Pc]);
    for (let i = 0; i <= 120; i++) { const t = 213.15 + (693.15 - 213.15) * i / 120; cc.push([t, ccP(t, st.dH * 1000)]); }
    const { X, Y, m } = diagram(g, w, VIEWS.water, k, poly => {
      poly(cc, k.acc, 1.3, [5, 4]);
      poly(sub, k.blue, 2.2); poly(melt, k.green, 2.2); poly(vap, k.acc, 2.2);
    });
    // boiling and melting points at P
    g.strokeStyle = k.mut; g.lineWidth = 1; g.setLineDash([2, 3]);
    g.beginPath(); g.moveTo(m.l, Y(P)); g.lineTo(w - m.r, Y(P)); g.stroke(); g.setLineDash([]);
    const tb = tboil(WATER, P), tcc = ccT(P, st.dH * 1000), tm = waterMeltT(P);
    if (tb > 0) dot(g, X(tb), Y(P), 4, k.acc);
    if (tcc > 213 && tcc < 693) dot(g, X(tcc), Y(P), 4, null, k.acc);
    if (tm > 0 && P <= 208.566) dot(g, X(tm), Y(P), 4, k.green);
    dot(g, X(T), Y(P), 6, k.fg, k.panel);
    set(".w-pv", fmtBar(P * 10)); set(".w-tv", degC(T)); set(".w-hv", st.dH.toFixed(2) + " kJ/mol");
    set(".w-ph", phase("water", T, P));
    set(".w-tb", tb > 0 ? degC(tb, 2) : P < WATER.Pt ? "none below the triple point" : "none above the critical point");
    const dd = tcc - tb, ddTxt = Math.abs(dd) < 0.005 ? "0.00" : (dd > 0 ? "+" : "−") + Math.abs(dd).toFixed(2);
    set(".w-tcc", tb > 0 || P < WATER.Pt ? degC(tcc, 2) + (tb > 0 ? " (" + ddTxt + " K)" : "") : "–");
    const ps = T >= 274.15 && T < WATER.Tc ? W_psat(T) : T < WATER.Tt ? waterSubP(T) : NaN;
    set(".w-ps", ps > 0 ? fmtKPa(ps) + (T < WATER.Tt ? " over ice" : "") : "–");
    set(".w-pcc", T >= WATER.Tt && T < WATER.Tc ? fmtKPa(ccP(T, st.dH * 1000)) : "–");
    set(".w-dh", tb > 0 ? dHvap(tb).toFixed(2) + " kJ/mol" : "–");
    set(".w-tm", tm > 0 && P <= 208.566 ? degC(tm) : P < WATER.Pt ? "sublimes" : "–");
    for (const [isOn, b] of bW) b.classList.toggle("on", isOn());
  }

  function drawCO2(g, w, k) {
    const sub = [], melt = [], vap = [], geo_ = [];
    for (let i = 0; i <= 60; i++) { const t = 173.15 + (CO2.Tt - 173.15) * i / 60; sub.push([t, co2SubP(t)]); }
    for (let i = 0; i <= 60; i++) { const p = CO2.Pt * 10 ** (i / 60 * Math.log10(100 / CO2.Pt)); melt.push([co2MeltT(p), p]); }
    melt[0] = [CO2.Tt, CO2.Pt];
    CO2.sat.forEach(r => vap.push([r[0], r[1]]));
    vap.unshift([CO2.Tt, CO2.Pt]); vap.push([CO2.Tc, CO2.Pc]);
    for (let z = 0; z <= 3000; z += 25) { const s = geotherm(z); geo_.push([s.T, s.P]); }
    const { X, Y, m } = diagram(g, w, VIEWS.co2, k, poly => {
      poly(sub, k.blue, 2.2); poly(melt, k.green, 2.2); poly(vap, k.acc, 2.2);
      poly(geo_, k.gold, 2, [6, 4]);
    });
    // depth ticks along the geotherm
    g.fillStyle = k.gold; g.font = "11px system-ui";
    for (const z of [500, 1000, 2000, 3000]) {
      const s = geotherm(z);
      g.beginPath(); g.arc(X(s.T), Y(s.P), 2.2, 0, 6.283); g.fill();
      const lab = (z / 1000) + " km", tw = g.measureText(lab).width;
      // below right of the tick, or above left where the label would leave the plot
      if (X(s.T) + 5 + tw > w - m.r - 2) { g.textAlign = "right"; g.fillText(lab, X(s.T) - 4, Y(s.P) - 6); g.textAlign = "left"; }
      else g.fillText(lab, X(s.T) + 5, Y(s.P) + 12);
    }
    g.font = "12px system-ui";
    const s = geotherm(st.z);
    dot(g, X(s.T), Y(s.P), 6, k.fg, k.panel);
    set(".w-zv", st.z + " m");
    set(".w-ctp", degC(s.T) + ", " + fmtBar(s.P * 10));
    set(".w-cph", phase("co2", s.T, s.P));
    set(".w-rho", s.rho.toPrecision(3) + " kg/m^3");
    set(".w-rig", s.rhoIG.toPrecision(3) + " kg/m^3");
    set(".w-zf", s.Z.toFixed(3));
    set(".w-vol", (s.vol >= 100 ? s.vol.toFixed(0) : s.vol.toPrecision(3)) + " m^3");
    for (const [z, b] of bC) b.classList.toggle("on", z === st.z);
  }

  function draw() {
    root.classList.toggle("w-dark", isD);
    const water = st.tab === "water";
    for (const t of tabs) {
      const on = t.dataset.tab === st.tab;
      t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1;
    }
    root.querySelector(".w-pw").hidden = !water;
    root.querySelector(".w-pc").hidden = water;
    cv.setAttribute("aria-label", water ? "phase diagram of water" : "phase diagram of carbon dioxide with a storage geotherm");
    const dpr = window.devicePixelRatio || 1, w = cv.clientWidth || 300;
    cv.width = Math.round(w * dpr); cv.height = Math.round(H * dpr);
    const g = cv.getContext("2d");
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, w, H);
    g.font = "12px system-ui";
    (water ? drawWater : drawCO2)(g, w, colors());
  }

  inP.addEventListener("input", () => { st.lp = +inP.value; draw(); });
  inT.addEventListener("input", () => { st.T = +inT.value; draw(); });
  inH.addEventListener("input", () => { st.dH = +inH.value; draw(); });
  inZ.addEventListener("input", () => { st.z = +inZ.value; draw(); });

  // water: the point goes where the pointer is; CO2: the nearest depth on the geotherm
  function point(e) {
    const G = geo, r = cv.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
    if (st.tab === "water") {
      const fx = (px - G.m.l) / (G.w - G.m.l - G.m.r), fy = (py - G.m.t) / (H - G.m.t - G.m.b);
      st.T = Math.round(Math.min(400, Math.max(-60, G.Tlo + fx * (G.Thi - G.Tlo) - 273.15)) * 2) / 2;
      st.lp = Math.round(Math.min(3.3, Math.max(-4, G.lPhi - fy * (G.lPhi - G.lPlo))) * 100) / 100;
    } else {
      let best = st.z, bd = Infinity;
      for (let z = 0; z <= 3000; z += 10) {
        const s = geotherm(z), d = (G.X(s.T) - px) ** 2 + (G.Y(s.P) - py) ** 2;
        if (d < bd) { bd = d; best = z; }
      }
      st.z = best;
    }
    sync(); draw();
  }
  let down = false;
  cv.addEventListener("pointerdown", e => { down = true; cv.setPointerCapture(e.pointerId); point(e); });
  cv.addEventListener("pointermove", e => { if (down) point(e); });
  cv.addEventListener("pointerup", () => { down = false; });

  const ro = new ResizeObserver(() => draw());
  ro.observe(cv);
  draw();
  const cleanup = () => { obs.disconnect(); ro.disconnect(); };
  el._wpCleanup = cleanup;
  return cleanup;
}

export default { render, psat, tboil, ccP, ccT, dHvap, waterMeltP, waterSubP, waterMeltT, co2MeltP, co2SubP, co2MeltT, phase, geotherm, fmtBar, WATER, CO2, VIEWS };
