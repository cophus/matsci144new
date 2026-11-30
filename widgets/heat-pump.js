// heat-pump.js
// AnyWidget: a vapor-compression heat pump with a real refrigerant (R-134a or
// propane), drawn on linked T-s and P-h diagrams. The user sets the heat
// source and heat sink temperatures, the temperature difference across each
// heat exchanger, and the compressor isentropic efficiency. Readouts give the
// COP against the Carnot COP, the second-law efficiency, and a bar that splits
// the work per joule of heat delivered into the minimum work and the lost
// work in each device. Drag the evaporator or condenser line on the T-s
// diagram to move the source or sink temperature. Static widget.
//
// Cycle: 1 saturated vapor at T_evap, 2 compressor outlet at P_sat(T_cond)
// with h2 = h1 + (h2s - h1)/eta_s, 3 saturated liquid at T_cond, 4 after the
// valve with h4 = h3. COP = (h2 - h3)/(h2 - h1).
// Properties: saturation data from the NIST Chemistry WebBook (SRD 69), the
// same tables as scripts/figures/nist/. Superheated vapor is the NIST
// saturated vapor at the same pressure plus Peng-Robinson departure
// differences and an ideal-gas heat capacity c0 + c1 T fitted to the NIST
// isobar at 45 C condensing (h within 0.4 kJ/kg, s within 0.0011 kJ/(kg K)).
//
//   :::{anywidget} ../../widgets/heat-pump.js
//   :::

const R = 8.314462618;
// NIST saturation rows: T (K), P (MPa), h_l, s_l, h_v, s_v (kJ/kg, kJ/(kg K))
const SAT = {
"r134a": [[230.0, 0.043287, 144.198, 0.77859, 372.004, 1.76905],[231.0, 0.0456863, 145.449, 0.78401, 372.639, 1.76752],[232.0, 0.0481918, 146.701, 0.78942, 373.273, 1.76602],[233.0, 0.050807, 147.956, 0.7948, 373.908, 1.76455],[234.0, 0.0535352, 149.212, 0.80018, 374.542, 1.76312],[235.0, 0.0563801, 150.47, 0.80553, 375.175, 1.76172],[236.0, 0.0593452, 151.73, 0.81087, 375.808, 1.76036],[237.0, 0.062434, 152.992, 0.8162, 376.441, 1.75902],[238.0, 0.0656504, 154.255, 0.82151, 377.073, 1.75772],[239.0, 0.0689981, 155.52, 0.8268, 377.704, 1.75644],[240.0, 0.0724808, 156.788, 0.83208, 378.335, 1.7552],[241.0, 0.0761024, 158.057, 0.83735, 378.966, 1.75399],[242.0, 0.0798668, 159.328, 0.8426, 379.595, 1.7528],[243.0, 0.083778, 160.601, 0.84784, 380.224, 1.75164],[244.0, 0.0878401, 161.876, 0.85306, 380.852, 1.75051],[245.0, 0.0920571, 163.153, 0.85828, 381.479, 1.7494],[246.0, 0.0964331, 164.432, 0.86347, 382.106, 1.74832],[247.0, 0.100972, 165.713, 0.86865, 382.731, 1.74727],[248.0, 0.105679, 166.996, 0.87382, 383.355, 1.74624],[249.0, 0.110557, 168.281, 0.87898, 383.979, 1.74524],[250.0, 0.115612, 169.568, 0.88413, 384.601, 1.74426],[251.0, 0.120847, 170.857, 0.88926, 385.222, 1.7433],[252.0, 0.126267, 172.148, 0.89438, 385.842, 1.74237],[253.0, 0.131877, 173.442, 0.89948, 386.461, 1.74146],[254.0, 0.13768, 174.737, 0.90458, 387.079, 1.74057],[255.0, 0.143682, 176.035, 0.90966, 387.695, 1.7397],[256.0, 0.149888, 177.335, 0.91473, 388.31, 1.73885],[257.0, 0.156301, 178.637, 0.91979, 388.924, 1.73802],[258.0, 0.162927, 179.942, 0.92483, 389.536, 1.73721],[259.0, 0.169771, 181.249, 0.92987, 390.147, 1.73643],[260.0, 0.176837, 182.558, 0.93489, 390.756, 1.73566],[261.0, 0.18413, 183.869, 0.93991, 391.364, 1.7349],[262.0, 0.191655, 185.183, 0.94491, 391.97, 1.73417],[263.0, 0.199418, 186.499, 0.9499, 392.574, 1.73346],[264.0, 0.207423, 187.818, 0.95488, 393.177, 1.73276],[265.0, 0.215675, 189.139, 0.95985, 393.778, 1.73208],[266.0, 0.224179, 190.462, 0.96481, 394.377, 1.73141],[267.0, 0.232941, 191.788, 0.96976, 394.974, 1.73076],[268.0, 0.241965, 193.117, 0.9747, 395.569, 1.73012],[269.0, 0.251258, 194.448, 0.97964, 396.163, 1.72951],[270.0, 0.260824, 195.782, 0.98456, 396.754, 1.7289],[271.0, 0.270668, 197.118, 0.98947, 397.343, 1.72831],[272.0, 0.280797, 198.457, 0.99437, 397.931, 1.72773],[273.0, 0.291215, 199.799, 0.99927, 398.516, 1.72717],[274.0, 0.301928, 201.143, 1.00415, 399.098, 1.72662],[275.0, 0.312941, 202.49, 1.00903, 399.679, 1.72608],[276.0, 0.32426, 203.84, 1.0139, 400.257, 1.72555],[277.0, 0.335891, 205.193, 1.01876, 400.833, 1.72504],[278.0, 0.347838, 206.549, 1.02361, 401.406, 1.72454],[279.0, 0.360109, 207.907, 1.02845, 401.977, 1.72404],[280.0, 0.372708, 209.269, 1.03329, 402.545, 1.72356],[281.0, 0.385641, 210.633, 1.03812, 403.111, 1.72309],[282.0, 0.398915, 212.001, 1.04294, 403.674, 1.72263],[283.0, 0.412534, 213.371, 1.04775, 404.234, 1.72218],[284.0, 0.426505, 214.745, 1.05256, 404.791, 1.72173],[285.0, 0.440833, 216.122, 1.05736, 405.346, 1.7213],[286.0, 0.455526, 217.502, 1.06215, 405.897, 1.72087],[287.0, 0.470587, 218.885, 1.06694, 406.446, 1.72046],[288.0, 0.486025, 220.272, 1.07172, 406.991, 1.72005],[289.0, 0.501844, 221.662, 1.07649, 407.533, 1.71964],[290.0, 0.518051, 223.056, 1.08126, 408.072, 1.71925],[291.0, 0.534652, 224.452, 1.08602, 408.608, 1.71886],[292.0, 0.551652, 225.853, 1.09078, 409.14, 1.71847],[293.0, 0.56906, 227.257, 1.09553, 409.669, 1.7181],[294.0, 0.586879, 228.664, 1.10027, 410.194, 1.71772],[295.0, 0.605118, 230.076, 1.10502, 410.716, 1.71736],[296.0, 0.623782, 231.491, 1.10975, 411.234, 1.71699],[297.0, 0.642878, 232.909, 1.11448, 411.747, 1.71663],[298.0, 0.662412, 234.332, 1.11921, 412.258, 1.71628],[299.0, 0.68239, 235.759, 1.12394, 412.764, 1.71593],[300.0, 0.70282, 237.189, 1.12866, 413.265, 1.71558],[301.0, 0.723707, 238.624, 1.13337, 413.763, 1.71523],[302.0, 0.745058, 240.063, 1.13808, 414.256, 1.71489],[303.0, 0.766881, 241.506, 1.14279, 414.745, 1.71454],[304.0, 0.789181, 242.953, 1.1475, 415.23, 1.7142],[305.0, 0.811966, 244.404, 1.1522, 415.709, 1.71386],[306.0, 0.835241, 245.861, 1.15691, 416.184, 1.71352],[307.0, 0.859015, 247.321, 1.16161, 416.654, 1.71318],[308.0, 0.883294, 248.786, 1.1663, 417.119, 1.71284],[309.0, 0.908085, 250.256, 1.171, 417.579, 1.7125],[310.0, 0.933394, 251.731, 1.17569, 418.033, 1.71215],[311.0, 0.95923, 253.211, 1.18039, 418.482, 1.71181],[312.0, 0.985599, 254.695, 1.18508, 418.926, 1.71146],[313.0, 1.01251, 256.185, 1.18977, 419.363, 1.71111],[314.0, 1.03996, 257.68, 1.19446, 419.795, 1.71075],[315.0, 1.06798, 259.181, 1.19916, 420.22, 1.71039],[316.0, 1.09655, 260.686, 1.20385, 420.64, 1.71003],[317.0, 1.12569, 262.198, 1.20854, 421.052, 1.70966],[318.0, 1.15541, 263.715, 1.21324, 421.458, 1.70929],[319.0, 1.18572, 265.238, 1.21794, 421.858, 1.70891],[320.0, 1.21662, 266.767, 1.22263, 422.25, 1.70852],[321.0, 1.24812, 268.301, 1.22734, 422.635, 1.70813],[322.0, 1.28022, 269.843, 1.23204, 423.012, 1.70772],[323.0, 1.31294, 271.39, 1.23675, 423.382, 1.70731],[324.0, 1.34629, 272.945, 1.24146, 423.744, 1.70689],[325.0, 1.38026, 274.506, 1.24617, 424.097, 1.70645],[326.0, 1.41488, 276.074, 1.25089, 424.442, 1.70601],[327.0, 1.45015, 277.649, 1.25562, 424.778, 1.70555],[328.0, 1.48607, 279.231, 1.26035, 425.104, 1.70508],[329.0, 1.52265, 280.821, 1.26508, 425.422, 1.7046],[330.0, 1.55991, 282.419, 1.26983, 425.729, 1.7041],[331.0, 1.59785, 284.024, 1.27458, 426.027, 1.70359],[332.0, 1.63649, 285.638, 1.27934, 426.313, 1.70306],[333.0, 1.67582, 287.26, 1.2841, 426.589, 1.70251],[334.0, 1.71586, 288.892, 1.28888, 426.853, 1.70194],[335.0, 1.75662, 290.532, 1.29367, 427.106, 1.70135],[336.0, 1.79811, 292.181, 1.29847, 427.346, 1.70074],[337.0, 1.84034, 293.841, 1.30328, 427.573, 1.70011],[338.0, 1.88331, 295.51, 1.3081, 427.786, 1.69945],[339.0, 1.92704, 297.19, 1.31293, 427.986, 1.69876],[340.0, 1.97153, 298.881, 1.31779, 428.171, 1.69805],[341.0, 2.01681, 300.583, 1.32265, 428.341, 1.69731],[342.0, 2.06287, 302.296, 1.32754, 428.494, 1.69654],[343.0, 2.10972, 304.022, 1.33244, 428.631, 1.69573],[344.0, 2.15739, 305.761, 1.33736, 428.749, 1.69488],[345.0, 2.20588, 307.513, 1.3423, 428.849, 1.694],[346.0, 2.2552, 309.279, 1.34727, 428.929, 1.69308],[347.0, 2.30537, 311.06, 1.35226, 428.989, 1.69211],[348.0, 2.35639, 312.857, 1.35728, 429.026, 1.6911],[349.0, 2.40828, 314.67, 1.36233, 429.04, 1.69004],[350.0, 2.46105, 316.5, 1.36741, 429.029, 1.68892],[351.0, 2.51472, 318.348, 1.37252, 428.992, 1.68774],[352.0, 2.56929, 320.216, 1.37767, 428.926, 1.6865],[353.0, 2.62479, 322.105, 1.38286, 428.83, 1.6852],[354.0, 2.68123, 324.016, 1.38809, 428.702, 1.68381],[355.0, 2.73862, 325.951, 1.39337, 428.539, 1.68235],[356.0, 2.79699, 327.911, 1.39871, 428.337, 1.6808],[357.0, 2.85633, 329.9, 1.4041, 428.095, 1.67915],[358.0, 2.91669, 331.919, 1.40956, 427.807, 1.6774],[359.0, 2.97806, 333.971, 1.41509, 427.47, 1.67553],[360.0, 3.04049, 336.059, 1.4207, 427.079, 1.67353],[361.0, 3.10397, 338.189, 1.4264, 426.627, 1.67138],[362.0, 3.16854, 340.363, 1.43221, 426.108, 1.66907],[363.0, 3.23423, 342.589, 1.43813, 425.512, 1.66657],[364.0, 3.30105, 344.874, 1.4442, 424.828, 1.66385],[365.0, 3.36904, 347.227, 1.45043, 424.044, 1.66088],[366.0, 3.43823, 349.659, 1.45685, 423.14, 1.65762],[367.0, 3.50866, 352.189, 1.46351, 422.093, 1.65398],[368.0, 3.58036, 354.837, 1.47047, 420.87, 1.6499],[369.0, 3.65339, 357.637, 1.47781, 419.424, 1.64525],[370.0, 3.72781, 360.642, 1.48567, 417.68, 1.63983],[370.1, 3.73533, 360.957, 1.48649, 417.485, 1.63923],[370.2, 3.74286, 361.274, 1.48732, 417.286, 1.63862],[370.3, 3.75041, 361.595, 1.48816, 417.082, 1.63801],[370.4, 3.75798, 361.919, 1.48901, 416.874, 1.63737],[370.5, 3.76556, 362.247, 1.48986, 416.66, 1.63673],[370.6, 3.77315, 362.578, 1.49073, 416.442, 1.63607],[370.7, 3.78076, 362.912, 1.4916, 416.218, 1.6354],[370.8, 3.78839, 363.251, 1.49249, 415.989, 1.63472],[370.9, 3.79603, 363.594, 1.49339, 415.753, 1.63402],[371.0, 3.80369, 363.941, 1.49429, 415.512, 1.6333],[371.1, 3.81136, 364.293, 1.49521, 415.264, 1.63256],[371.2, 3.81905, 364.649, 1.49614, 415.009, 1.63181],[371.3, 3.82675, 365.01, 1.49709, 414.747, 1.63104],[371.4, 3.83447, 365.377, 1.49805, 414.478, 1.63025],[371.5, 3.84221, 365.75, 1.49902, 414.2, 1.62944],[371.6, 3.84996, 366.129, 1.50001, 413.914, 1.6286],[371.7, 3.85773, 366.514, 1.50102, 413.618, 1.62774],[371.8, 3.86551, 366.906, 1.50204, 413.313, 1.62686],[371.9, 3.87332, 367.306, 1.50309, 412.998, 1.62595],[372.0, 3.88114, 367.714, 1.50415, 412.671, 1.62501],[372.1, 3.88897, 368.13, 1.50524, 412.332, 1.62403],[372.2, 3.89683, 368.556, 1.50635, 411.98, 1.62302],[372.3, 3.9047, 368.991, 1.50749, 411.614, 1.62198],[372.4, 3.91259, 369.439, 1.50866, 411.233, 1.62089],[372.5, 3.9205, 369.898, 1.50987, 410.835, 1.61976],[372.6, 3.92843, 370.371, 1.5111, 410.418, 1.61858],[372.7, 3.93637, 370.859, 1.51238, 409.98, 1.61735],[372.8, 3.94434, 371.363, 1.5137, 409.52, 1.61606],[372.9, 3.95232, 371.887, 1.51508, 409.034, 1.61469],[373.0, 3.96033, 372.432, 1.5165, 408.519, 1.61325],[373.1, 3.96835, 373.002, 1.518, 407.971, 1.61173],[373.2, 3.9764, 373.601, 1.51957, 407.384, 1.6101],[373.3, 3.98447, 374.234, 1.52123, 406.752, 1.60834],[373.4, 3.99256, 374.908, 1.52301, 406.066, 1.60645],[373.5, 4.00067, 375.632, 1.52491, 405.314, 1.60438],[373.6, 4.00881, 376.42, 1.52698, 404.479, 1.60209],[373.7, 4.01697, 377.29, 1.52928, 403.537, 1.59951],[373.8, 4.02516, 378.275, 1.53188, 402.45, 1.59655],[373.9, 4.03338, 379.428, 1.53493, 401.15, 1.59302],[374.0, 4.04164, 380.857, 1.53871, 399.506, 1.58857],[374.1, 4.04993, 382.85, 1.544, 397.181, 1.58231],[374.2, 4.05827, 387.137, 1.55542, 392.261, 1.56911]],
"r290": [[230.0, 0.0967755, 98.027, 0.59698, 524.705, 2.4521],[231.0, 0.101163, 100.275, 0.60669, 525.904, 2.44924],[232.0, 0.105704, 102.527, 0.61639, 527.102, 2.44645],[233.0, 0.110402, 104.784, 0.62606, 528.299, 2.44372],[234.0, 0.115261, 107.046, 0.63571, 529.495, 2.44105],[235.0, 0.120285, 109.313, 0.64534, 530.69, 2.43843],[236.0, 0.125477, 111.585, 0.65495, 531.883, 2.43588],[237.0, 0.13084, 113.861, 0.66454, 533.076, 2.43338],[238.0, 0.136379, 116.143, 0.6741, 534.268, 2.43093],[239.0, 0.142098, 118.43, 0.68365, 535.458, 2.42854],[240.0, 0.148, 120.722, 0.69318, 536.647, 2.4262],[241.0, 0.154089, 123.019, 0.70268, 537.835, 2.42391],[242.0, 0.160369, 125.321, 0.71217, 539.021, 2.42168],[243.0, 0.166844, 127.628, 0.72164, 540.206, 2.41949],[244.0, 0.173518, 129.941, 0.73109, 541.389, 2.41735],[245.0, 0.180394, 132.26, 0.74052, 542.571, 2.41526],[246.0, 0.187478, 134.583, 0.74994, 543.751, 2.41322],[247.0, 0.194773, 136.913, 0.75933, 544.929, 2.41122],[248.0, 0.202283, 139.248, 0.76871, 546.105, 2.40927],[249.0, 0.210011, 141.588, 0.77807, 547.279, 2.40736],[250.0, 0.217963, 143.934, 0.78742, 548.452, 2.40549],[251.0, 0.226143, 146.286, 0.79675, 549.622, 2.40367],[252.0, 0.234554, 148.644, 0.80607, 550.791, 2.40189],[253.0, 0.2432, 151.008, 0.81537, 551.957, 2.40015],[254.0, 0.252087, 153.378, 0.82465, 553.121, 2.39844],[255.0, 0.261218, 155.753, 0.83392, 554.282, 2.39678],[256.0, 0.270597, 158.135, 0.84318, 555.441, 2.39515],[257.0, 0.280229, 160.523, 0.85242, 556.598, 2.39357],[258.0, 0.290117, 162.917, 0.86165, 557.752, 2.39201],[259.0, 0.300268, 165.318, 0.87086, 558.904, 2.3905],[260.0, 0.310683, 167.725, 0.88006, 560.053, 2.38902],[261.0, 0.321369, 170.138, 0.88925, 561.199, 2.38757],[262.0, 0.33233, 172.558, 0.89843, 562.342, 2.38615],[263.0, 0.343569, 174.984, 0.90759, 563.482, 2.38477],[264.0, 0.355092, 177.417, 0.91674, 564.619, 2.38342],[265.0, 0.366902, 179.857, 0.92588, 565.753, 2.3821],[266.0, 0.379005, 182.303, 0.93502, 566.884, 2.38081],[267.0, 0.391404, 184.756, 0.94413, 568.011, 2.37955],[268.0, 0.404105, 187.217, 0.95324, 569.135, 2.37831],[269.0, 0.417112, 189.684, 0.96234, 570.255, 2.37711],[270.0, 0.430428, 192.158, 0.97143, 571.372, 2.37593],[271.0, 0.44406, 194.64, 0.98051, 572.485, 2.37477],[272.0, 0.458012, 197.129, 0.98958, 573.595, 2.37365],[273.0, 0.472287, 199.625, 0.99864, 574.7, 2.37254],[274.0, 0.486892, 202.129, 1.00769, 575.801, 2.37146],[275.0, 0.501829, 204.64, 1.01674, 576.899, 2.37041],[276.0, 0.517105, 207.158, 1.02578, 577.992, 2.36937],[277.0, 0.532724, 209.685, 1.03481, 579.08, 2.36836],[278.0, 0.548691, 212.219, 1.04383, 580.164, 2.36737],[279.0, 0.565009, 214.761, 1.05284, 581.244, 2.3664],[280.0, 0.581685, 217.311, 1.06185, 582.319, 2.36545],[281.0, 0.598722, 219.869, 1.07085, 583.389, 2.36452],[282.0, 0.616126, 222.436, 1.07985, 584.454, 2.3636],[283.0, 0.633902, 225.01, 1.08884, 585.513, 2.36271],[284.0, 0.652054, 227.593, 1.09783, 586.568, 2.36183],[285.0, 0.670587, 230.185, 1.10681, 587.617, 2.36096],[286.0, 0.689505, 232.785, 1.11579, 588.661, 2.36011],[287.0, 0.708815, 235.394, 1.12476, 589.699, 2.35928],[288.0, 0.728521, 238.011, 1.13373, 590.731, 2.35846],[289.0, 0.748627, 240.638, 1.1427, 591.758, 2.35765],[290.0, 0.769139, 243.273, 1.15166, 592.778, 2.35685],[291.0, 0.790062, 245.918, 1.16062, 593.792, 2.35607],[292.0, 0.8114, 248.572, 1.16958, 594.799, 2.35529],[293.0, 0.833159, 251.235, 1.17854, 595.8, 2.35453],[294.0, 0.855344, 253.908, 1.18749, 596.794, 2.35377],[295.0, 0.87796, 256.591, 1.19645, 597.78, 2.35303],[296.0, 0.901012, 259.283, 1.2054, 598.76, 2.35229],[297.0, 0.924504, 261.985, 1.21436, 599.732, 2.35155],[298.0, 0.948443, 264.698, 1.22331, 600.697, 2.35083],[299.0, 0.972834, 267.421, 1.23227, 601.654, 2.3501],[300.0, 0.997681, 270.154, 1.24122, 602.603, 2.34939],[301.0, 1.02299, 272.898, 1.25018, 603.543, 2.34867],[302.0, 1.04877, 275.652, 1.25914, 604.475, 2.34796],[303.0, 1.07502, 278.417, 1.26811, 605.399, 2.34725],[304.0, 1.10174, 281.194, 1.27707, 606.313, 2.34654],[305.0, 1.12895, 283.982, 1.28604, 607.218, 2.34583],[306.0, 1.15665, 286.781, 1.29502, 608.114, 2.34512],[307.0, 1.18484, 289.592, 1.304, 609.0, 2.34441],[308.0, 1.21353, 292.415, 1.31298, 609.875, 2.3437],[309.0, 1.24273, 295.249, 1.32197, 610.741, 2.34298],[310.0, 1.27244, 298.097, 1.33097, 611.595, 2.34225],[311.0, 1.30266, 300.956, 1.33997, 612.439, 2.34152],[312.0, 1.33341, 303.829, 1.34898, 613.271, 2.34078],[313.0, 1.36468, 306.714, 1.358, 614.092, 2.34004],[314.0, 1.39649, 309.613, 1.36703, 614.9, 2.33928],[315.0, 1.42883, 312.525, 1.37607, 615.696, 2.33852],[316.0, 1.46172, 315.451, 1.38512, 616.479, 2.33774],[317.0, 1.49517, 318.391, 1.39418, 617.249, 2.33695],[318.0, 1.52916, 321.345, 1.40325, 618.004, 2.33614],[319.0, 1.56372, 324.314, 1.41233, 618.746, 2.33532],[320.0, 1.59885, 327.298, 1.42143, 619.473, 2.33448],[321.0, 1.63456, 330.298, 1.43055, 620.184, 2.33362],[322.0, 1.67085, 333.313, 1.43968, 620.88, 2.33274],[323.0, 1.70772, 336.345, 1.44882, 621.559, 2.33184],[324.0, 1.74519, 339.393, 1.45799, 622.221, 2.33091],[325.0, 1.78326, 342.458, 1.46717, 622.866, 2.32996],[326.0, 1.82193, 345.54, 1.47637, 623.492, 2.32898],[327.0, 1.86122, 348.641, 1.48559, 624.099, 2.32797],[328.0, 1.90113, 351.76, 1.49484, 624.686, 2.32693],[329.0, 1.94167, 354.898, 1.50411, 625.253, 2.32586],[330.0, 1.98284, 358.055, 1.51341, 625.797, 2.32475],[331.0, 2.02465, 361.232, 1.52273, 626.319, 2.3236],[332.0, 2.06711, 364.431, 1.53208, 626.818, 2.3224],[333.0, 2.11023, 367.651, 1.54146, 627.291, 2.32116],[334.0, 2.154, 370.893, 1.55088, 627.739, 2.31988],[335.0, 2.19846, 374.158, 1.56032, 628.159, 2.31854],[336.0, 2.24358, 377.447, 1.56981, 628.551, 2.31714],[337.0, 2.2894, 380.76, 1.57933, 628.913, 2.31569],[338.0, 2.33591, 384.1, 1.5889, 629.243, 2.31417],[339.0, 2.38312, 387.467, 1.59851, 629.539, 2.31259],[340.0, 2.43105, 390.861, 1.60817, 629.801, 2.31093],[341.0, 2.47969, 394.285, 1.61787, 630.025, 2.30919],[342.0, 2.52907, 397.739, 1.62763, 630.21, 2.30737],[343.0, 2.57918, 401.226, 1.63745, 630.354, 2.30546],[344.0, 2.63004, 404.746, 1.64733, 630.453, 2.30346],[345.0, 2.68165, 408.302, 1.65728, 630.506, 2.30135],[346.0, 2.73403, 411.896, 1.6673, 630.509, 2.29913],[347.0, 2.78719, 415.53, 1.6774, 630.459, 2.29679],[348.0, 2.84114, 419.206, 1.68758, 630.352, 2.29432],[349.0, 2.89589, 422.927, 1.69785, 630.185, 2.29172],[350.0, 2.95144, 426.696, 1.70822, 629.952, 2.28896],[351.0, 3.00782, 430.517, 1.71871, 629.649, 2.28603],[352.0, 3.06503, 434.394, 1.72931, 629.269, 2.28293],[353.0, 3.1231, 438.331, 1.74004, 628.806, 2.27963],[354.0, 3.18202, 442.334, 1.75091, 628.252, 2.2761],[355.0, 3.24182, 446.408, 1.76195, 627.598, 2.27234],[356.0, 3.30251, 450.562, 1.77316, 626.833, 2.26831],[357.0, 3.36411, 454.804, 1.78458, 625.944, 2.26397],[358.0, 3.42663, 459.145, 1.79624, 624.916, 2.25928],[359.0, 3.4901, 463.597, 1.80815, 623.73, 2.25421],[360.0, 3.55454, 468.176, 1.82037, 622.363, 2.24867],[361.0, 3.61996, 472.904, 1.83296, 620.784, 2.2426],[362.0, 3.6864, 477.806, 1.84598, 618.955, 2.23589],[363.0, 3.75388, 482.92, 1.85952, 616.824, 2.2284],[364.0, 3.82244, 488.295, 1.87373, 614.317, 2.21995],[365.0, 3.89211, 494.009, 1.88881, 611.327, 2.21023],[366.0, 3.96294, 500.179, 1.90507, 607.685, 2.1988],[367.0, 4.03499, 507.021, 1.92309, 603.094, 2.18488],[368.0, 4.10834, 514.982, 1.94408, 596.942, 2.1668],[369.0, 4.18313, 525.405, 1.97164, 587.454, 2.13979]]
};

const FLUIDS = {
  r134a: { name: "R-134a", Tc: 374.21, Pc: 4.0593e6, w: 0.32684, M: 102.03e-3,
    c: [1.05595, -0.000166525], sat: SAT.r134a, sR: [0.75, 1.9], hR: [140, 490], PR: [0.4, 50] },
  r290: { name: "R-290 (propane)", Tc: 369.89, Pc: 4.2512e6, w: 0.1521, M: 44.096e-3,
    c: [1.29892, 0.00199451], sat: SAT.r290, sR: [0.5, 2.7], hR: [80, 720], PR: [0.9, 50] },
};

// saturation properties at T (K): linear in T, ln P linear in 1/T
function satAt(f, T) {
  const a = f.sat;
  let lo = 0, hi = a.length - 1;
  if (T <= a[0][0]) hi = 1; else if (T >= a[hi][0]) lo = hi - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (a[m][0] <= T) lo = m; else hi = m; }
  const p = a[lo], q = a[hi], t = (T - p[0]) / (q[0] - p[0]);
  const u = (1 / T - 1 / p[0]) / (1 / q[0] - 1 / p[0]);
  const L = j => p[j] + t * (q[j] - p[j]);
  return { T, P: Math.exp(Math.log(p[1]) + u * (Math.log(q[1]) - Math.log(p[1]))),
    hl: L(2), sl: L(3), hv: L(4), sv: L(5) };
}

// largest real root of Z^3 + a2 Z^2 + a1 Z + a0 = 0
function cubicMax(a2, a1, a0) {
  const q = (3 * a1 - a2 * a2) / 9, r = (9 * a2 * a1 - 27 * a0 - 2 * a2 * a2 * a2) / 54;
  const D = q * q * q + r * r;
  if (D > 0) {
    const sD = Math.sqrt(D);
    return Math.cbrt(r + sD) + Math.cbrt(r - sD) - a2 / 3;
  }
  const th = Math.acos(Math.max(-1, Math.min(1, r / Math.sqrt(-q * q * q))));
  return 2 * Math.sqrt(-q) * Math.cos(th / 3) - a2 / 3;
}
// Peng-Robinson residual enthalpy and entropy of the vapor root, kJ/kg and kJ/(kg K)
function prDep(f, T, P) {
  const k = 0.37464 + 1.54226 * f.w - 0.26992 * f.w * f.w;
  const ac = 0.45724 * R * R * f.Tc * f.Tc / f.Pc, b = 0.07780 * R * f.Tc / f.Pc;
  const sa = 1 + k * (1 - Math.sqrt(T / f.Tc)), a = ac * sa * sa;
  const dadT = -ac * k * sa / Math.sqrt(T * f.Tc);
  const A = a * P / (R * T) ** 2, B = b * P / (R * T);
  const Z = cubicMax(-(1 - B), A - 3 * B * B - 2 * B, -(A * B - B * B - B * B * B));
  const Lg = Math.log((Z + (1 + Math.SQRT2) * B) / (Z + (1 - Math.SQRT2) * B));
  const H = R * T * (Z - 1) + (T * dadT - a) / (2 * Math.SQRT2 * b) * Lg;
  const S = R * Math.log(Z - B) + dadT / (2 * Math.SQRT2 * b) * Lg;
  return [H / f.M / 1000, S / f.M / 1000];
}
// superheated vapor on the isobar through saturated vapor at Tsat (K)
function vaporLine(f, Tsat) {
  const st = satAt(f, Tsat), P = st.P * 1e6;
  const [H0, S0] = prDep(f, Tsat, P);
  const [c0, c1] = f.c;
  const hs = T => {
    const [H, S] = prDep(f, T, P);
    return [st.hv + c0 * (T - Tsat) + 0.5 * c1 * (T * T - Tsat * Tsat) + H - H0,
      st.sv + c0 * Math.log(T / Tsat) + c1 * (T - Tsat) + S - S0];
  };
  // temperature at which property j (0 = h, 1 = s) reaches v
  const solve = (j, v) => {
    let lo = Tsat, hi = Tsat + 250;
    for (let i = 0; i < 70; i++) { const m = 0.5 * (lo + hi); if (hs(m)[j] < v) lo = m; else hi = m; }
    return 0.5 * (lo + hi);
  };
  return { st, hs, solve };
}

// the full cycle; temperatures in K
function cycle({ fluid = "r134a", Tsrc, Tsnk, dT = 10, eta = 0.75 }) {
  const f = FLUIDS[fluid];
  const Te = Tsrc - dT, Tk = Tsnk + dT;
  if (!(Tk > Te)) return null;
  const s1t = satAt(f, Te), V = vaporLine(f, Tk), s3t = V.st;
  const h1 = s1t.hv, s1 = s1t.sv, P1 = s1t.P, P2 = s3t.P;
  let h2s, T2s;
  if (s1 > s3t.sv) { T2s = V.solve(1, s1); h2s = V.hs(T2s)[0]; }
  else { const x = (s1 - s3t.sl) / (s3t.sv - s3t.sl); h2s = s3t.hl + x * (s3t.hv - s3t.hl); T2s = Tk; }
  const wIn = (h2s - h1) / eta, h2 = h1 + wIn;
  const T2 = h2 > s3t.hv ? V.solve(0, h2) : Tk;
  const s2 = h2 > s3t.hv ? V.hs(T2)[1] : s3t.sl + (h2 - s3t.hl) / (s3t.hv - s3t.hl) * (s3t.sv - s3t.sl);
  const h3 = s3t.hl, s3 = s3t.sl, h4 = h3;
  const x4 = (h4 - s1t.hl) / (s1t.hv - s1t.hl), s4 = s1t.sl + x4 * (s1t.sv - s1t.sl);
  const qC = h1 - h4, qH = h2 - h3;
  const T0 = Tsrc;
  const lost = {
    comp: T0 * (s2 - s1), valve: T0 * (s4 - s3),
    cond: T0 * ((s3 - s2) + qH / Tsnk), evap: T0 * ((s1 - s4) - qC / Tsrc),
  };
  const wMin = qH * (1 - Tsrc / Tsnk);
  const COP = qH / wIn, COPc = Tsnk / (Tsnk - Tsrc);
  return { f, Te, Tk, P1, P2, h1, s1, h2s, T2s, h2, T2, s2, h3, s3, h4, s4, x4, qC, qH, wIn, wMin, lost,
    COP, COPc, COPref: Tk / (Tk - Te), COPs: (h2s - h3) / (h2s - h1), etaII: COP / COPc, V };
}

const PRESETS_SRC = [["ground 10 °C", 10], ["air 0 °C", 0], ["air −10 °C", -10]];
const PRESETS_SNK = [["floor heating 35 °C", 35], ["radiators 55 °C", 55]];

function render({ model, el }) {
  const prev = el._hpState;
  if (el._hpCleanup) el._hpCleanup();
  el.replaceChildren();
  const uid = "hp" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { --w-panel:#fff; --w-fg:#1a1a1a; --w-muted:#777; --w-border:#d8d5d0;
  --w-accent:rgb(204,0,0); font-family:system-ui,sans-serif; color:var(--w-fg);
  display:block; margin-bottom:30px; font-size:13px; }
.${uid}.w-dark { --w-panel:#221f1e; --w-fg:#eee; --w-muted:#999; --w-border:#3a3735;
  --w-accent:rgb(255,63,63); }
.${uid} canvas { background:var(--w-panel); border:1px solid var(--w-border);
  border-radius:8px; display:block; width:100%; touch-action:none; }
.${uid} .w-row { display:flex; gap:10px; flex-wrap:wrap; }
.${uid} .w-row > div { flex:1 1 300px; min-width:260px; }
.${uid} .w-btns { display:flex; gap:5px; flex-wrap:wrap; margin-top:10px; align-items:center; }
.${uid} .w-btns span { color:var(--w-muted); margin:0 3px 0 6px; }
.${uid} .w-btns span:first-child { margin-left:0; }
.${uid} button { font:inherit; font-size:12.5px; padding:3px 9px; border-radius:5px; cursor:pointer;
  background:var(--w-panel); color:var(--w-fg); border:1px solid var(--w-border); }
.${uid} button.on { border-color:var(--w-accent); color:var(--w-accent); }
.${uid} .w-ctrl { display:grid; grid-template-columns:repeat(auto-fit, minmax(200px, 1fr));
  gap:6px 16px; margin-top:10px; color:var(--w-muted); }
.${uid} .w-ctrl label b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} input[type=range] { width:100%; accent-color:var(--w-accent); margin:2px 0 0 0; }
.${uid} .w-leg { display:flex; flex-wrap:wrap; gap:2px 14px; margin-top:6px; color:var(--w-muted); font-size:12.5px; }
.${uid} .w-leg i { display:inline-block; width:10px; height:10px; border-radius:2px; margin-right:5px; vertical-align:-1px; }
.${uid} .w-leg b { color:var(--w-fg); font-weight:600; font-variant-numeric:tabular-nums; }
.${uid} .w-box { background:var(--w-panel); border:1px solid var(--w-border); border-radius:6px;
  padding:7px 10px; margin-top:10px; line-height:1.7; color:var(--w-muted);
  display:grid; grid-template-columns:repeat(auto-fit, minmax(240px, 1fr)); gap:0 16px; }
.${uid} .w-box b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; white-space:nowrap; }
.${uid} .w-box .w-big { color:var(--w-accent); }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.innerHTML = `
<div class="w-row">
  <div><canvas class="w-ts" height="330" style="cursor:ns-resize"></canvas></div>
  <div><canvas class="w-ph" height="330"></canvas></div>
</div>
<canvas class="w-bar" height="74" style="margin-top:10px"></canvas>
<div class="w-leg"></div>
<div class="w-btns w-b1"><span>refrigerant</span></div>
<div class="w-btns w-b2"><span>heat source</span></div>
<div class="w-ctrl">
  <label>heat source T<sub>source</sub> <b class="w-v1"></b>
    <input class="w-i1" type="range" min="-20" max="20" step="1"></label>
  <label>heat sink T<sub>sink</sub> <b class="w-v2"></b>
    <input class="w-i2" type="range" min="25" max="65" step="1"></label>
  <label>heat exchanger temperature difference ΔT <b class="w-v3"></b>
    <input class="w-i3" type="range" min="0" max="20" step="1"></label>
  <label>compressor isentropic efficiency η<sub>s</sub> <b class="w-v4"></b>
    <input class="w-i4" type="range" min="0.5" max="1" step="0.01"></label>
</div>
<div class="w-box">
  <span>COP<sub>HP</sub> = q<sub>H</sub>/w<sub>in</sub> <b class="w-cop w-big"></b></span>
  <span>Carnot COP, source to sink <b class="w-copc"></b></span>
  <span>second-law efficiency η<sub>II</sub> <b class="w-eta"></b></span>
  <span>Carnot COP, refrigerant temperatures <b class="w-copr"></b></span>
  <span>pressures <b class="w-p"></b></span>
  <span>compressor outlet T<sub>2</sub> <b class="w-t2"></b></span>
  <span>vapor fraction after the valve x<sub>4</sub> <b class="w-x4"></b></span>
  <span>q<sub>C</sub>, w<sub>in</sub>, q<sub>H</sub> <b class="w-q"></b></span>
</div>`;
  el.appendChild(style);
  el.appendChild(root);
  const cap = document.createElement("div");
  cap.style.cssText = "margin:10px 2px 0 2px; font-size:13.5px; line-height:1.5; color:var(--w-muted);";
  cap.innerHTML = "<b style='color:var(--w-fg)'>Vapor-compression heat pump.</b> One kilogram of refrigerant runs the cycle on T-s and P-h diagrams built from NIST saturation data. " +
    "Blue: evaporation, 4 to 1. Gold: compression, 1 to 2, with the isentropic outlet 2s as an open circle. Red: cooling and condensation, 2 to 3. Dashed: throttling, 3 to 4. Gray: the saturation dome. Dotted: the heat source and heat sink temperatures. " +
    "The bar splits the work per joule of heat delivered into the minimum work and the lost work in each device, on a scale where an electric resistance heater uses 1 J. Drag the blue or red line on the T-s diagram to move the source or sink.";
  root.appendChild(cap);

  const cTS = root.querySelector(".w-ts"), cPH = root.querySelector(".w-ph"), cBar = root.querySelector(".w-bar");
  const ins = [1, 2, 3, 4].map(i => root.querySelector(".w-i" + i));
  const st = prev || { fluid: "r134a", src: 0, snk: 35, dT: 10, eta: 0.75 };
  el._hpState = st;
  const keys = ["src", "snk", "dT", "eta"];
  const syncInputs = () => keys.forEach((k, i) => { ins[i].value = st[k]; });
  syncInputs();
  const mkBtn = (box, label, on) => {
    const b = document.createElement("button");
    b.textContent = label; b.onclick = () => { on(); syncInputs(); draw(); };
    root.querySelector(box).appendChild(b); return b;
  };
  const fBtns = Object.entries(FLUIDS).map(([key, f]) => [key, mkBtn(".w-b1", f.name, () => { st.fluid = key; })]);
  const sBtns = PRESETS_SRC.map(([n, v]) => [v, mkBtn(".w-b2", n, () => { st.src = v; })]);
  const sp = document.createElement("span"); sp.textContent = "heat sink"; root.querySelector(".w-b2").appendChild(sp);
  const kBtns = PRESETS_SNK.map(([n, v]) => [v, mkBtn(".w-b2", n, () => { st.snk = v; })]);

  const dark = () => document.documentElement.classList.contains("dark");
  let isD = dark();
  const obs = new MutationObserver(() => { isD = dark(); draw(); });
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });

  function colors() {
    return {
      acc: isD ? "rgb(255,63,63)" : "rgb(204,0,0)",
      blue: isD ? "rgb(90,160,255)" : "rgb(40,110,200)",
      gold: isD ? "rgb(232,180,50)" : "rgb(196,140,0)",
      gray: isD ? "#777" : "#aaa", valve: isD ? "#8a8a8a" : "#9a9a9a",
      fg: isD ? "#ddd" : "#333", mut: isD ? "#999" : "#777",
      grid: isD ? "#333" : "#eee", panel: isD ? "#221f1e" : "#fff",
      dome: isD ? "rgba(255,255,255,0.04)" : "rgba(0,0,0,0.035)",
    };
  }
  function setup(cv, h) {
    const dpr = window.devicePixelRatio || 1;
    const w = cv.clientWidth || 300;
    cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
    const g = cv.getContext("2d");
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, w, h);
    g.font = "12px system-ui";
    return [g, w];
  }
  function parts(g, txt, x, y, align) {
    g.textAlign = "left";
    const segs = [];
    txt.split(/(_\{[^}]*\})/).forEach(t => {
      if (!t) return;
      if (t.startsWith("_{")) segs.push([t.slice(2, -1), 9, 3]); else segs.push([t, 12, 0]);
    });
    let tw = 0;
    for (const [t, fs] of segs) { g.font = fs + "px system-ui"; tw += g.measureText(t).width; }
    let tx = align === "center" ? x - tw / 2 : align === "right" ? x - tw : x;
    for (const [t, fs, dy] of segs) { g.font = fs + "px system-ui"; g.fillText(t, tx, y + dy); tx += g.measureText(t).width; }
    g.font = "12px system-ui";
  }
  function axes(g, w, h, m, X, Y, xt, yt, xfmt, yfmt, xlab, ylab, k) {
    g.strokeStyle = k.grid; g.lineWidth = 1;
    for (const t of xt) { g.beginPath(); g.moveTo(X(t), m.t); g.lineTo(X(t), h - m.b); g.stroke(); }
    for (const t of yt) { g.beginPath(); g.moveTo(m.l, Y(t)); g.lineTo(w - m.r, Y(t)); g.stroke(); }
    g.fillStyle = k.mut; g.textAlign = "center";
    for (const t of xt) g.fillText(xfmt(t), X(t), h - m.b + 14);
    parts(g, xlab, m.l + (w - m.l - m.r) / 2, h - 5, "center");
    g.textAlign = "right";
    for (const t of yt) g.fillText(yfmt(t), m.l - 5, Y(t) + 4);
    g.save(); g.translate(12, m.t + (h - m.t - m.b) / 2); g.rotate(-Math.PI / 2);
    parts(g, ylab, 0, 0, "center"); g.restore();
    g.textAlign = "left";
  }
  const dot = (g, x, y, r, fill, ring) => {
    g.fillStyle = fill; g.beginPath(); g.arc(x, y, r, 0, 6.283); g.fill();
    if (ring) { g.strokeStyle = ring; g.lineWidth = 1.5; g.stroke(); }
  };
  const label = (g, txt, x, y, k) => {
    g.font = "600 12px system-ui"; g.fillStyle = k.fg; g.fillText(txt, x, y); g.font = "12px system-ui";
  };
  const geo = {};
  const C2K = 273.15;

  function draw() {
    root.classList.toggle("w-dark", isD);
    const k = colors();
    const f = FLUIDS[st.fluid];
    const c = cycle({ fluid: st.fluid, Tsrc: st.src + C2K, Tsnk: st.snk + C2K, dT: st.dT, eta: st.eta });
    const sat = f.sat;
    // superheated part of the condenser isobar, T from T2 down to T_cond
    const sup = [];
    if (c.h2 > c.V.st.hv) for (let i = 0; i <= 30; i++) {
      const T = c.Tk + (c.T2 - c.Tk) * i / 30, [h, s] = c.V.hs(T);
      sup.push([T, h, s]);
    }

    // ---------- T-s ----------
    {
      const h = 330, [g, w] = setup(cTS, h), m = { l: 46, r: 12, t: 12, b: 36 };
      const [s0, s1] = f.sR, TLO = -45, THI = 130;
      const X = v => m.l + (v - s0) / (s1 - s0) * (w - m.l - m.r);
      const Y = v => m.t + (THI - v) / (THI - TLO) * (h - m.t - m.b);
      geo.ts = { Y, m, h, TLO, THI };
      const xt = [];
      for (let v = Math.ceil(s0 * 4) / 4; v <= s1 + 1e-9; v += (w < 420 ? 0.5 : 0.25)) xt.push(+v.toFixed(2));
      axes(g, w, h, m, X, Y, xt, [-40, -20, 0, 20, 40, 60, 80, 100, 120], v => v.toFixed(2).replace(/0$/, ""),
        v => String(v).replace("-", "−"), "entropy s (kJ/(kg K))", "temperature T (°C)", k);
      g.save(); g.beginPath(); g.rect(m.l, m.t, w - m.l - m.r, h - m.t - m.b); g.clip();
      // dome
      g.beginPath();
      sat.forEach((r, i) => (i ? g.lineTo(X(r[3]), Y(r[0] - C2K)) : g.moveTo(X(r[3]), Y(r[0] - C2K))));
      for (let i = sat.length - 1; i >= 0; i--) g.lineTo(X(sat[i][5]), Y(sat[i][0] - C2K));
      g.fillStyle = k.dome; g.fill();
      g.strokeStyle = k.gray; g.lineWidth = 1.6; g.stroke();
      // source and sink temperatures
      g.setLineDash([2, 3]); g.lineWidth = 1.3;
      g.strokeStyle = k.blue; g.beginPath(); g.moveTo(m.l, Y(st.src)); g.lineTo(w - m.r, Y(st.src)); g.stroke();
      g.strokeStyle = k.acc; g.beginPath(); g.moveTo(m.l, Y(st.snk)); g.lineTo(w - m.r, Y(st.snk)); g.stroke();
      g.setLineDash([]);
      g.font = "11px system-ui";
      const degS = v => String(v).replace("-", "−") + " °C";
      g.fillStyle = k.blue; g.fillText("heat source " + degS(st.src), m.l + 4, Y(st.src) + 13);
      g.fillStyle = k.acc; g.fillText("heat sink " + degS(st.snk), m.l + 4, Y(st.snk) - 5);
      g.font = "12px system-ui";
      // cycle
      const Te = c.Te - C2K, Tk = c.Tk - C2K;
      g.lineWidth = 2.6;
      g.strokeStyle = k.blue; g.beginPath(); g.moveTo(X(c.s4), Y(Te)); g.lineTo(X(c.s1), Y(Te)); g.stroke();
      g.strokeStyle = k.gold; g.beginPath(); g.moveTo(X(c.s1), Y(Te)); g.lineTo(X(c.s2), Y(c.T2 - C2K)); g.stroke();
      g.strokeStyle = k.acc; g.beginPath();
      g.moveTo(X(c.s2), Y(c.T2 - C2K));
      for (let i = sup.length - 1; i >= 0; i--) g.lineTo(X(sup[i][2]), Y(sup[i][0] - C2K));
      g.lineTo(X(c.V.st.sv), Y(Tk)); g.lineTo(X(c.s3), Y(Tk)); g.stroke();
      g.strokeStyle = k.fg; g.lineWidth = 1.6; g.setLineDash([5, 4]);
      g.beginPath(); g.moveTo(X(c.s3), Y(Tk)); g.lineTo(X(c.s4), Y(Te)); g.stroke(); g.setLineDash([]);
      // isentropic outlet
      g.strokeStyle = k.gold; g.lineWidth = 1; g.setLineDash([2, 3]);
      g.beginPath(); g.moveTo(X(c.s1), Y(Te)); g.lineTo(X(c.s1), Y(c.T2s - C2K)); g.stroke(); g.setLineDash([]);
      g.restore();
      g.fillStyle = k.panel; g.beginPath(); g.arc(X(c.s1), Y(c.T2s - C2K), 4, 0, 6.283); g.fill();
      g.strokeStyle = k.gold; g.lineWidth = 1.6; g.stroke();
      const P = [[c.s1, Te, "1", 7, 14], [c.s2, c.T2 - C2K, "2", 7, -4], [c.s3, Tk, "3", -14, -6], [c.s4, Te, "4", -12, 15]];
      for (const [s, T, n, dx, dy] of P) { dot(g, X(s), Y(T), 4, k.fg, k.panel); label(g, n, X(s) + dx, Y(T) + dy, k); }
      g.fillStyle = k.gold; g.font = "11px system-ui"; g.fillText("2s", X(c.s1) - 17, Y(c.T2s - C2K) - 4); g.font = "12px system-ui";
    }

    // ---------- P-h ----------
    {
      const h = 330, [g, w] = setup(cPH, h), m = { l: 46, r: 12, t: 12, b: 36 };
      const [h0, h1] = f.hR, [P0, P1] = f.PR;
      const X = v => m.l + (v - h0) / (h1 - h0) * (w - m.l - m.r);
      const Y = v => m.t + (Math.log(P1) - Math.log(v)) / (Math.log(P1) - Math.log(P0)) * (h - m.t - m.b);
      const step = (h1 - h0) > 500 ? (w < 420 ? 200 : 100) : (w < 420 ? 100 : 50);
      const xt = [];
      for (let v = Math.ceil(h0 / step) * step; v <= h1; v += step) xt.push(v);
      const yt = [0.5, 1, 2, 5, 10, 20, 50].filter(v => v >= P0 && v <= P1);
      axes(g, w, h, m, X, Y, xt, yt, v => String(v), v => String(v),
        "enthalpy h (kJ/kg)", "pressure P (bar)", k);
      g.save(); g.beginPath(); g.rect(m.l, m.t, w - m.l - m.r, h - m.t - m.b); g.clip();
      g.beginPath();
      sat.forEach((r, i) => (i ? g.lineTo(X(r[2]), Y(r[1] * 10)) : g.moveTo(X(r[2]), Y(r[1] * 10))));
      for (let i = sat.length - 1; i >= 0; i--) g.lineTo(X(sat[i][4]), Y(sat[i][1] * 10));
      g.fillStyle = k.dome; g.fill();
      g.strokeStyle = k.gray; g.lineWidth = 1.6; g.stroke();
      const p1 = c.P1 * 10, p2 = c.P2 * 10;
      g.lineWidth = 2.6;
      g.strokeStyle = k.blue; g.beginPath(); g.moveTo(X(c.h4), Y(p1)); g.lineTo(X(c.h1), Y(p1)); g.stroke();
      g.strokeStyle = k.gold; g.beginPath(); g.moveTo(X(c.h1), Y(p1)); g.lineTo(X(c.h2), Y(p2)); g.stroke();
      g.strokeStyle = k.acc; g.beginPath(); g.moveTo(X(c.h2), Y(p2)); g.lineTo(X(c.h3), Y(p2)); g.stroke();
      g.strokeStyle = k.fg; g.lineWidth = 1.6; g.setLineDash([5, 4]);
      g.beginPath(); g.moveTo(X(c.h3), Y(p2)); g.lineTo(X(c.h4), Y(p1)); g.stroke(); g.setLineDash([]);
      // the lengths along h: q_C, w_in, q_H
      const yb = h - m.b - 10;
      const bracket = (a, b, y, col, txt) => {
        g.strokeStyle = col; g.lineWidth = 3;
        g.beginPath(); g.moveTo(X(a), y); g.lineTo(X(b), y); g.stroke();
        g.fillStyle = col; parts(g, txt, (X(a) + X(b)) / 2, y - 5, "center");
      };
      bracket(c.h3, c.h2, yb - 44, k.acc, "q_{H}");
      bracket(c.h4, c.h1, yb - 22, k.blue, "q_{C}");
      bracket(c.h1, c.h2, yb, k.gold, "w_{in}");
      g.restore();
      g.fillStyle = k.panel; g.beginPath(); g.arc(X(c.h2s), Y(p2), 4, 0, 6.283); g.fill();
      g.strokeStyle = k.gold; g.lineWidth = 1.6; g.stroke();
      const P = [[c.h1, p1, "1", 6, 15], [c.h2, p2, "2", 6, -6], [c.h3, p2, "3", -12, -6], [c.h4, p1, "4", -12, 15]];
      for (const [hh, pp, n, dx, dy] of P) { dot(g, X(hh), Y(pp), 4, k.fg, k.panel); label(g, n, X(hh) + dx, Y(pp) + dy, k); }
    }

    // ---------- work per joule of heat delivered ----------
    const segs = [
      ["minimum work", c.wMin, k.fg], ["compressor", c.lost.comp, k.gold], ["valve", c.lost.valve, k.valve],
      ["condenser", c.lost.cond, k.acc], ["evaporator", c.lost.evap, k.blue],
    ];
    {
      const h = 74, [g, w] = setup(cBar, h), m = { l: 12, r: 16, t: 24, b: 22 };
      const X = v => m.l + v * (w - m.l - m.r);
      g.fillStyle = k.fg; g.fillText("work per joule of heat delivered", m.l, 15);
      g.strokeStyle = k.grid; g.lineWidth = 1;
      for (const t of [0, 0.25, 0.5, 0.75, 1]) { g.beginPath(); g.moveTo(X(t), m.t - 2); g.lineTo(X(t), h - m.b + 2); g.stroke(); }
      g.fillStyle = k.mut; g.textAlign = "center";
      for (const t of [0, 0.25, 0.5, 0.75, 1]) g.fillText(String(t) + (t === 1 ? " J" : ""), X(t), h - 6);
      let x0 = 0;
      for (const [, v, col] of segs) {
        const dv = Math.max(0, v / c.qH);
        g.fillStyle = col; g.fillRect(X(x0), m.t, X(x0 + dv) - X(x0), h - m.t - m.b);
        x0 += dv;
      }
      g.strokeStyle = k.panel; g.lineWidth = 1;
      x0 = 0;
      for (const [, v] of segs) { x0 += Math.max(0, v / c.qH); g.beginPath(); g.moveTo(X(x0), m.t); g.lineTo(X(x0), h - m.b); g.stroke(); }
      // the resistance heater for comparison
      g.strokeStyle = k.mut; g.lineWidth = 1.2; g.setLineDash([3, 3]);
      g.strokeRect(X(0), m.t, X(1) - X(0), h - m.t - m.b); g.setLineDash([]);
      g.fillStyle = k.fg; g.font = "600 12px system-ui";
      const tx = X(1 / c.COP) + 6, hpTxt = "heat pump " + (1 / c.COP).toFixed(3) + " J";
      g.fillText(hpTxt, tx, m.t + 18);
      const hpEnd = tx + g.measureText(hpTxt).width;
      g.font = "12px system-ui"; g.fillStyle = k.mut; g.textAlign = "right";
      for (const t of ["electric resistance heater 1 J", "resistance heater"]) {
        if (X(1) - 6 - g.measureText(t).width > hpEnd + 10) { g.fillText(t, X(1) - 6, m.t + 18); break; }
      }
      g.textAlign = "left";
    }
    root.querySelector(".w-leg").innerHTML = segs.map(([n, v, col]) =>
      `<span><i style="background:${col}"></i>${n} <b>${Math.max(0, 100 * v / c.wIn).toFixed(0)}%</b></span>`).join("") +
      `<span>of the work input</span>`;

    // ---------- readouts ----------
    const set = (q, t) => { root.querySelector(q).textContent = t; };
    const deg = v => String(v).replace("-", "−") + " °C";
    set(".w-v1", deg(st.src)); set(".w-v2", deg(st.snk));
    set(".w-v3", st.dT + " K"); set(".w-v4", st.eta.toFixed(2));
    set(".w-cop", c.COP.toFixed(2));
    set(".w-copc", c.COPc.toFixed(2));
    set(".w-eta", c.etaII.toFixed(2));
    set(".w-copr", c.COPref.toFixed(2));
    set(".w-p", (c.P1 * 10).toFixed(2) + " → " + (c.P2 * 10).toFixed(2) + " bar (×" + (c.P2 / c.P1).toFixed(2) + ")");
    set(".w-t2", (c.T2 - C2K).toFixed(1) + " °C");
    set(".w-x4", c.x4.toFixed(3));
    set(".w-q", c.qC.toFixed(1) + ", " + c.wIn.toFixed(1) + ", " + c.qH.toFixed(1) + " kJ/kg");
    for (const [key, b] of fBtns) b.classList.toggle("on", key === st.fluid);
    for (const [v, b] of sBtns) b.classList.toggle("on", v === st.src);
    for (const [v, b] of kBtns) b.classList.toggle("on", v === st.snk);
  }

  keys.forEach((key, i) => ins[i].addEventListener("input", () => { st[key] = +ins[i].value; draw(); }));

  // drag the evaporator or source line, or the condenser or sink line
  {
    let which = null, off = 0;
    const Tat = e => {
      const G = geo.ts, r = cTS.getBoundingClientRect();
      return G.THI - (e.clientY - r.top - G.m.t) / (G.h - G.m.t - G.m.b) * (G.THI - G.TLO);
    };
    const clamp = (v, inp) => Math.round(Math.min(+inp.max, Math.max(+inp.min, v)));
    cTS.addEventListener("pointerdown", e => {
      const T = Tat(e);
      const dS = Math.min(Math.abs(T - st.src), Math.abs(T - (st.src - st.dT)));
      const dK = Math.min(Math.abs(T - st.snk), Math.abs(T - (st.snk + st.dT)));
      which = dS < dK ? "src" : "snk";
      off = T - st[which];
      cTS.setPointerCapture(e.pointerId);
    });
    cTS.addEventListener("pointermove", e => {
      if (!which) return;
      st[which] = clamp(Tat(e) - off, ins[which === "src" ? 0 : 1]);
      syncInputs(); draw();
    });
    cTS.addEventListener("pointerup", () => { which = null; });
  }

  const ro = new ResizeObserver(() => draw());
  ro.observe(cTS);
  draw();
  const cleanup = () => { obs.disconnect(); ro.disconnect(); };
  el._hpCleanup = cleanup;
  return cleanup;
}

export default { render, cycle, satAt, prDep, vaporLine, FLUIDS };
