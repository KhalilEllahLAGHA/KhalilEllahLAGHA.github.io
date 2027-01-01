"""Build the bilingual project pages."""

from html import escape
from hashlib import sha256
from pathlib import Path

from project_views import refresh_homepage, render_views
from interactive_projects import GRID, PLC, LIFT, single_line, ladder, lift_braking


PAGES = [
    {'slug': 'pemfc-internship',
     'title': ('Modélisation et commande d’une pile PEMFC', 'PEM fuel cell modelling and control'),
     'eyebrow': ('Stage / Pile à combustible', 'Internship / Fuel cell'),
     'summary': ('Au GIPSA-lab, j’ai confronté un modèle de pile aux tensions mesurées sur les cellules. J’ai '
                 'ensuite implémenté en simulation une commande PI du courant de pile par convertisseur boost.',
                 'At GIPSA-lab, I compared a fuel cell model with measured cell voltages. I then implemented PI '
                 'control of the stack current through a boost converter in simulation.'),
     'scope': ('Stage de recherche · Avril–juillet 2026 · MATLAB / Simulink',
               'Research internship · April–July 2026 · MATLAB / Simulink'),
     'metrics': [('10', 'cellules de la pile PEMFC', 'cells in the PEM stack'),
                 ('MATLAB', 'modélisation de la pile', 'fuel cell modelling'),
                 ('PI', 'commande du courant en simulation', 'simulated current control')],
     'hero_image': ('pemfc-bench.png',
                    'Banc expérimental de la pile à combustible PEMFC',
                    'PEM fuel-cell experimental test bench',
                    'Le banc utilisé pendant le stage au GIPSA-lab.',
                    'The test bench used during the GIPSA-lab internship.'),
     'chapters': [{'id': 'problem',
                   'title': ('Quelles grandeurs peut-on mesurer sur la pile\xa0?',
                             'What can we measure on the stack?'),
                   'intro': ('À courant donné, les cellules d’une même pile ne délivrent pas toutes la même tension. '
                             'J’ai utilisé les mesures de tension de chaque cellule pour comparer leur comportement.',
                             'At the same stack current, individual cells can produce different voltages. I used the '
                             'voltage measurements for each cell to compare their behaviour.'),
                   'paragraphs': [('Le banc du GIPSA-lab donne accès aux tensions des cellules. La température et la '
                                   'pression partielle d’oxygène ne sont pas mesurées. Pour le modèle, j’ai dû fixer '
                                   'des hypothèses sur ces grandeurs.',
                                   'The GIPSA-lab test bench records cell voltages. Temperature and oxygen partial '
                                   'pressure were unavailable, so I had to make assumptions about both quantities in '
                                   'the model.')],
                   'points': []},
                  {'id': 'method',
                   'title': ('Deux approches pour une même pile', 'Two approaches to the same stack'),
                   'intro': ('J’ai modélisé une pile de dix cellules sous MATLAB/Simulink. Pour tester séparément une relation empirique entre tension et courant, j’ai retenu les cellules 3 à 9 de l’essai 19. J’ai estimé le courant à partir de la tension de pile et d’une résistance supposée de 25 Ω.',
                             'I modelled a ten-cell stack in MATLAB and Simulink. To test a separate empirical relationship between voltage and current, I selected cells 3 to 9 in experiment 19. I estimated current from stack voltage assuming a 25 Ω load.'),
                   'paragraphs': [],
                   'points': [],
                   'flow': [('Sélectionner',
                             'Select',
                             'Repérer la partie en charge de l’essai.',
                             'Identify the loaded interval of the run.'),
                            ('Ajuster',
                             'Fit',
                             'Ajuster deux coefficients par cellule sur les premières observations retenues.',
                             'Fit two coefficients per cell to the first part of the selected data.'),
                            ('Comparer',
                             'Compare',
                             'Comparer les tensions calculées aux mesures suivantes du même essai.',
                             'Compare predicted voltages with later measurements from the same run.')]},
                  {'id': 'evidence',
                   'title': ('Ce que la comparaison permet de conclure', 'What the comparison shows'),
                   'intro': ('J’ai comparé les tensions calculées aux tensions mesurées sur la partie de l’essai '
                             'gardée pour le test.',
                             'I compared the predicted cell voltages with measurements from the part of the run '
                             'reserved for testing.'),
                   'paragraphs': [('Cette comparaison porte sur la suite du même essai. Pour évaluer le modèle dans '
                                   'd’autres conditions de fonctionnement, il faudrait réaliser une nouvelle '
                                   'campagne de mesures.',
                                   'The comparison covers a later interval in the same experiment. Assessing the '
                                   'model under different operating conditions would require a separate set of '
                                   'measurements.')],
                   'points': []},
                  {'id': 'takeaway',
                   'title': ('Régler le courant de pile en simulation', 'Controlling stack current in simulation'),
                   'intro': ('Le mémoire présente le principe de la commande. En simulation, j’ai utilisé un régulateur PI pour ajuster le rapport cyclique du convertisseur boost à partir de l’écart entre le courant demandé et le courant simulé.',
                             'The report presents the control concept. In simulation, I used a PI controller to adjust the boost converter duty cycle based on the difference between the reference current and the simulated current.'),
                   'paragraphs': [('L’implémentation sur le banc est restée inachevée à la fin du stage. Les essais '
                                   'en boucle fermée restent à réaliser.',
                                   'The bench implementation was incomplete at the end of the internship. '
                                   'Closed-loop testing on the hardware remains to be done.')],
                   'points': []}],
     'reports': ('../reports/Khalil_Lagha_PEMFC_Internship_Report.pdf',
                 '../reports/Khalil_Lagha_PEMFC_Internship_Report.pdf'),
     'report_download': 'Khalil_Lagha_PEMFC_Internship_Report.pdf',
     'report_label': ('Rapport de stage', 'Internship report'),
     'repo': 'https://github.com/KhalilEllahLAGHA/PEMFC_Internship_codes'},
    {'slug': 'power-grid-analysis',
     'title': ('Analyse de réseaux électriques', 'Power grid analysis'),
     'eyebrow': ('01 / Systèmes électriques', '01 / Power systems'),
     'summary': ('J’ai construit un outil MATLAB pour comprendre le fonctionnement d’un réseau, comparer les méthodes de '
                 'calcul et examiner sa réaction après une perturbation.',
                 'I built a MATLAB tool to understand network operation, compare numerical methods and examine its '
                 'response after a disturbance.'),
     'scope': ('Projet académique individuel · MATLAB / App Designer',
               'Individual academic project · MATLAB / App Designer'),
     'metrics': [('3–118', 'nœuds dans les cas de test', 'buses across the test systems'),
                 ('3', 'solveurs de load flow comparés', 'load-flow solvers compared'),
                 ('14', 'réseaux de validation documentés', 'documented validation networks')],
     'hero_image': ('grid-interface.png',
                    'Interface de l’application MATLAB d’analyse de réseaux',
                    'MATLAB power-grid analysis application interface',
                    'L’interface rassemble matrices, load flow et stabilité.',
                    'The interface brings together matrices, load flow and stability.'),
     'chapters': [{'id': 'problem',
                   'title': ('Le problème : comprendre le comportement du réseau',
                             'The problem: understand network behaviour'),
                   'intro': ('À partir des lignes, des transformateurs et des charges, il faut retrouver les tensions et '
                             'les puissances, puis savoir ce que le réseau devient après un incident.',
                             'Starting with lines, transformers and loads, the task is to find voltages and power flows, '
                             'then examine what happens after a disturbance.'),
                   'paragraphs': [('J’ai construit ce projet en solo dans le cadre du TP d’analyse des réseaux '
                                   'électriques à l’ENP. Le parcours de calcul part des données de branche, assemble '
                                   'Ybus et Zbus, résout l’écoulement de puissance, puis utilise l’état pré-défaut pour '
                                   'une étude de stabilité transitoire.',
                                   'I built this project individually for the ENP power-system analysis lab. The '
                                   'calculation path starts with branch data, assembles Ybus and Zbus, solves power '
                                   'flow, then uses the pre-fault state for a transient-stability study.'),
                                  ('L’interface App Designer expose les trois outils sans cacher la logique numérique : '
                                   'les réseaux de test et les fonctions MATLAB restent séparés, ce qui permet aussi une '
                                   'validation sans interface graphique.',
                                   'The App Designer interface exposes all three tools without hiding the numerical '
                                   'core: test networks and MATLAB functions remain separate, allowing headless '
                                   'validation as well.')],
                   'points': [('Données',
                               'Bus PQ, PV et slack ; lignes et transformateurs à prise hors nominale.',
                               'PQ, PV and slack buses; lines and off-nominal tap transformers.'),
                              ('Matrices',
                               'Construction de Ybus et Zbus, avec comparaison à l’inverse de Ybus.',
                               'Ybus and Zbus construction, with a check against inverse Ybus.'),
                              ('Question',
                               'Que gagne-t-on en précision et en temps avec chaque solveur ?',
                               'What does each solver gain in accuracy and time?')]},
                  {'id': 'method',
                   'title': ('Trois chemins vers le load flow', 'Three routes to load flow'),
                   'intro': ('J’ai comparé Gauss–Seidel, Newton–Raphson et le découplage rapide sur les mêmes '
                             'réseaux. Les compteurs de Newton–Raphson vont de trois à cinq itérations sur les '
                             'quatorze cas.',
                             'I compared Gauss–Seidel, Newton–Raphson and fast decoupled load flow on the same '
                             'networks. Reported Newton–Raphson counts range from three to five iterations across '
                             'the fourteen cases.'),
                   'paragraphs': [('Chaque branche contribue à la matrice d’admittance Ybus, y compris les lignes '
                                   'parallèles et les transformateurs. J’ai construit la matrice d’impédance Zbus '
                                   'par ajout de branches, puis comparé le résultat à l’inverse de Ybus sur les '
                                   'treize réseaux où cet inverse existe.',
                                   'Each branch contributes to the admittance matrix Ybus, including parallel lines '
                                   'and transformers. I built the impedance matrix Zbus by adding branches, then '
                                   'compared it with the inverse of Ybus on the thirteen systems where that inverse '
                                   'exists.'),
                                  ('Dans les scripts archivés, les trois méthodes contrôlent les limites de '
                                   'puissance réactive des nœuds PV lorsque la borne haute dépasse la borne basse. '
                                   'En découplé rapide, une boucle externe traite les dépassements en convertissant '
                                   'les nœuds concernés en PQ.',
                                   'In the archived scripts, all three methods check PV-bus reactive power limits '
                                   'when the upper bound exceeds the lower bound. In fast decoupled load flow, an '
                                   'outer loop switches buses that exceed a valid limit to PQ.')],
                   'points': [('Gauss–Seidel',
                               'Itération accélérée et contrôle des limites Q des bus PV.',
                               'Accelerated iteration and PV-bus reactive-limit handling.'),
                              ('Newton–Raphson',
                               'Formulation rectangulaire pour résoudre les inconnues du réseau.',
                               'Rectangular-coordinate formulation for solving network unknowns.'),
                              ('FDLF',
                               'Résolution séparée des écarts de puissance active et réactive.',
                               'Separate solutions for active and reactive power mismatches.')],
                   'image': ('grid-loadflow-iterations.png',
                             'Comparaison du nombre d’itérations des méthodes de load flow',
                             'Load-flow iteration comparison chart',
                             'Comparer la convergence plutôt que choisir un solveur sur son nom.',
                             'Comparing convergence rather than choosing a solver by name.'),
                   'flow': [('Décrire le réseau',
                             'Describe the grid',
                             'Les branches et les rôles PQ, PV et slack précisent les données connues et les inconnues.',
                             'Branches and PQ, PV and slack roles define known data and unknowns.'),
                            ('Assembler les connexions',
                             'Assemble connections',
                             'Ybus et Zbus représentent les relations électriques entre les nœuds.',
                             'Ybus and Zbus represent electrical relationships between buses.'),
                            ('Résoudre et comparer',
                             'Solve and compare',
                             'Trois solveurs recherchent le point de fonctionnement ; je compare précision et coût de '
                             'calcul.',
                             'Three solvers find the operating point; I compare accuracy and computational cost.'),
                            ('Étudier une perturbation',
                             'Study a disturbance',
                             'La stabilité transitoire examine l’évolution des machines après le défaut et l’ouverture '
                             'de ligne.',
                             'Transient stability examines machine evolution after the fault and line opening.')]},
                  {'id': 'evidence',
                   'title': ('Du régime établi au défaut', 'From steady state to a fault'),
                   'intro': ('Sur le réseau à six nœuds, j’ai simulé un court-circuit au nœud 6, puis l’ouverture '
                             'de la ligne 4–6. À chaque pas, le calcul actualise d’abord la vitesse des machines '
                             'puis leur angle rotorique.',
                             'On the six-bus network, I simulated a short circuit at bus 6 followed by opening line '
                             '4–6. Each step updates machine speeds first, then rotor angles.'),
                   'paragraphs': [('Pour le cas IEEE 118, les pertes calculées atteignent 131,96 MW, soit 3,02 % de '
                                   'la production. Sur les treize réseaux inversibles, le plus grand écart entre '
                                   'Zbus et l’inverse de Ybus vaut 3,8 × 10⁻¹².',
                                   'In the IEEE 118-bus case, calculated losses reach 131.96 MW, or 3.02% of '
                                   'generation. Across the thirteen systems with invertible Ybus, the largest '
                                   'difference between Zbus and the inverse of Ybus is 3.8 × 10⁻¹².'),
                                  ('Pour sept durées de défaut, j’ai comparé les angles des machines 2 et 3 à celui '
                                   'de la machine 1 sur deux secondes. L’écart maximal passe de 134,8° pour 0,45 s '
                                   'à 322,7° pour 0,50 s. Ces deux cas encadrent le franchissement du seuil de 180° '
                                   'dans cette simulation.',
                                   'For seven fault durations, I compared the angles of machines 2 and 3 with that '
                                   'of machine 1 over two seconds. Maximum separation rises from 134.8° at 0.45 s '
                                   'to 322.7° at 0.50 s. These two cases bracket the 180° threshold crossing in '
                                   'this simulation.')],
                   'points': [],
                   'image': ('grid-transient-stability.png',
                             'Évolution transitoire de l’angle rotorique après défaut',
                             'Transient rotor-angle response after a fault',
                             'Pour un défaut éliminé après 0,20 s, les angles relatifs restent bornés sur les 1,5 s '
                             'observées.',
                             'For a fault cleared after 0.20 s, the relative angles remain bounded over the 1.5 s window.')},
                  {'id': 'takeaway',
                   'title': ('Ce que montre le projet', 'What this project demonstrates'),
                   'intro': ('Un même réseau peut être abordé par ses matrices, son équilibre de puissance et sa '
                             'dynamique après incident. La valeur vient de leur cohérence, vérifiée à chaque étape.',
                             'The same network can be examined through its matrices, power balance and post-disturbance '
                             'dynamics. The value lies in their consistency, checked at every step.'),
                   'paragraphs': [('La partie qui m’a le plus plu était de traduire ma compréhension des algorithmes de '
                                   'stabilité transitoire en code et de chercher à retrouver les résultats du '
                                   'professeur. C’était un défi difficile, mais plaisant, comme un problème de '
                                   'programmation.',
                                   'My favourite part was translating my understanding of transient-stability algorithms '
                                   'into code and trying to reproduce the professor’s results. It was challenging but '
                                   'enjoyable, like a programming problem.'),
                                  ('Le dépôt contient le code MATLAB, les systèmes de test et la logique de validation. '
                                   'Le rapport détaille les hypothèses, méthodes, figures et limites de l’étude.',
                                   'The repository contains MATLAB code, test systems and validation routines. The '
                                   'report documents assumptions, methods, figures and study limits.')],
                   'points': []}],
     'reports': ('../reports/power-grid-analysis-report.pdf', '../reports/power-grid-analysis-report-en.pdf'),
     'repo': 'https://github.com/KhalilEllahLAGHA/Power-grid-analysis-MATLAB'},
    {'slug': 'foc-induction-motor',
     'title': ('Commande vectorielle d’un moteur asynchrone', 'Field-oriented control of an induction motor'),
     'eyebrow': ('02 / Commande de machines', '02 / Motor drives'),
     'summary': ('Réguler la vitesse d’un moteur asynchrone de 5 kW et comparer la SPWM à deux séquences SVPWM, '
                 'à sept et à quatre segments, sur le même onduleur IGBT simulé.',
                 'Control a 5 kW induction motor and compare SPWM with seven- and four-segment SVPWM on the same '
                 'simulated IGBT inverter.'),
     'scope': ('Projet individuel · Python / MATLAB / Simulink', 'Individual project · Python / MATLAB / Simulink'),
     'metrics': [('3', 'implémentations comparables', 'comparable implementations'),
                 ('52–95 ms', 'établissement à ±10 tr/min', 'settling within ±10 rpm'),
                  ('0,800 Wb', 'flux rotorique en fin d’essai', 'final rotor flux')],
     'hero_image': ('foc-control.svg',
                    'Chaîne de commande FOC et retours de vitesse et de courant',
                    'FOC control chain with speed and current feedback',
                    'La consigne devient une demande de couple, puis des tensions et des commandes d’onduleur.',
                    'The speed target becomes torque demand, voltage references and inverter commands.'),
     'chapters': [{'id': 'problem',
                   'title': ('Le problème : garder la vitesse malgré la charge',
                             'The problem: hold speed as load changes'),
                   'intro': ('Une charge supplémentaire freine le moteur. La commande doit produire le couple nécessaire '
                             'pour retrouver la vitesse demandée, tout en gardant le flux sous contrôle.',
                             'An added load slows the motor. The controller must produce the torque needed to recover '
                             'target speed while keeping flux under control.'),
                   'paragraphs': [('J’ai étudié une machine asynchrone de 5 kW / 380 V. Dans cette machine, flux et '
                                   'couple sont liés : agir directement sur les trois courants rend leur pilotage '
                                   'difficile à lire. J’ai donc utilisé une FOC indirecte à flux rotorique orienté.',
                                   'I studied a 5 kW / 380 V induction motor. Flux and torque interact, so directly '
                                   'controlling the three phase currents makes their roles hard to separate. I used '
                                   'indirect rotor-flux-oriented control.'),
                                  ('L’idée est de regarder les courants dans un repère qui tourne avec le flux '
                                   'rotorique. Dans ce repère, id agit principalement sur l’aimantation et le flux, '
                                   'tandis que iq agit sur le couple. La boucle de vitesse ajuste la demande de couple '
                                   'lorsque la vitesse s’écarte de sa consigne.',
                                   'The idea is to express currents in a frame rotating with rotor flux. In that frame, '
                                   'id mainly controls magnetisation and flux, while iq controls torque. The speed loop '
                                   'adjusts torque demand when speed departs from its target.')],
                   'points': [('Objectif',
                               'Suivre une vitesse et rejeter une variation de charge.',
                               'Track speed and reject a load disturbance.'),
                              ('Flux',
                               'id règle principalement l’aimantation de la machine.',
                               'id mainly sets motor magnetisation.'),
                              ('Couple',
                               'iq règle le couple dans le repère correctement orienté.',
                               'iq controls torque in the correctly aligned frame.')]},
                  {'id': 'method',
                   'title': ('Comment la commande agit sur le moteur', 'How the controller drives the motor'),
                   'intro': ('Chaque bloc a un rôle précis : changer de repère, orienter les axes, régler les courants, '
                             'puis transformer une tension calculée en action de l’onduleur.',
                             'Each block has a specific role: change coordinates, align the axes, control currents, then '
                             'turn a calculated voltage into inverter action.'),
                   'paragraphs': [('Le modèle en courant estime le flux rotorique. La vitesse électrique du rotor et le '
                                   'glissement calculé donnent l’angle du repère utilisé par Park. Cet estimateur aide à '
                                   'l’orientation ; le découplage vient du repère aligné et des termes d’anticipation '
                                   'ajoutés aux régulateurs.',
                                   'A current model estimates rotor flux. Electrical rotor speed and calculated slip '
                                   'provide the reference-frame angle used by Park. The estimator supports orientation; '
                                   'the aligned frame and feed-forward terms in the controllers provide decoupling.'),
                                  ('La SPWM compare les tensions de phase à une porteuse triangulaire. La SVPWM détermine '
                                   'le secteur du vecteur de tension, calcule les durées des deux états actifs et répartit '
                                   'le temps restant entre les états nuls. La séquence à sept segments organise ces '
                                   'durées en impulsions de grille symétriques. La séquence à quatre segments applique '
                                   'chaque état actif d’un seul tenant.',
                                   'SPWM compares the phase commands with a triangle. SVPWM finds the voltage sector, '
                                   'calculates the two active dwell times and shares the remaining time between the '
                                   'zero states. The seven-segment sequence mirrors the active intervals. '
                                   'The four-segment sequence applies each active state in one interval.')],
                   'flow': [('Clarke et Park',
                             'Clarke and Park',
                             'Les trois courants deviennent deux composantes dans un repère tournant aligné sur le flux.',
                             'Three phase currents become two components in a rotating frame aligned with flux.'),
                            ('Courants id et iq',
                             'id and iq currents',
                              'Deux régulateurs suivent les consignes de courant id et iq, avec compensation de leurs '
                               'interactions.',
                               'Two controllers track id and iq current references, with feed-forward compensation of '
                               'their interaction.'),
                            ('Tensions de référence',
                             'Voltage references',
                             'Les PI calculent vd et vq. Park inverse les ramène au repère fixe pour la modulation.',
                             'The PIs calculate vd and vq. Inverse Park returns them to the stationary frame for '
                             'modulation.'),
                            ('Modulation de l’onduleur',
                             'Inverter modulation',
                             'La SPWM utilise un comparateur et la SVPWM calcule les durées de commutation.',
                             'SPWM uses a comparator and SVPWM calculates switching durations.'),
                            ('Onduleur et machine',
                             'Inverter and motor',
                             'L’onduleur synthétise les tensions triphasées. Les courants et la vitesse reviennent au '
                             'contrôleur.',
                             'The inverter synthesises three-phase voltages. Currents and speed feed back to the '
                             'controller.')],
                   'points': [],
                   'image': ('foc-simscape-scopes.png',
                             'Schéma Simscape de la commande FOC et panneau Scopes',
                             'Simscape FOC wiring and Scopes panel',
                             'Le panneau Scopes regroupe la vitesse, le couple, les courants, le flux et les '
                             'commandes de grille des IGBT. Les liaisons du modèle sont tracées à angle droit.',
                             'The Scopes panel groups speed, torque, currents, flux and IGBT gate commands. '
                             'The model wiring uses horizontal and vertical segments.'),
                   'extra_images': [
                       ('foc-simscape-carrier-slow.png',
                        'Illustration des trois commandes de grille et des sept segments avec une porteuse lente',
                        'Slow-carrier illustration of three gate commands and seven switching segments',
                        'Consignes à 50 Hz et porteuse ralentie à 150 Hz. La porteuse franchit A, C puis B à la descente et les franchit '
                        'en sens inverse à la remontée. Chaque bras reçoit une impulsion. Les trois bras '
                        'ensemble donnent les sept segments.',
                        '50 Hz phase references with a slowed 150 Hz triangle. The falling triangle crosses A, C, then B, and the rising triangle '
                        'crosses them in reverse. Each leg has one on pulse. The three legs together give seven segments.'),
                   ],
                   'references': [('FOC à flux rotorique orienté',
                                   'Rotor-field-oriented control',
                                   'https://imperix.com/doc/implementation/rotor-field-oriented-control'),
                                  ('Principe de la SVPWM',
                                   'SVPWM principle',
                                   'https://imperix.com/doc/implementation/space-vector-modulation')]},
                  {'id': 'evidence',
                   'title': ('Lire la vitesse avec la charge, le couple et le flux',
                             'Read speed alongside load, torque and flux'),
                   'intro': ('Une courbe de vitesse isolée cache la cause des écarts. Ces quatre vues partagent le même '
                             'axe temporel et proviennent d’un même calcul Python.',
                             'A speed trace alone hides the cause of deviations. These four views share one time axis '
                             'and come from the same Python simulation.'),
                   'paragraphs': [('Après les quatre échelons, la vitesse entre dans la bande de ±10 tr/min en 71 à '
                                   '95 ms sous Python, en 52 à 70 ms avec les blocs Simulink et en 57,5 à 73,1 ms '
                                   'dans Simscape en SVPWM. À l’application de la charge, le creux de vitesse '
                                   'approche 69 tr/min dans les trois modèles.',
                                   'Across the four speed steps, settling within ±10 rpm takes 71–95 ms in Python, '
                                   '52–70 ms with basic Simulink blocks and 57.5–73.1 ms in the Simscape SVPWM '
                                   'model. Applying the load causes a speed dip of about 69 rpm in all three '
                                   'models.'),
                                  ('La consigne de flux reste à 0,8 Wb. Le courant id établit l’aimantation au '
                                   'démarrage puis la maintient. Les variations de iq suivent la demande de couple.',
                                   'The flux reference stays at 0.8 Wb. The d-axis current builds up '
                                     'magnetisation at start-up and then maintains it. Changes in q-axis current '
                                     'follow torque demand.'),
                                    ('À 0,55 s, la charge de +10 N·m provoque le creux de vitesse. À 1,30 s puis '
                                     '1,80 s, le couple et iq deviennent temporairement négatifs pour ralentir puis '
                                     'inverser la rotation. Leur retour à des valeurs positives à vitesse négative '
                                     'vient de la convention du scénario : la charge conserve le signe +10 N·m '
                                     'après l’inversion, et le moteur doit équilibrer cette action.',
                                     'At 0.55 s, the +10 N·m load causes the speed dip. At 1.30 s and 1.80 s, torque '
                                     'and iq briefly become negative to slow down and then reverse rotation. Their '
                                     'return to positive values at negative speed follows the scenario’s sign '
                                     'convention: load torque remains +10 N·m after reversal, and the motor must '
                                     'balance that action.')],
                   'points': [],
                   'image': ('foc-response-context.png',
                             'Simulation Python : vitesse, couple de charge et électromagnétique, courants id iq et flux '
                             'rotorique sur le même scénario',
                             'Python simulation: speed, load and electromagnetic torque, id iq currents and rotor flux '
                             'in the same scenario',
                             'Scénario Python à onduleur moyenné. Courants, charge et flux donnent le contexte des '
                             'variations de vitesse ; ce ne sont pas des mesures sur banc.',
                             'Python scenario with an averaged inverter. Currents, load and flux explain speed changes; '
                             'these are not hardware measurements.')},
                  {'id': 'takeaway',
                   'title': ('Comparer les trois modulations dans Simscape', 'Compare the three PWM variants in Simscape'),
                   'intro': ('Pourquoi les tensions de la SPWM et de la SVPWM à sept segments se ressemblent-elles ? '
                             'J’ai ajouté une séquence à quatre segments pour isoler l’effet du placement des impulsions.',
                             'Why do SPWM and seven-segment SVPWM produce such similar voltage traces? '
                             'I added a four-segment variant to see how changing the pulse placement affects the drive.'),
                   'paragraphs': [('J’ai simulé les trois modèles avec le même onduleur IGBT, un bus continu de 540 V, '
                                   'une fréquence de commutation de 10 kHz et les mêmes réglages de commande. '
                                   'J’ai comparé les tensions de phase et le couple sur six périodes, de 1,1050 à 1,1056 s, '
                                   'à la consigne de 1 400 tr/min.',
                                   'I ran the three models with the same IGBT inverter, 540 V DC bus, 10 kHz switching '
                                   'frequency and controller settings. I compared phase voltages and torque over six '
                                   'periods, from 1.1050 to 1.1056 s, at the 1,400 rpm command.')],
                   'extra_images': [
                       ('foc-simscape-voltage-7seg.png',
                        'Tensions triphasées du moteur en SPWM et en SVPWM à sept segments',
                        'Motor phase voltages for SPWM and seven-segment SVPWM',
                        'Sur la première période, les états 000 et 111 durent 14 et 8 µs en SPWM, '
                        'contre 10 µs chacun en SVPWM centrée.',
                        'In the first period, states 000 and 111 last 14 and 8 µs with SPWM '
                        'and 10 µs each with centered SVPWM.'),
                       ('foc-simscape-voltage-4seg.png',
                        'Tensions triphasées du moteur en SPWM et en SVPWM à quatre segments',
                        'Motor phase voltages for SPWM and four-segment SVPWM',
                        'Sur la première période, la tension moyenne de la phase A vaut environ 194,4 V dans les deux essais.',
                        'In the first period, phase A averages about 194.4 V in both runs.'),
                       ('foc-simscape-torque.png',
                        'Couple électromagnétique brut des trois modulations sur six périodes PWM',
                        'Raw electromagnetic torque for all three methods over six PWM periods',
                        'Sur cette fenêtre, le couple crête à crête vaut 2,14 N·m en SPWM, 1,96 N·m en SVPWM '
                        'à sept segments et 3,41 N·m en SVPWM à quatre segments.',
                        'In this window, peak-to-peak torque was 2.14 N·m for SPWM, 1.96 N·m for seven-segment SVPWM, '
                        'and 3.41 N·m for four-segment SVPWM.'),
                       ('foc-simscape-speed.png',
                        'Vitesse du rotor et consigne en SVPWM dans Simscape',
                        'Simscape SVPWM rotor speed and reference',
                        'Vitesse du rotor et consigne pendant l’essai complet en SVPWM à sept segments.',
                        'Rotor speed and its reference during the full seven-segment SVPWM run.'),
                       ('foc-simscape-drive-torque.png',
                        'Couple électromagnétique et couple de charge en SVPWM',
                        'SVPWM electromagnetic torque and applied load torque',
                        'Réponse du couple moteur aux changements de consigne et de charge en SVPWM.',
                        'Motor torque response to the reference and load changes during the SVPWM run.'),
                       ('foc-simscape-phase.png',
                        'Courants bruts des phases A, B et C en SVPWM sur une période électrique',
                        'Raw SVPWM phase A, B and C currents over one electrical cycle',
                        'Les trois courants sont superposés sur une période électrique, au pas de simulation de 1 µs. '
                        'Le courant C est reconstruit à partir de A et B.',
                        'The three currents share one set of axes over one electrical cycle at the 1 µs simulation step. '
                        'Phase C current is reconstructed from A and B.'),
                       ('foc-simscape-dq.png',
                        'Courants id et iq et consignes en SVPWM',
                        'SVPWM d- and q-axis currents and references',
                        'Suivi des consignes des courants id et iq dans le repère du flux rotorique.',
                        'Tracking of the d- and q-axis current references in the rotor-flux frame.'),
                   ],
                   'points': []}],
     'reports': ('../reports/foc-induction-motor-report.pdf', '../reports/foc-induction-motor-report-en.pdf'),
     'repo': 'https://github.com/KhalilEllahLAGHA/foc-induction-motor'},
{'slug': 'winding-flux-analysis',
 'title': ['Bobinage et analyse de flux', 'Winding and flux analysis'],
 'eyebrow': ['03 / Conception de machines', '03 / Machine design'],
 'summary': ['Une application Python/PyQt6 pour dessiner un bobinage, calculer sa force magnétomotrice '
             'et animer le champ magnétique. Après le maillage, le champ se prépare automatiquement : '
             'il suffit de lancer la lecture. Les flèches indiquent le sens du flux et les polarités.',
             'A Python/PyQt6 application for drawing a winding, calculating its magnetomotive force '
             'and animating the magnetic field. The field prepares automatically after meshing: '
             'press Play to view it. Arrows show flux direction and pole polarity.'],
 'stylesheet': 'winding.css',
 'chapter_labels': {'takeaway': ['Vérification', 'Checks']},
 'scope': ['Projet d’équipe · Python / PyQt6 / FEMM', 'Team project · Python / PyQt6 / FEMM'],
 'metrics': [['1–26', 'phases avec métadonnées explicites', 'phases with explicit metadata'],
             ['5',
              'courants A–E visibles dans la vidéo multiphasée',
              'A–E currents visible in the multiphase video'],
             ['3', 'cas détaillés : 3, 2 et 5 phases', 'worked studies: 3, 2 and 5 phases']],
 'hero_image': ['winding-parameters-app.png',
                'Interface PyQt6 sombre : nombre de phases, encoches, pôles totaux et dessin du bobinage',
                'Dark PyQt6 interface: phase count, slots, total poles and winding drawing',
                'Réglage du bobinage triphasé à 36 encoches, 4 pôles et deux couches.',
                'Setting up the three-phase winding with 36 slots, four poles and two layers.'],
 'chapters': [{'id': 'problem',
               'title': ['Le problème : relier les connexions au champ',
                         'The problem: connect coils to their field'],
               'intro': ['Un dessin de bobinage ne suffit pas à prévoir son effet. Le projet suit une même '
                         'chaîne de données, du conducteur signé jusqu’au champ 2D, pour comparer des choix '
                         'de phases, de pôles et de pas de bobine.',
                         'A winding drawing alone does not explain its effect. The project follows one data '
                         'chain, from signed conductors to the 2D field, to compare phase counts, poles and '
                         'coil spans.'],
               'paragraphs': [['L’application a été migrée vers PyQt6 avec un thème sombre noir/gris, du '
                               'texte clair et des accents de couleur pour les actions et les phases. Cinq '
                               'étapes relient bobinage, FMM, géométrie, maillage et animation. Le bouton de '
                               'masquage des réglages agrandit les résultats ; le panneau de description '
                               'détaillée a été supprimé.',
                               'The application now uses PyQt6, a dark black/grey theme, light text and '
                               'coloured action and phase accents. Five stages connect winding, MMF, '
                               'geometry, mesh and animation. Hiding the settings expands the results; the '
                               'detailed description panel has been removed.'],
                              ['Le maillage lance automatiquement la préparation du champ en arrière-plan. '
                               'La vue s’ouvre en pause ; « Play / Pause » contrôle la lecture et « Restart » '
                               'ramène Wt à zéro. Les paramètres de bobinage restent dans leur onglet ; '
                               'saisir Wt permet d’inspecter un instant précis. « Save video » enregistre '
                               'deux tours électriques de 360° : 720 images à 1° par image et 16 ms par image, '
                               'soit 11,52 secondes. Géométrie et maillage utilisent le même tracé, sans '
                               'barre d’outils ; le maillage affiché est conservé quand on revient à sa page. '
                               'Le mode d’affichage, le nombre de contours et la case « Show arrows » '
                               'se règlent sur le champ déjà calculé.',
                               'Meshing automatically starts field preparation in the background. '
                               'The view opens paused. Play / Pause controls playback and Restart resets Wt '
                               'to zero. Winding settings remain in their own tab; entering Wt pauses the '
                               'view for inspection. Save video records two 360° electrical cycles: 720 frames '
                               'at 1° per frame and 16 ms per frame, lasting 11.52 seconds. Geometry and Mesh '
                               'share a toolbar-free plot, and returning to Mesh keeps its existing view. '
                               'Display mode, contour count and the Show arrows checkbox use '
                               'the field that is already calculated.'],
                              ['Le nombre de phases se règle de 1 à 26. Les contrôles utilisent les pôles '
                               'totaux et le pas en encoches. La matrice conserve explicitement le nombre de '
                               'phases et les couches : une matrice de six lignes peut ainsi représenter six '
                               'phases en simple couche ou trois phases en double couche, sans confusion.',
                               'Phase count is adjustable from 1 to 26. Controls use total poles and coil '
                               'span in slots. The matrix retains explicit phase and layer metadata: six '
                               'rows can therefore represent six-phase single-layer or three-phase '
                               'double-layer windings without ambiguity.'],
                              ['Nous avons développé l’application en équipe. Dans mon rapport, je compare trois bobinages à partir de simulations à perméabilités imposées.',
                               'We developed the application as a team. In my report I compare three windings using simulations with prescribed permeabilities.']],
               'points': [],
               'image': ['winding-machine-app.png',
                         'Géométrie de la machine dans l’application PyQt6',
                         'Machine geometry in the PyQt6 application',
                         'Les dimensions définissent les chemins physiques du flux : rotor, entrefer, '
                         'dents/encoches et culasse.',
                         'Dimensions define the physical flux paths: rotor, air gap, teeth/slots and yoke.']},
              {'id': 'method',
               'title': ['La méthode : de l’étoile des encoches au champ',
                         'The method: from star of slots to field'],
               'intro': ['La construction repose sur l’étoile des encoches et des connexions physiques de '
                         'bobines. Une même matrice de conducteurs alimente le dessin, la FMM, le solveur, '
                         'l’animation et l’export FEMM. Le générateur est implémenté directement dans '
                         'l’application.',
                         'Construction uses the star of slots and physical coil connections. One conductor '
                         'matrix drives the drawing, MMF, solver, animation and FEMM export. The generator '
                         'is implemented directly in the application.'],
               'flow': [['Construire la matrice du bobinage',
                         'Build the winding matrix',
                         'Les positions des encoches deviennent des angles électriques dans l’étoile des '
                         'encoches. Des secteurs positifs et négatifs affectent chaque côté à une phase ; le '
                         'retour est placé au pas choisi avec le signe opposé. Le calcul utilise des '
                         'positions entières pour traiter exactement les frontières des secteurs, puis contrôle le remplissage, '
                         'les retours et l’équilibre des axes de phase.',
                         'Slot positions become electrical angles in the star of slots. Positive and '
                         'negative sectors assign each side to a phase; the return is placed at the selected '
                         'span with opposite sign. Integer positions handle sector boundaries exactly; '
                         'the generator then checks occupancy, returns and phase-axis balance.'],
                        ['Calculer les ampères-tours et la FMM',
                         'Calculate ampere-turns and MMF',
                         'Les courants sinusoïdaux multiplient les lignes signées de la matrice. La '
                         'convention retenue utilise un décalage de 360°/m pour m impair et 180°/m pour m '
                         'pair. Le cumul des ampères-tours donne la FMM des dents ; les transitions sont '
                         'linéaires dans les encoches. L’application affecte I/2 à chaque couche en double '
                         'couche, avec I exprimé en valeur de crête.',
                         'Sinusoidal currents multiply the signed matrix rows. The adopted convention uses '
                         '360°/m spacing for odd m and 180°/m for even m. Cumulative slot ampere-turns give '
                         'tooth MMF, with linear transitions across slots. The application assigns I/2 to '
                         'each layer in double-layer mode, with I entered as a peak value.'],
                        ['Préparer le champ en arrière-plan',
                         'Prepare the field in the background',
                         'Le maillage polaire donne les chemins radiaux et angulaires. Le système creux Ax = '
                         'b exprime la conservation du flux et fixe un potentiel de référence. Une '
                         'factorisation LU réutilisée accélère les réseaux jusqu’à 100 000 cellules ; le '
                         'gradient conjugué préconditionné reste disponible au-delà ou en repli. Le résidu '
                         'du système complet est contrôlé avant d’accepter une solution. La préparation '
                         'démarre après le maillage et se relance si les courants ou les matériaux changent.',
                         'The polar mesh defines radial and angular paths. Sparse Ax = b expresses flux '
                         'conservation and fixes one reference potential. Reused LU factorisation '
                         'accelerates networks up to 100,000 cells; preconditioned conjugate gradients '
                         'remain available for larger systems or as fallback. The full-system residual is '
                         'checked before accepting a solution. Preparation starts after meshing and '
                         'runs again when currents or materials change.'],
                        ['Lancer l’animation et lire les polarités',
                         'Play the animation and read the polarities',
                         'Les flux signés donnent Br et Bθ, puis |B| en teslas. Les lignes sont des contours '
                         'équidistants du potentiel vecteur Az reconstruit à partir des flux de faces. '
                         'Les flèches suivent B : dans l’entrefer, le champ sort d’un pôle nord et entre '
                         'dans un pôle sud. Dans '
                         'ce modèle linéaire à perméabilités fixes, deux solutions signées à 0° et 90° '
                         'électriques suffisent pour reconstruire tout le cycle. Ces solutions servent aussi '
                         'aux statistiques, à l’export et à la comparaison FEMM. La lecture et les réglages '
                         'd’affichage réutilisent le champ préparé, avec une échelle de couleur fixe. '
                         'Chaque état de base contient la contribution de toutes les phases.',
                         'Signed fluxes give Br and Bθ, then |B| in tesla. Lines are equally spaced contours '
                         'of vector potential Az reconstructed from face fluxes. Arrows follow B: in the '
                         'air gap, the field leaves a north pole and enters a south pole. In this fixed-permeability '
                         'linear model, two signed solutions at 0° and 90° electrical reconstruct the full '
                         'cycle. These solutions also supply statistics, export and FEMM comparison. '
                         'Playback and display settings reuse the prepared field, with a fixed colour scale. '
                         'Each basis state contains every phase contribution.']],
               'flow_images': {2: [['winding-mmf-app.png',
                                    'Courbes FMM des phases et de leur résultante dans l’application PyQt6',
                                    'Phase and resultant MMF curves in the PyQt6 application',
                                    'Le cas par défaut utilise 3 phases, 36 encoches, 4 pôles, un pas de 9 '
                                    'encoches, N = 204 et I = 2,8 A crête.',
                                    'The default case uses 3 phases, 36 slots, 4 poles, 9-slot span, N = 204 '
                                    'and I = 2.8 A peak.']],
                               3: [['winding-mesh-app.png',
                                    'Maillage polaire du cas par défaut avec 8 640 cellules',
                                    'Polar mesh of the default case with 8,640 cells',
                                    'Le maillage intermédiaire du cas par défaut comporte 8 640 cellules. '
                                    'Les angles fractionnaires sont conservés pour éviter un raffinement '
                                    'excessif dû aux arrondis.',
                                    'The default medium mesh contains 8,640 cells. Fractional angles retain '
                                    'precision to avoid excessive refinement caused by rounding.']],
                               4: [['winding-animation-app.png',
                                    'Animation du champ avec Wt, Restart et sauvegarde vidéo',
                                    'Field animation with Wt, Restart and video export',
                                    'Le panneau permet de choisir Wt, de revenir à zéro et d’enregistrer deux '
                                    'tours complets. La case Show arrows affiche le sens du flux.',
                                    'The panel lets you select Wt, return to zero and save two complete cycles. '
                                    'Show arrows displays the flux direction.']]},
               'paragraphs': [],
               'points': []},
              {'id': 'evidence',
               'title': ['Trois bobinages, deux animations de champ', 'Three windings, two field animations'],
               'intro': ['Les trois études gardent les mêmes rayons, entrefer, hauteur d’encoche et longueur '
                         'axiale, N = 204, I = 2,8 A crête et les mêmes perméabilités. Les pôles, les '
                         'encoches et le pas changent ; chaque ouverture vaut la moitié du pas d’encoche. '
                         'Cette comparaison n’isole donc pas l’effet du seul nombre de phases.',
                         'The three studies retain the same radii, air gap, slot height and axial length, N '
                         '= 204, I = 2.8 A peak and permeabilities. Poles, slots and span change; each slot '
                         'opening is half its slot pitch. This comparison therefore does not isolate phase '
                         'count alone.'],
               'paragraphs': [],
               'multiphase_study': True,
               'points': []},
              {'id': 'takeaway',
               'title': ['Vérification, limites et références', 'Verification, limits and references'],
               'intro': ['Un résidu faible vérifie la résolution du système discret. Pour évaluer la précision du champ, nous avons aussi comparé plusieurs maillages à une référence par éléments finis. La comparaison FEMM du 12 novembre 2026 porte uniquement sur le cas triphasé à 36 encoches.',
                         'A small residual checks the solution of the discrete system. To assess field accuracy, we also compared several meshes with a finite element reference. The FEMM comparison dated 12 November 2026 covers only the three-phase, 36-slot case.'],
               'paragraphs': [['La validation intégrée construit FEMM à partir du bobinage actif, des '
                               'courants, de Wt, des dimensions, des perméabilités et de la longueur axiale. '
                               'FEMM reste ouvert sur la solution pour inspecter |B|, les contours et les '
                               'valeurs ponctuelles. Le modèle actuel ne calcule ni saturation, ni pertes '
                               'fer et cuivre, ni couple mécanique, ni rendement.',
                               'Integrated validation builds FEMM from the active winding, currents, Wt, '
                               'dimensions, permeabilities and axial length. FEMM stays open on the solution '
                               'for inspection of |B|, contours and point values. The current model does not '
                               'calculate saturation, iron or copper losses, mechanical torque or '
                               'efficiency.']],
               'validation': True,
               'credits': [['Crédit pour la méthode de bobinage : Dolomites et l’article de Luigi Alberti, '
                            '« Koil: A Tool to Design the Winding of Rotating Electric Machinery », ICEM 2018. '
                            'La version publiée calcule les connexions directement. Une autre version archivée importe le module Koil.',
                            'Winding-method credit: Dolomites and Luigi Alberti’s article, '
                            '“Koil: A Tool to Design the Winding of Rotating Electric Machinery”, ICEM 2018. '
                            'The published version computes the coil connections directly. A second archived version imports the Koil module.']],
               'references': [['Dolomites · méthode de bobinage',
                               'Dolomites · winding method',
                               'https://gitlab.com/LuigiAlberti/dolomites-python'],
                              ['Luigi Alberti · KOIL · ICEM 2018 · p. 805–811',
                               'Luigi Alberti · KOIL · ICEM 2018 · pp. 805–811',
                               'https://doi.org/10.1109/ICELMACH.2018.8507004']],
               'points': []}],
 'reports': ('../reports/rapport-bobinages-multiphases.pdf', '../reports/rapport-bobinages-multiphases.pdf'),
     'report_label': ('Rapport PDF ↗', 'Report · FR PDF ↗'),
 'source_download': 'https://github.com/KhalilEllahLAGHA/Winding-and-flux-analysis-program/archive/refs/heads/main.zip',
 'repo': 'https://github.com/KhalilEllahLAGHA/Winding-and-flux-analysis-program'},
    {'slug': 'dc-motor-cascade-control',
     'title': ('Commande en cascade d’un moteur à courant continu', 'Cascade control of a DC motor'),
     'eyebrow': ('04 / Automatique & conversion', '04 / Control & conversion'),
     'summary': ('À l’ENP d’Alger, j’ai conçu une commande de vitesse en cascade pour un moteur à courant continu. '
                 'J’ai d’abord modélisé l’entraînement par blocs, puis simulé le pont à thyristors et la machine '
                 'avec Simscape Electrical.',
                 'At ENP Algiers, I designed a cascade speed controller for a DC motor. I first modelled the drive '
                 'with Simulink blocks, then simulated the thyristor bridge and motor in Simscape Electrical.'),
     'scope': ('ENP d’Alger · Simulink / Simscape Electrical', 'ENP Algiers · Simulink / Simscape Electrical'),
     'metrics': [('2', 'boucles de régulation imbriquées', 'nested feedback loops'),
                 ('6', 'pulsations par période du réseau', 'pulses per supply cycle'),
                 ('220 V', 'tension efficace entre phases', 'line-to-line RMS supply voltage')],
     'hero_image': ('dc-motor-cascade.svg',
                    'Architecture des deux boucles de commande en cascade',
                    'Block diagram of the two cascade-control loops',
                    'La boucle externe de vitesse fixe la consigne de courant.',
                    'The outer speed loop sets the current reference.'),
     'chapters': [{'id': 'problem',
                   'title': ('Régler la vitesse en agissant sur le courant', 'Controlling speed through armature current'),
                   'intro': ('Quand la charge augmente, le moteur doit produire davantage de couple pour tenir sa '
                             'vitesse. La boucle externe demande alors plus de courant d’induit et la boucle interne '
                             'agit sur le redresseur pour atteindre cette consigne.',
                             'When load increases, the motor needs more torque to hold its speed. The outer loop '
                             'requests more armature current and the inner loop drives the rectifier to reach that target.'),
                   'paragraphs': [('J’ai réglé le PI de vitesse et le PID de courant à partir du modèle de la machine. '
                                   'La boucle de courant répond sur une échelle de temps plus courte que la boucle de '
                                   'vitesse, ce qui laisse au courant le temps de suivre la demande de couple.',
                                   'I tuned the speed PI and current PID from the motor model. The current loop responds '
                                   'on a shorter time scale than the speed loop so that armature current can follow the '
                                   'torque demand.')],
                   'points': [('Actionneur',
                               'Pont triphasé commandé à thyristors.',
                               'Three-phase controlled thyristor bridge.'),
                              ('Boucle interne',
                               'Courant et couple, réponse rapide.',
                               'Current and torque, fast response.'),
                              ('Boucle externe',
                               'Vitesse et rejet des perturbations de charge.',
                               'Speed and load-disturbance rejection.')]},
                  {'id': 'method',
                   'title': ('Du schéma-blocs à Simscape Electrical', 'From block diagram to Simscape Electrical'),
                   'intro': ('J’ai conservé les deux régulateurs et leurs retours de mesure. Le modèle Simscape '
                             'représente les commutations du pont et limite la consigne de courant à ±7 A. Les deux '
                             'essais utilisent des échelons de vitesse à des instants différents.',
                             'I kept both controllers and their feedback paths. The Simscape model includes bridge '
                             'switching and limits the current reference to ±7 A. The two tests apply speed steps '
                             'at different times.'),
                   'paragraphs': [('Les scripts MATLAB calculent les gains à partir des paramètres du moteur et des '
                                   'temps d’établissement visés. Le modèle moyen utilise un gain de 22 V par unité '
                                   'de commande et une constante de temps de 1,67 ms. Dans le modèle commuté, la '
                                   'loi en arc cosinus fixe l’angle d’amorçage.',
                                   'The MATLAB scripts calculate the gains from motor parameters and settling-time '
                                   'targets. The averaged model uses a gain of 22 V per command unit and a 1.67 ms '
                                   'time constant. In the switched model, an inverse-cosine law sets the firing '
                                   'angle.')],
                   'flow': [('Implémentation 1 · Blocs Simulink', 'Implementation 1 · Simulink blocks',
                             'Un bloc du premier ordre représente la tension moyenne du redresseur. Le sous-système '
                             'moteur relie cette tension au courant, puis le couple et la charge à la vitesse. Les '
                             'blocs permettent de suivre le trajet du signal entre les deux correcteurs.',
                             'A first-order block represents the rectifier’s average voltage. The motor subsystem '
                             'relates voltage to current, then motor and load torque to speed. The blocks make the '
                             'signal path through both controllers visible.'),
                            ('Implémentation 2 · Circuit Simscape Electrical', 'Implementation 2 · Simscape Electrical circuit',
                             'Dans Specialized Power Systems, la commande du PID de courant fixe l’angle d’amorçage '
                             'du pont. Un générateur synchronisé au réseau produit les six impulsions. Le pont à '
                             'thyristors et l’inductance de lissage alimentent la machine. Un capteur renvoie le '
                             'courant d’induit et le bloc moteur fournit la vitesse.',
                             'In Specialized Power Systems, the current PID output sets the bridge firing angle. '
                             'A generator synchronized to the AC supply produces the six firing pulses. The thyristor '
                             'bridge and smoothing inductor supply the motor. A sensor feeds back armature current '
                             'and the motor block provides speed.')],
                   'flow_images': {1: [('dc-motor-block-diagram.png',
                                        'Modèle Simulink par blocs avec PI de vitesse, PID de courant et modèle du moteur',
                                        'Block-based Simulink model with speed PI, current PID and motor model',
                                        'Dans la version par blocs, le redresseur est représenté par sa réponse moyenne.',
                                        'In the block-based version, the rectifier is represented by its average response.'),
                                       ('dc-motor-block-diagram-response.png',
                                        'Vitesse, courant d’induit et tension moyenne dans le modèle par blocs',
                                        'Speed, armature current and average voltage in the block-based model',
                                        'Dans cet essai de 4 s, la consigne passe à 1 000, 3 000 puis 1 500 tr/min '
                                        'à 1, 2 et 3 s. Sans limiteur de consigne, le courant atteint 13,08 A.',
                                        'In this 4 s test, the reference steps to 1,000, 3,000 and 1,500 rpm at 1, '
                                        '2 and 3 s. With no reference limiter, current peaks at 13.08 A.')],
                                   2: [('dc-motor-simscape-diagram.png',
                                        'Circuit Simscape avec source triphasée, pont à thyristors et moteur à courant continu',
                                        'Simscape circuit with three-phase supply, thyristor bridge and DC motor',
                                        'La version Simscape détaille les impulsions d’amorçage, le pont et les capteurs.',
                                        'The Simscape version models the firing pulses, bridge and sensors explicitly.')]}},
                  {'id': 'evidence',
                   'title': ('Les résultats dans Simscape', 'The Simscape results'),
                   'intro': ('Dans le scénario Simscape de 20 s, la consigne passe à 1 000 tr/min à 1 s, à 3 000 tr/min '
                             'à 5 s, puis à 1 500 tr/min à 10 s. La vitesse simulée atteint un maximum de 3 004,42 '
                             'tr/min et termine à 1 499,95 tr/min.',
                             'In the 20 s Simscape scenario, the reference steps to 1,000 rpm at 1 s, 3,000 rpm at '
                             '5 s, and 1,500 rpm at 10 s. The simulated speed peaks at 3,004.42 rpm and ends '
                             'at 1,499.95 rpm.'),
                   'image': ('dc-motor-simscape-response.png',
                             'Vitesse, courant d’induit et couple électromagnétique simulés dans Simscape',
                             'Speed, armature current and electromagnetic torque simulated in Simscape',
                             'La consigne de courant atteint sa limite de 7 A. Le courant d’induit culmine à 7,07 '
                             'A. À 3 000 tr/min, le bilan de couple pour la charge simulée donne 6,99 A.',
                             'The current reference reaches its 7 A limit. Armature current peaks at 7.07 A. At '
                             '3,000 rpm, the torque balance for the simulated load gives 6.99 A.'),
                   'extra_images': [('dc-motor-simscape-rectification.png',
                                     'Tension continue du pont et courant d’induit sur une période réseau',
                                     'Bridge DC voltage and armature current over one AC supply cycle',
                                     'Zoom sur une période réseau de 20 ms à 3 000 tr/min de consigne. La tension est '
                                     'mesurée à la sortie continue du pont, en amont de l’inductance de lissage. '
                                     'Le courant d’induit varie de 0,17 A sur cette fenêtre.',
                                     'A 20 ms supply cycle at a 3,000 rpm command. Voltage is measured at the bridge’s '
                                     'DC output, upstream of the smoothing inductor. Armature current varies by '
                                     '0.17 A over this window.')]},
                  {'id': 'takeaway',
                   'title': ('Le réglage vérifié dans Python', 'Cross-checking the tuning in Python'),
                   'intro': ('J’ai retrouvé les gains du PI et du PID avec NumPy et SciPy. Les courbes idéales '
                             'visent un établissement à 1 % en 0,1 s pour le courant et en 1 s pour la vitesse. Le '
                             'point théorique de 220 V continus à 3 000 tr/min correspond à une charge plus forte '
                             'que dans Simscape et demande 17,57 A.',
                             'I reproduced the PI and PID gains in NumPy and SciPy. The ideal responses target 1% '
                             'settling in 0.1 s for current and 1 s for speed. The theoretical 220 V DC operating '
                             'point at 3,000 rpm assumes a heavier load than the Simscape model and requires 17.57 '
                             'A.'),
                   'image': ('dc-motor-response.png',
                             'Réponses normalisées des deux boucles idéales en fonction du temps',
                             'Normalised responses of the two ideal loops over time',
                             'Les courbes Python illustrent séparément les objectifs de réglage des boucles de '
                             'courant et de vitesse.',
                             'The Python plots illustrate the current and speed tuning targets separately.')}],
     'reports': ('../reports/dc-motor-cascade-control-report.pdf', '../reports/dc-motor-cascade-control-report-en.pdf'),
     'repo': 'https://github.com/KhalilEllahLAGHA/DC-motor-cascade-control'},
    {'slug': 'mlp-backpropagation',
     'title': ('Réseau de neurones codé à la main', 'A neural network built from scratch'),
     'eyebrow': ('05 / Intelligence artificielle', '05 / Artificial intelligence'),
     'summary': ('Comprendre comment un réseau apprend : dans ce TP réalisé à deux, nous avons écrit le calcul de la '
                 'sortie et la rétropropagation sous MATLAB, sans toolbox.',
                 'Understand how a network learns: in this two-person lab, we wrote the forward calculation and '
                 'backpropagation in MATLAB without a toolbox.'),
     'scope': ('TP d’équipe de deux · MATLAB', 'Two-person academic lab · MATLAB'),
     'metrics': [('2', 'versions de la propagation', 'propagation implementations'),
                 ('1', 'couche cachée étudiée', 'hidden layer studied'),
                 ('0', 'toolbox de réseaux de neurones', 'neural-network toolboxes')],
     'hero_image': ('mlp-network.svg',
                    'Schéma du perceptron multicouche à une couche cachée',
                    'One-hidden-layer multilayer perceptron diagram',
                    'Les poids relient entrée, couche cachée et sortie.',
                    'Weights connect input, hidden layer and output.'),
     'chapters': [{'id': 'problem',
                   'title': ('Le problème : comprendre la correction des paramètres',
                             'The problem: understand parameter updates'),
                   'intro': ('Un appel à une toolbox peut entraîner un modèle sans montrer comment chaque poids est '
                             'modifié. Ce TP d’intelligence artificielle reconstruit le chemin complet de '
                             'l’apprentissage.',
                             'A toolbox call can train a model without showing how each weight changes. This AI lab '
                             'reconstructs the complete learning path.'),
                   'paragraphs': [('Le projet a été réalisé en binôme à l’ENP. Le perceptron multicouche possède une '
                                   'couche cachée et utilise une activation sigmoïde. Le programme choisit un jeu de '
                                   'données, effectue la propagation avant, calcule l’erreur de sortie et rétropropage '
                                   'le gradient jusqu’aux poids.',
                                   'This ENP project was completed by two students. The multilayer perceptron has one '
                                   'hidden layer and sigmoid activation. The program selects a data set, performs '
                                   'forward propagation, computes output error and backpropagates gradients to the '
                                   'weights.'),
                                  ('La boucle teste la plus grande erreur absolue de sortie de l’observation en '
                                   'cours. Elle utilise la sortie calculée avant la dernière correction des poids. '
                                   'Le programme affiche cette sortie, les poids et le nombre d’itérations.',
                                   'The loop checks the largest absolute output error for the current observation. '
                                   'It uses the output calculated before the last weight update. The program '
                                   'displays that output, the weights and the iteration count.')],
                   'points': [('Entrée',
                               'Jeux d’apprentissage simples et classification binaire.',
                               'Small training sets and binary classification.'),
                              ('Calcul',
                               'Sigmoïde, erreur, gradient, mise à jour des poids.',
                               'Sigmoid, error, gradient and weight updates.'),
                              ('Lecture',
                               'Dernière sortie calculée, poids et nombre d’itérations.',
                               'Last computed output, weights and iteration count.')]},
                  {'id': 'method',
                   'title': ('Deux chemins vers le même gradient', 'Two paths to the same gradient'),
                   'intro': ('La première version privilégie des boucles pédagogiques. La seconde emploie le calcul '
                             'matriciel vectorisé et met aussi à jour les biais.',
                             'The first version favours explicit teaching loops. The second uses vectorised matrix '
                             'operations and also updates biases.'),
                   'paragraphs': [('Cette duplication volontaire aide à suivre les dimensions des vecteurs, les dérivées '
                                   'de la sigmoïde et la circulation de l’erreur d’une couche à l’autre. Elle montre '
                                   'également comment la même logique peut s’exprimer de manière plus compacte en '
                                   'MATLAB.',
                                   'This deliberate duplication helps track vector dimensions, sigmoid derivatives and '
                                   'error flow from layer to layer. It also shows how the same logic can be written more '
                                   'compactly in MATLAB.'),
                                  ('Un mode d’apprentissage en ligne conserve les poids entre exemples successifs. Les '
                                   'fichiers sont séparés entre sélection des données, boucle d’apprentissage, '
                                   'propagation et rétropropagation, afin que chaque étape puisse être étudiée '
                                   'isolément.',
                                   'An online-learning mode carries weights between successive examples. Files separate '
                                   'data selection, training loop, forward propagation and backpropagation so each stage '
                                   'can be inspected independently.')],
                   'points': [('Version 1',
                               'Boucles explicites pour suivre chaque opération.',
                               'Explicit loops for following each operation.'),
                              ('Version 2',
                               'Produits matriciels vectorisés et mise à jour des biais.',
                               'Vectorised matrix products and bias updates.'),
                              ('Organisation',
                               'Fonctions distinctes pour données, propagation et apprentissage.',
                               'Separate functions for data, propagation and learning.')],
                   'image': ('mlp-sequential-training.png',
                             'Illustration de l’apprentissage séquentiel du perceptron',
                             'Illustration of sequential perceptron training',
                             'Chaque saut de la courbe marque le passage à l’observation suivante. Les poids sont conservés.',
                             'Each jump in the curve marks the switch to the next observation. The network retains '
                             'its weights.'),
                   'flow': [('Présenter un exemple',
                             'Present an example',
                             'Les entrées et la réponse attendue définissent ce que le réseau doit apprendre.',
                             'Inputs and the expected response define what the network should learn.'),
                            ('Calculer une sortie',
                             'Calculate an output',
                             'Les couches combinent les entrées avec les poids et les biais.',
                             'The layers combine inputs with weights and biases.'),
                            ('Faire remonter l’erreur',
                             'Backpropagate error',
                             'La rétropropagation indique comment chaque paramètre contribue à l’écart.',
                             'Backpropagation indicates how each parameter contributes to the error.'),
                            ('Corriger et vérifier',
                             'Update and check',
                             'Mettre à jour les poids sur l’observation courante jusqu’au seuil, puis passer à la suivante.',
                             'Update weights on the current observation until the threshold is met, then move to '
                             'the next one.')]},
                  {'id': 'evidence',
                   'title': ('Observer l’apprentissage', 'Watch learning happen'),
                   'intro': ('Les trois essais individuels atteignent leur seuil en 3 709, 528 537 et 5 835 '
                             'itérations sous MATLAB R2024b. Le deuxième jeu démarre avec des poids symétriques et '
                             'exige une sortie proche de 1.',
                             'The three individual runs reach their thresholds in 3,709, 528,537 and 5,835 '
                             'iterations in MATLAB R2024b. The second case starts with symmetric weights and '
                             'requires an output close to 1.'),
                   'paragraphs': [('La sigmoïde vaut 0,5 en zéro, où sa pente vaut 0,25. Pour atteindre 0,999, son '
                                   'entrée doit dépasser environ 6,91. La pente tombe alors sous 0,001, ce qui '
                                   'réduit les corrections de poids.',
                                   'At zero input, the sigmoid equals 0.5 and its slope is 0.25. Reaching 0.999 '
                                   'requires an input of about 6.91 or higher. The slope then falls below 0.001, '
                                   'reducing weight updates.'),
                                  ('Le dépôt public conserve les fonctions MATLAB et la licence MIT. Le rapport du TP '
                                   'reste la meilleure entrée pour relier équations, choix d’implémentation et figures.',
                                   'The public repository contains MATLAB functions under the MIT licence. The lab '
                                   'report is the best entry point for connecting equations, implementation choices and '
                                   'figures.')],
                   'points': [],
                   'image': ('mlp-convergence.png',
                             'Courbe de convergence de l’erreur pendant l’apprentissage',
                             'Training-error convergence chart',
                             'Les trois courbes suivent l’erreur maximale de chaque essai individuel sur des axes '
                             'logarithmiques.',
                             'The three curves track the maximum output error in each individual run on logarithmic axes.')},
                  {'id': 'takeaway',
                   'title': ('Ce que démontre le TP', 'What the lab demonstrates'),
                   'intro': ('Dans le quatrième jeu, chaque observation atteint son propre seuil. Le réseau '
                             'conserve les poids au passage d’une observation à la suivante.',
                             'In the fourth data set, each observation reaches its own threshold. The network '
                             'retains the weights when moving from one observation to the next.'),
                   'paragraphs': [('Avec les poids finaux arrondis du rapport, les trois sorties estimées sont '
                                   'proches de 0,995 pour des cibles de 1, 0 et 1. Pour vérifier ce que le réseau a '
                                   'retenu, il faut évaluer les trois observations avec les mêmes poids finaux, '
                                   'sans nouvelle correction.',
                                   'Using the rounded final weights in the report gives estimated outputs near '
                                   '0.995 for targets of 1, 0 and 1. Checking what the network retained requires '
                                   'evaluating all three observations with the same final weights and no further '
                                   'updates.')],
                   'points': []}],
     'reports': ('../reports/mlp-backpropagation-report.pdf', '../reports/mlp-backpropagation-report-en.pdf'),
     'repo': 'https://github.com/KhalilEllahLAGHA/mlp-backpropagation-matlab'},
    {'slug': 'power-electronics-labs',
     'title': ('Travaux pratiques d’électronique de puissance', 'Power electronics laboratory work'),
     'eyebrow': ('06 / Conversion de puissance', '06 / Power conversion'),
     'summary': ('Dans trois TP collectifs à l’ENP, nous avons comparé les tensions et les courants de redresseurs '
                 'à diodes et à thyristors par le calcul, la simulation et des mesures sur banc.',
                 'In three group labs at ENP, we compared voltages and currents in diode and thyristor rectifiers '
                 'using calculations, simulations and bench measurements.'),
     'scope': ('ENP d’Alger · 2023–2024 et 2024–2025', 'ENP Algiers · 2023–2024 and 2024–2025'),
     'metrics': [('3', 'comptes rendus collectifs', 'group lab reports'),
                 ('AC → DC', 'conversion étudiée', 'conversion studied'),
                 ('V · A', 'tension et courant observés', 'observed voltage and current')],
     'hero_image': ('power-electronics-bridge-diodes.jpg',
                    'Schéma du redresseur triphasé à diodes tiré du compte rendu d’origine',
                    'Three-phase diode bridge diagram from the original lab report',
                    'Sur ce pont, les deux groupes de trois diodes relient la charge aux phases de tension maximale '
                    'et minimale.',
                    'The two groups of three diodes connect the load to the phases with the highest and lowest '
                    'voltages.'),
     'chapters': [{'id': 'problem',
                   'title': ('Le problème : expliquer la forme des tensions et des courants',
                             'The problem: explain voltage and current waveforms'),
                   'intro': ('Le passage du courant alternatif au continu se lit dans un schéma, une équation et une '
                             'forme d’onde mesurée. Ces TP rassemblent ces vues pour comprendre les écarts entre idéal '
                             'et réel.',
                             'AC-to-DC conversion can be read through a circuit, an equation and a measured waveform. '
                             'These labs bring those views together to understand gaps between ideal and real '
                             'behaviour.'),
                   'paragraphs': [('En 2023–2024, nous avons étudié le redresseur triphasé à diodes et le pont '
                                   'mixte monophasé. En 2024–2025, nous avons examiné le lissage du courant et '
                                   'l’empiétement pendant la commutation.',
                                   'In 2023–2024, we studied the three-phase diode rectifier and the single-phase '
                                   'semi-controlled bridge. In 2024–2025, we examined current smoothing and '
                                   'commutation overlap.'),
                                  ('Nous étions quatre pour les deux premières études et trois pour la dernière. '
                                   'Chaque compte rendu nomme les membres du groupe et présente ses relevés.',
                                   'Four of us worked on the two earlier studies and three on the last one. Each '
                                   'report names the group members and presents their readings.')],
                   'points': [('Redressement',
                               'Chemin du courant dans les topologies à diodes et thyristors.',
                               'Current paths in diode and thyristor topologies.'),
                              ('Commande',
                               'Effet de l’angle d’amorçage sur un pont mixte.',
                               'Effect of firing angle in a semi-controlled bridge.'),
                              ('Qualité',
                               'Lissage, ondulation et empiètement de commutation.',
                               'Smoothing, ripple and commutation overlap.')]},
                  {'id': 'method',
                   'title': ('Du calcul à la forme d’onde', 'From calculation to waveform'),
                   'intro': ('Pour chaque montage, nous avons identifié les composants conducteurs, calculé la '
                             'tension moyenne et comparé les formes d’onde simulées aux relevés du banc.',
                             'For each circuit, we identified the conducting devices, calculated the mean voltage '
                             'and compared simulated waveforms with bench records.'),
                   'paragraphs': [('Pour le pont triphasé, le schéma de conduction explique la succession des diodes '
                                   'actives et la tension redressée. Pour le pont mixte monophasé, les thyristors '
                                   'ajoutent une variable de commande : l’angle d’amorçage change la tension moyenne et '
                                   'la forme d’onde.',
                                   'For the three-phase bridge, conduction paths explain the active diode sequence and '
                                   'rectified voltage. In the single-phase semi-controlled bridge, thyristors add a '
                                   'control variable: firing angle changes average voltage and waveform.'),
                                  ('Dans l’étude du lissage, nous avons changé la position du noyau de la bobine '
                                   'pour observer l’ondulation du courant. Nous avons ensuite examiné le transfert '
                                   'du courant entre deux phases.',
                                   'In the smoothing study, we moved the inductor core to observe changes in '
                                   'current ripple. We then examined how current transfers between two phases.')],
                   'points': [('Prévoir',
                               'Déduire la tension et les séquences de conduction.',
                               'Derive voltage and conduction sequences.'),
                              ('Simuler',
                               'Suivre les courants et les tensions dans les modèles Simulink.',
                               'Trace currents and voltages in the Simulink models.'),
                              ('Mesurer',
                               'Comparer les formes d’onde au banc de TP.',
                               'Compare waveforms at the lab bench.')],
                   'image': ('power-electronics-lab-waveform.jpg',
                             'Forme d’onde issue des mesures du TP d’électronique de puissance',
                             'Waveform from the power-electronics laboratory report',
                             'Sur ce relevé, huit divisions de 2,5 ms couvrent une période du réseau à 50 Hz.',
                             'On this trace, eight 2.5 ms divisions cover one cycle of the 50 Hz supply.'),
                   'flow': [('Lire la topologie',
                             'Read the topology',
                             'Identifier les composants qui conduisent à chaque instant.',
                             'Identify the devices conducting at each instant.'),
                            ('Prévoir la réponse',
                             'Predict the response',
                             'Relier la conduction à la tension moyenne et à l’ondulation attendues.',
                             'Connect conduction to expected average voltage and ripple.'),
                            ('Confronter',
                             'Compare',
                             'Comparer les moyennes calculées aux simulations et aux mesures.',
                             'Compare calculated averages with simulations and measurements.'),
                            ('Expliquer les écarts',
                             'Explain differences',
                             'Examiner le rôle du lissage, des défauts de diode et de la commutation.',
                             'Examine the effects of smoothing, diode faults and commutation.')]},
                  {'id': 'evidence',
                   'title': ('Trois comptes rendus à parcourir', 'Three reports to explore'),
                   'intro': ('À courant égal, le pont triphasé à six diodes fournit presque deux fois la tension '
                             'moyenne du montage à trois diodes. Son ondulation relative est plus faible.',
                             'At the same current, the six-diode bridge produces nearly twice the mean voltage of '
                             'the three-diode circuit. Its relative ripple is lower.'),
                   'paragraphs': [('Pour comparer les relevés, nous divisons la moitié de la tension crête à crête '
                                   'par la tension moyenne. Sur le pont complet, les extrema sont 320 et 290 V pour '
                                   'une moyenne de 310 V. Le rapport vaut donc 15/310, soit 4,84 %.',
                                   'To compare readings, we divide half the peak-to-peak voltage by the mean '
                                   'voltage. On the full bridge the maximum and minimum are 320 and 290 V, with a '
                                   'mean of 310 V. The ratio is 15/310, or 4.84%.'),
                                  ('Lors de l’essai avec deux diodes retirées, le banc indique 210 V. Le schéma '
                                   'idéal avec deux diodes du groupe supérieur ouvertes donne 155 V à partir des '
                                   '310 V du pont sain. Pour expliquer cet écart, il faudrait vérifier les '
                                   'positions des diodes et la mesure de la moyenne.',
                                   'With two diodes removed, the bench reading was 210 V. The ideal circuit with '
                                   'two open diodes in the upper group predicts 155 V from the healthy bridge value '
                                   'of 310 V. Explaining the gap would require checking the diode positions and the '
                                   'mean voltage reading.')],
                   'points': [('P3 / PD3',
                               'À 3 A, le montage à trois diodes fournit 160 V avec 31,25 % d’ondulation. Le pont '
                               'complet fournit 310 V avec 4,84 % d’ondulation.',
                               'At 3 A, the three-diode circuit delivers 160 V with 31.25% ripple. The full bridge '
                               'delivers 310 V with 4.84% ripple.'),
                              ('Pont mixte',
                               'Sur charge résistive, la tension moyenne mesurée passe de 230 à 55 V quand l’angle '
                               'd’amorçage passe de 12,6° à 120°.',
                               'With a resistive load, measured mean voltage falls from 230 to 55 V as the firing '
                               'angle increases from 12.6° to 120°.'),
                              ('Commutation',
                               'Dans l’essai de commutation à trois diodes, la tension moyenne passe de 156 V à 1,5 '
                               'A à 151 V à 7 A. La chute due au seul empiétement explique une partie de cet écart.',
                               'In the three-diode commutation test, mean voltage falls from 156 V at 1.5 A to 151 '
                               'V at 7 A. Commutation overlap accounts for part of this drop.')],
                   'image': ('power-electronics-commutation.jpg',
                             'Tensions des groupes supérieur et inférieur du pont à l’oscilloscope',
                             'Oscilloscope readings from the upper and lower diode groups',
                             'Les deux voies montrent comment les groupes de diodes contribuent à la tension de sortie.',
                             'The two traces show how each diode group contributes to the output voltage.')},
                  {'id': 'takeaway',
                   'title': ('Pourquoi ces TP comptent', 'Why these labs matter'),
                   'intro': ('Le suivi des diodes conductrices explique le nombre de pulsations. Les mesures '
                             'montrent ensuite comment l’inductance de lissage et l’angle d’amorçage modifient les '
                             'formes d’onde.',
                             'Tracing the conducting diodes explains the pulse count. Measurements then show how '
                             'the smoothing inductor and firing angle affect the waveforms.'),
                   'paragraphs': [('Les comptes rendus sont classés par sujet et par année universitaire. Chacun '
                                   'rassemble les schémas, les calculs et les observations du groupe.',
                                   'The reports are listed by subject and academic year. Each includes the group’s '
                                   'circuit diagrams, calculations and observations.')],
                   'points': []}],
     'reports': None,
     'extra_reports': [('../reports/tp-redressement-triphase-diodes.pdf',
                        'Redressement triphasé à diodes · 2023–2024',
                        'Three-phase diode rectifier · 2023–2024'),
                       ('../reports/tp-pont-mixte-monophase.pdf',
                        'Pont mixte monophasé · 2023–2024',
                        'Single-phase semi-controlled bridge · 2023–2024'),
                       ('../reports/tp-redressement-lissage-commutation.pdf',
                        'Lissage et commutation · 2024–2025',
                        'Smoothing and commutation · 2024–2025')],
     'repo': None},
]


# Keep each engineering project in the navigation once.
PAGES = [GRID] + sorted(PAGES, key=lambda p: [
    "foc-induction-motor", "pemfc-internship", "power-grid-analysis",
    "winding-flux-analysis", "dc-motor-cascade-control",
    "power-electronics-labs", "mlp-backpropagation"
].index(p["slug"])) + [PLC]
PAGES.insert(3, LIFT)


def clean(value):
    return escape(str(value), quote=True)


def translated(pair):
    return f'<span lang="fr">{clean(pair[0])}</span><span lang="en">{clean(pair[1])}</span>'


def translated_label(pair):
    return translated(pair).replace("DC–DC", '<span class="unit-group">DC–DC</span>')


def asset_version(filename):
    """Refresh hosted CSS/JS when their content changes, including repeat builds."""
    content = (Path(__file__).resolve().parent / filename).read_bytes().replace(b'\r\n', b'\n')
    return sha256(content).hexdigest()[:12]


CHAPTER_LABELS = {
    "problem": ("Contexte", "Problem"),
    "method": ("Méthode", "Method"),
    "evidence": ("Résultats", "Results"),
    "takeaway": ("Bilan", "Takeaways"),
}


IMAGE_SIZES = {
    "dc-motor-cascade.svg": (1200, 500), "dc-motor-response.png": (1920, 819),
    "dc-motor-block-diagram.png": (4293, 1888), "dc-motor-simscape-diagram.png": (5521, 2050),
    "dc-motor-block-diagram-response.png": (1508, 1104),
    "dc-motor-simscape-response.png": (1515, 1104), "dc-motor-simscape-rectification.png": (1515, 770),
    "foc-control.svg": (1100, 760), "foc-speed-tracking.png": (1350, 690),
    "foc-response-context.png": (1875, 1785), "foc-simscape-scopes.png": (2133, 1258),
    "foc-simscape-speed.png": (1190, 692),
    "foc-simscape-drive-torque.png": (1168, 690),
    "foc-simscape-phase.png": (1156, 666),
    "foc-simscape-dq.png": (1168, 691),
    "foc-simscape-torque.png": (1392, 713),
    "foc-simscape-voltage-7seg.png": (1566, 1071),
    "foc-simscape-voltage-4seg.png": (1566, 1071),
    "foc-simscape-carrier-slow.png": (1819, 1445),
    "grid-interface.png": (1915, 1003), "grid-loadflow-iterations.png": (1406, 656),
    "grid-transient-stability.png": (1406, 656), "mlp-convergence.png": (1152, 640),
    "mlp-network.svg": (1200, 560), "mlp-sequential-training.png": (1152, 544),
    "power-electronics-bridge-diodes.jpg": (1076, 328),
    "power-electronics-lab-waveform.jpg": (764, 627),
    "power-electronics-commutation.jpg": (1200, 904),
    "pemfc-bench.png": (1219, 829), "pemfc-holdout.png": (4380, 2460),
    "winding-flux-heatmap.png": (1152, 720), "winding-flux-lines.png": (1152, 720),
    "winding-mmf.png": (4644, 2070),
    "winding-parameters-app.png": (1440, 960),
    "winding-machine-app.png": (1440, 960),
    "winding-mmf-app.png": (1440, 960),
    "winding-mesh-app.png": (1440, 960),
    "winding-animation-app.png": (1200, 760),
    "winding-flux-lines-app.png": (1680, 1050),
    "winding-b-map-app.png": (1440, 960),
    "winding-femm-convergence.png": (1500, 920),
    "winding-femm-profiles.png": (1600, 1040),

}


def image(path, alt_fr, alt_en, *, eager=False):
    digest = sha256((Path(__file__).resolve().parent.parent / 'assets/projects' / path).read_bytes()).hexdigest()[:12]
    source = f"../assets/projects/{clean(path)}?v={digest}"
    width, height = IMAGE_SIZES[path]
    return (
        f'<a class="figure-link" href="{source}" target="_blank" rel="noopener" '
        f'aria-label="{clean(alt_fr)} — Ouvrir l’image en grand" '
        f'data-label-fr="{clean(alt_fr)} — Ouvrir l’image en grand" '
        f'data-label-en="{clean(alt_en)} — View full-size image">'
        f'<img src="{source}" alt="{clean(alt_fr)}" '
        f'data-alt-fr="{clean(alt_fr)}" data-alt-en="{clean(alt_en)}" '
        f'width="{width}" height="{height}" '
        f'loading="{"eager" if eager else "lazy"}" '
        f'{"fetchpriority=\"high\"" if eager else "decoding=\"async\""}>'
        '<span class="figure-zoom" aria-hidden="true">'
        + translated(("Toucher pour agrandir ↗", "Tap to enlarge ↗")) + '</span></a>'
    )


def figure(spec, *, hero=False):
    path, alt_fr, alt_en, caption_fr, caption_en = spec
    picture = image(path, alt_fr, alt_en, eager=hero)
    if hero:
        return (
            '<figure class="hero-art">' + picture +
            '<figcaption><span>' + translated((caption_fr, caption_en)) +
            '</span><small>FIG. 01</small></figcaption></figure>'
        )
    preserve_aspect = (path == 'foc-response-context.png'
                       or path.startswith('dc-motor-block-diagram')
                       or path.startswith('dc-motor-simscape-')
                       or path.startswith('foc-simscape-')
                       or (path.startswith('winding-') and path.endswith('-app.png'))
                       or path.startswith('winding-femm-'))
    figure_class = 'figure figure-context' if preserve_aspect else 'figure'
    return (
        f'<figure class="{figure_class}">' + picture +
        '<figcaption><strong>FIGURE</strong><span>' + translated((caption_fr, caption_en)) +
        '</span></figcaption></figure>'
    )


def artifact_links(page):
    links = []
    if page.get("source_download"):
        links.append(f'<a href="{clean(page["source_download"])}">'
                     + translated(('Télécharger le code source · ZIP', 'Download the source code · ZIP')) + '</a>')
    if page.get("reports"):
        fr, en = page["reports"]
        download = f' download="{clean(page["report_download"])}"' if page.get("report_download") else ''
        links.append(
            f'<a class="report-link" data-fr="{clean(fr)}" data-en="{clean(en)}" '
            f'href="{clean(fr)}" target="_blank" rel="noopener"{download}>'
            + translated(page.get("report_label", ("Lire le rapport complet · PDF", "Read the full report · PDF"))) + '</a>'
        )
    for url, label_fr, label_en in page.get("extra_reports", []):
        links.append(f'<a href="{clean(url)}" target="_blank" rel="noopener">{translated((label_fr, label_en))} · PDF</a>')
    if page.get("repo"):
        links.append(f'<a href="{clean(page["repo"])}" target="_blank" rel="noopener">{translated(("Explorer le code", "Explore the code"))} · GitHub</a>')
    return '<div class="artifact-row">' + ''.join(links) + '</div>' if links else ''


LABEL_EN = {
    "Données": "Inputs", "Matrices": "Matrices", "Question": "Question", "Machine": "Motor",
    "Orientation": "Orientation", "Alimentation": "Supply", "Bobinage": "Winding",
    "Connexions": "Connections", "Cohérence": "Consistency", "FMM": "MMF",
    "Maillage": "Mesh", "Solveur": "Solver", "Actionneur": "Actuator",
    "Boucle interne": "Inner loop", "Boucle externe": "Outer loop", "Modéliser": "Model",
    "Régler": "Tune", "Recouper": "Cross-check", "Entrée": "Inputs", "Calcul": "Calculation",
    "Lecture": "Readout", "Version 1": "Version 1", "Version 2": "Version 2",
    "Organisation": "Structure", "Redressement": "Rectification", "Commande": "Control",
    "Qualité": "Waveform quality", "Prévoir": "Predict", "Simuler": "Simulate", "Mesurer": "Measure",
    "Pont mixte": "Semi-controlled bridge",
    "Objectif": "Goal", "Flux": "Flux", "Couple": "Torque",
}


def winding_validation():
    """Measured 2026-11-12 audit results, not acceptance thresholds.

    Presets: physics-audit-corrected-{low,mid,high}/physics_comparison.json.
    Refined reference: physics-audit-high-fine-reference/physics_comparison.json
    and physics-audit-extra-fine/convergence.json. Radial order is rotor,
    air gap, tooth/slot band, yoke; angular counts use the 5-degree slot case.
    """
    def table(rows, caption, label):
        headers = [
            ('Maillage réseau', 'Network mesh'),
            ('Couches radiales', 'Radial layers'),
            ('Grille angulaire', 'Angular grid'),
            ('Cellules', 'Cells'),
            ('Écart du pic |Br|', 'Peak |Br| error'),
            ('Erreur Br signée', 'Signed Br error'),
            ('Erreur Bθ signée', 'Signed Bθ error'),
        ]
        body = []
        for name, layers, angles, cells, peak, br, btheta in rows:
            def percent(value, places):
                number = f'{value:.{places}f}'
                return translated((number.replace('.', ',') + ' %', number + '%'))
            values = [clean(layers), clean(angles), clean(cells),
                      percent(peak, 3) if peak is not None else '—',
                      percent(br, 2), percent(btheta, 2)]
            body.append('<tr><th scope="row">' + translated(name) + '</th>'
                        + ''.join('<td>' + value + '</td>' for value in values) + '</tr>')
        return (
            '<p class="winding-table-hint">'
            + translated(('Faire défiler le tableau pour voir toutes les valeurs →',
                          'Scroll the table to see all values →')) + '</p>'
            '<div class="winding-table-scroll" role="region" tabindex="0" '
            f'aria-label="{clean(label[0])}" data-label-fr="{clean(label[0])}" '
            f'data-label-en="{clean(label[1])}"><table class="winding-table">'
            '<caption>' + translated(caption) + '</caption><thead><tr>'
            + ''.join('<th scope="col">' + translated(h) + '</th>' for h in headers)
            + '</tr></thead><tbody>' + ''.join(body) + '</tbody></table></div>'
        )

    presets = [
        (('Bas', 'Low'), '3 / 5 / 3 / 3', '72 · 5° · d=1', '1 008',
         0.2678520956779109, 14.07514663173804, 33.30397508655229),
        (('Moyen', 'Mid'), '10 / 10 / 10 / 10', '216 · 1.667° · d=3', '8 640',
         0.06732397429058047, 7.560621009583911, 43.32410848275632),
        (('Haut', 'High'), '20 / 30 / 20 / 20', '720 · 0.5° · d=10', '64 800',
         0.033006160322406226, 2.7344774684462463, 12.142890485828302),
    ]
    refined = [
        (('Haut', 'High'), '20 / 30 / 20 / 20', '720 · 0.5° · d=10', '64 800',
         0.007755132909209209, 2.685158636287719, 12.009316433074101),
        (('Raffinement supplémentaire', 'Additional refinement'),
         '40 / 60 / 40 / 40', '1 440 · 0.25° · d=20', '259 200',
         None, 0.9041802548068536, 5.322068554021697),
    ]
    case = (
        'Cas comparé : 36 encoches, 4 pôles, pas 9, double couche, 204 spires, '
        'I = 2,8 A crête, Wt = 90°, ouverture d’encoche 5°, entrefer 1 mm et longueur axiale 110 mm. '
        'Les deux modèles imposent μr = 4 000 dans le fer, un courant axial homogénéisé dans les encoches '
        'et un flux normal nul au rayon d’arbre et à la frontière externe.',
        'Compared case: 36 slots, 4 poles, span 9, double layer, 204 turns, '
        'I = 2.8 A peak, Wt = 90°, 5° slot opening, 1 mm air gap and 110 mm axial length. '
        'Both models prescribe iron μr = 4,000, homogenised axial slot current '
        'and zero normal flux at the shaft radius and outer boundary.',
    )
    definitions = (
        'Pour chaque composante B, l’erreur de courbe est le RMS de (Bréseau − BFEMM) divisé par le RMS '
        'de BFEMM, sur tous les échantillons signés. C’est la norme L2 normalisée : les signes et les '
        'écarts locaux comptent, y compris près de zéro. L’écart du pic compare seulement les maxima '
        'de |Br| ; il ne mesure pas la forme de la courbe.',
        'For each component B, curve error is RMS(Bnetwork − BFEMM) divided by RMS(BFEMM), '
        'over all signed samples. This is the normalised L2 error: polarity and local differences '
        'count, including near zero. Peak error compares only the maxima of |Br|; '
        'it does not measure curve shape.',
    )
    sampling = (
        'Dans chaque comparaison, FEMM et le réseau sont échantillonnés aux mêmes rayons et angles '
        'd’une couronne proche du milieu de l’entrefer. Le nombre de points est celui des cellules '
        'angulaires. Entre les préréglages, ces points et le rayon de la couronne peuvent changer : '
        'ce tableau documente les réglages réels de l’application, sans constituer une étude à '
        'échantillonnage fixe. Ordre des couches radiales : rotor / entrefer / dents-encoches / culasse. '
        'Grille angulaire : nombre de cellules · pas Δθ · diviseur d.',
        'Within each comparison, FEMM and the network use identical radii and angles on a ring '
        'near the middle of the air gap. The point count equals the angular cell count. '
        'Across presets, those locations and the selected ring radius can change: this table '
        'documents actual application settings rather than a fixed-sample convergence study. '
        'Radial-layer order: rotor / air gap / tooth-slot band / yoke. '
        'Angular grid: cell count · step Δθ · divider d.',
    )
    findings = (
        'Le maillage moyen reproduit le pic à 0,067 %, mais son erreur de courbe est de 7,56 % '
        'sur Br et 43,32 % sur Bθ. Le maillage haut réduit ces erreurs à 2,73 % et 12,14 %. '
        'L’erreur Bθ n’est pas monotone entre les trois préréglages ; le maximum seul masquerait '
        'les écarts locaux près des bords d’encoches.',
        'The mid mesh matches the peak within 0.067%, but its curve errors are 7.56% '
        'for Br and 43.32% for Bθ. The high mesh reduces these to 2.73% and 12.14%. '
        'Bθ error is not monotonic across the three presets; the peak alone would hide '
        'local differences near slot edges.',
    )
    refinement = (
        'La référence FEMM standard utilise des segments d’arc de 1° et une taille de maille '
        'd’entrefer égale à entrefer/4. Une référence distincte plus fine utilise 0,25° et '
        'entrefer/12. Les deux lignes ci-dessous utilisent cette référence affinée ; les '
        'valeurs du réseau à 259 200 cellules sont interpolées aux positions fixes de la '
        'référence à 720 points. L’écart du pic n’a pas été enregistré pour ce dernier calcul.',
        'The standard FEMM reference uses 1° arc segments and air-gap mesh size gap/4. '
        'A separate finer reference uses 0.25° and gap/12. Both rows below use this refined '
        'reference; the 259,200-cell network values are interpolated to its fixed 720 sample '
        'locations. Peak error was not recorded for that last calculation.',
    )
    limits = (
        'Ces résultats vérifient le modèle magnétique linéaire implémenté. La perméabilité '
        'imposée ne représente pas la saturation ; il ne s’agit pas d’une validation expérimentale. '
        'Aucune tolérance d’acceptation automatique n’est appliquée. Le raffinement réduit '
        'les écarts résiduels, en particulier la composante tangentielle près des encoches.',
        'These results check the implemented linear magnetic model. Prescribed permeability '
        'does not represent saturation; this is not experimental validation. No automatic '
        'acceptance tolerance is applied. Refinement reduces remaining discrepancies, '
        'especially the tangential component near slots.',
    )
    return (
        '<div class="winding-validation"><div class="winding-case"><h3>'
        + translated(('Un même cas physique', 'One shared physical case'))
        + '</h3><p>' + translated(case) + '</p></div>'
        '<div class="winding-error-definition"><h3>'
        + translated(('Deux mesures différentes', 'Two different measurements'))
        + '</h3><p>' + translated(definitions) + '</p>'
        '<p class="winding-formula"><span lang="fr">E<sub>courbe</sub> = 100 × '
        '√[Σ(B<sub>réseau</sub> − B<sub>FEMM</sub>)² / ΣB<sub>FEMM</sub>²]</span>'
        '<span lang="en">E<sub>curve</sub> = 100 × '
        '√[Σ(B<sub>network</sub> − B<sub>FEMM</sub>)² / ΣB<sub>FEMM</sub>²]</span></p></div>'
        + table(presets,
                ('Préréglages de l’application · référence FEMM standard',
                 'Application presets · standard FEMM reference'),
                ('Tableau des préréglages et erreurs, défilement horizontal disponible',
                 'Preset and error table, horizontal scrolling available'))
        + '<p class="winding-table-note">' + translated(sampling) + '</p>'
        + '<div class="winding-finding"><p>' + translated(findings) + '</p></div>'
        + figure(('winding-femm-convergence.png',
                  'Erreurs du champ radial et tangentiel selon le maillage du réseau, avec références FEMM distinguées',
                  'Radial and tangential field errors versus network mesh, with FEMM references distinguished',
                  'Erreurs de courbes signées : les préréglages et le contrôle avec référence affinée restent distingués.',
                  'Signed-curve errors: application presets remain separate from the refined-reference check.'))
        + '<h3 class="winding-refined-title">'
        + translated(('Contrôle avec une référence FEMM affinée', 'Check against a refined FEMM reference'))
        + '</h3><p>' + translated(refinement) + '</p>'
        + table(refined,
                ('Deux maillages réseau · même référence FEMM affinée',
                 'Two network meshes · same refined FEMM reference'),
                ('Tableau avec référence affinée, défilement horizontal disponible',
                 'Refined-reference table, horizontal scrolling available'))
        + figure(('winding-femm-profiles.png',
                  'Comparaison point par point des courbes Br et Bθ signées du réseau et de FEMM',
                  'Point-by-point comparison of signed Br and Bθ curves from the network and FEMM',
                  'Les courbes signées révèlent les différences locales que la comparaison des pics ne voit pas.',
                  'Signed curves reveal local differences that a peak comparison does not show.'))
        + '<p class="winding-limit">' + translated(limits) + '</p></div>'
    )


def winding_multiphase_study():
    """Two accessible players share the bilingual copy instead of duplicating video."""
    asset_root = Path(__file__).resolve().parent.parent / 'assets/projects'

    def media_url(filename):
        digest = sha256((asset_root / filename).read_bytes()).hexdigest()[:12]
        return '../assets/projects/' + clean(filename) + '?v=' + digest

    def player(stem, title, label, description):
        source = media_url(stem + '.mp4')
        poster = media_url(stem + '-poster.jpg')
        return (
            '<figure class="winding-video"><figcaption><h3>' + translated(title) + '</h3><p>'
            + translated(description) + '</p></figcaption>'
            + '<video controls playsinline loop preload="metadata" width="1600" height="900" '
            + 'poster="' + poster + '" aria-label="' + clean(label[0]) + '" '
            + 'data-label-fr="' + clean(label[0]) + '" data-label-en="' + clean(label[1]) + '">'
            + '<source src="' + source + '" type="video/mp4">'
            + translated(('Votre navigateur ne lit pas cette vidéo.', 'Your browser cannot play this video.'))
            + '</video><a class="winding-video-download" href="' + source + '" download>'
            + translated(('Télécharger la vidéo MP4', 'Download the MP4 video')) + '</a></figure>'
        )

    table = (
        '<div class="winding-study-table-scroll"><table class="winding-study-table"><caption>'
        + translated(('Trois bobinages · double couche', 'Three windings · double layer'))
        + '</caption><thead><tr><th>' + translated(('Phases', 'Phases'))
        + '</th><th>' + translated(('Encoches', 'Slots')) + '</th><th>'
        + translated(('Pôles totaux', 'Total poles')) + '</th><th>'
        + translated(('Pas · encoches', 'Span · slots')) + '</th></tr></thead><tbody>'
        + '<tr><th>3</th><td>36</td><td>4</td><td>9</td></tr>'
        + '<tr><th>2</th><td>24</td><td>4</td><td>6</td></tr>'
        + '<tr><th>5</th><td>45</td><td>8</td><td>5</td></tr>'
        + '</tbody></table></div>'
    )
    default = player(
        'winding-default-flux',
        ('Cas par défaut : 3 phases · 36 encoches · 4 pôles · pas 9',
         'Default: 3 phases · 36 slots · 4 poles · span 9'),
        ('Animation du flux et de la densité magnétique du cas triphasé par défaut',
         'Flux and magnetic-density animation of the default three-phase case'),
        ('Les trois courants A, B et C, décalés de 120°, sont affichés avec leurs valeurs instantanées. '
         'Le champ dominant comporte quatre pôles. Les contours représentent Az et les couleurs '
         '|B| en teslas ; les effets des encoches et des harmoniques restent visibles.',
         'The three currents A, B and C, separated by 120°, are displayed with their instantaneous values. '
         'The dominant field has four poles. Contours represent Az and colours show |B| in tesla; '
         'slot and harmonic effects remain visible.')
    )
    five_phase = player(
        'winding-five-phase-flux',
        ('Étude pentaphasée : 5 phases · 45 encoches · 8 pôles · pas 5',
         'Five-phase study: 5 phases · 45 slots · 8 poles · span 5'),
        ('Animation du flux et de la densité magnétique : cinq phases, 45 encoches, huit pôles et pas 5',
         'Flux and magnetic-density animation: five phases, 45 slots, eight poles and span 5'),
        ('Les cinq courants A, B, C, D et E sont affichés et animés, avec des décalages de 72° '
         'et leurs valeurs instantanées. Le calcul conserve exactement 45 encoches, 8 pôles visés et '
         'un pas de 5. Le nombre de phases électriques et le nombre de pôles du champ sont '
         'deux grandeurs distinctes : les cinq courants alimentent ici un bobinage visant huit pôles.',
         'All five currents A, B, C, D and E are displayed and animated, with 72° offsets '
         'and instantaneous values. The calculation retains exactly 45 slots, 8 intended poles '
         'and span 5. Electrical phase count and field pole count are separate quantities: '
         'the five currents supply a winding whose intended working field has eight poles.')
    )
    finding = (
        '<aside class="winding-study-finding"><h3>'
        + translated(('Cinq phases électriques et un bobinage à huit pôles', 'Five electrical phases and an eight-pole winding'))
        + '</h3><p>' + translated((
            'Avec 8 pôles et 45 encoches, le pas polaire vaut 5,625 encoches. Le pas de bobine retenu est de 5 encoches, soit 160° électriques. Le facteur de pas vaut environ 0,98481 et le facteur de bobinage du fondamental utile environ 0,96888. Les cinq courants, décalés de 72°, contribuent donc à une composante utile à huit pôles fortement couplée au bobinage. À 90° électriques, la composante radiale de l’induction dans l’entrefer atteint 0,944865 T à l’ordre spatial 4 et 0,117748 T à l’ordre 1. Cette dernière composante représente 12,46 % de l’amplitude utile.',
            'With 8 poles and 45 slots, the pole pitch is 5.625 slots. The selected coil span is 5 slots, or 160° electrical. The pitch factor is about 0.98481 and the useful fundamental winding factor about 0.96888. The five currents, separated by 72°, therefore contribute to a useful eight-pole component strongly coupled to the winding. At 90 electrical degrees, radial flux density in the air gap has an amplitude of 0.944865 T at spatial order 4 and 0.117748 T at order 1. The latter is 12.46% of the working component.'
        )) + '</p><p>' + translated((
            'La qualité du champ s’étudie en distinguant le fondamental utile des '
            'composantes parasites. Leur incidence sur les pertes ou les ondulations de '
            'couple demande un modèle adapté à la machine et à son fonctionnement. '
            'Cette simulation à perméabilités imposées ne calcule ni les pertes, ni le '
            'couple, ni le rendement ; la vidéo ne constitue donc pas une mesure d’efficacité.',
            'Field quality is assessed by separating the useful fundamental from parasitic '
            'components. Their effect on losses or torque ripple requires a model suited '
            'to the machine and its operating conditions. This prescribed-permeability '
            'simulation does not compute losses, torque or efficiency, so the video '
            'is not an efficiency measurement.'
        )) + '</p></aside>'
    )
    note = '<p class="winding-video-note">' + translated((
        'Chaque vidéo de cette page montre un cycle électrique de 360° en 12 s, soit 360 images à 30 images/s, sans son. La même couleur peut représenter des valeurs différentes d’une vidéo à l’autre. Consultez l’échelle de chaque figure.',
        'Each silent video on this page shows one 360° electrical cycle in 12 s, with 360 frames at 30 fps. The colour scale stays fixed within each video. Check both scales before comparing colours.'
    )) + '</p>'
    return '<div class="winding-multiphase-study" id="flux-videos">' + table + default + five_phase + finding + note + '</div>'


def render_chapter(chapter, number, page):
    paragraphs = ''.join(f'<p>{translated(p)}</p>' for p in chapter.get("paragraphs", []))
    flow = chapter.get('flow', [])
    flow_images = chapter.get('flow_images', {})
    workflow = (
        '<ol class="flow-steps">' + ''.join(
            '<li><span class="flow-number" aria-hidden="true">' + f'{i:02d}' + '</span><div><h3>'
            + translated((title_fr, title_en)) + '</h3><p>' + translated((fr, en)) + '</p>'
            + ''.join(figure(spec) for spec in flow_images.get(i, [])) + '</div></li>'
            for i, (title_fr, title_en, fr, en) in enumerate(flow, 1)
        ) + '</ol>'
    ) if flow else ''
    prose = f'<div class="prose">{paragraphs}</div>'
    if flow and page['slug'] != 'foc-induction-motor':
        prose = '<details class="method-detail"><summary>' + translated(('Les choix de calcul', 'Calculation choices')) + '</summary>' + prose + '</details>'
    references = chapter.get('references', [])
    source_links = (
        '<p class="reference-links">' + translated(('Pour comprendre la méthode : ', 'Method background: '))
        + ' · '.join('<a href="' + clean(url) + '" target="_blank" rel="noopener">'
                     + translated((fr, en)) + '</a>' for fr, en, url in references) + '</p>'
    ) if references else ''
    points = chapter.get("points", [])
    cards = (
        '<ul class="key-points">' + ''.join(
            '<li class="key-point"><b>' + translated((label, LABEL_EN.get(label, label))) + '</b><p>' + translated((fr, en)) + '</p></li>'
            for label, fr, en in points
        ) + '</ul>'
    ) if points else ''
    visual = figure(chapter["image"]) if chapter.get("image") else ''
    visual += ''.join(figure(spec) for spec in chapter.get('extra_images', []))
    visual += winding_multiphase_study() if chapter.get('multiphase_study') else ''
    assets = artifact_links(page) if chapter["id"] == "takeaway" else ''
    validation = winding_validation() if chapter.get('validation') else ''
    credits = (
        '<div class="winding-credits"><h3>' + translated(('Références et contributions', 'References and contributions')) + '</h3>'
        + ''.join('<p>' + translated(p) + '</p>' for p in chapter['credits']) + '</div>'
    ) if chapter.get('credits') else ''
    return (
        f'<section class="chapter" id="{clean(chapter["id"])}" aria-labelledby="h-{clean(chapter["id"])}">'
        f'<div class="chapter-head"><span class="chapter-no">{number:02d} / 04</span></div>'
        f'<h2 id="h-{clean(chapter["id"])}">{translated(chapter["title"])}</h2>'
        f'<p class="intro">{translated(chapter["intro"])}</p>'
        f'{workflow}{prose}{cards}{visual}{validation}{credits}{source_links}{assets}</section>'
    )


def render(page, next_page):
    slug = page["slug"]
    title_fr, title_en = page["title"]
    canonical = f"https://khalilellahlagha.github.io/projects/{slug}.html"
    if page.get("interactive"):
        diagram = {"grid":single_line, "ladder":ladder, "lift":lift_braking}[page["interactive"]]()
        preview = (Path(__file__).resolve().parents[1] / "assets/og.png").read_bytes()
        hero_image = "https://khalilellahlagha.github.io/assets/og.png?v=" + sha256(preview).hexdigest()[:12]
    else:
        diagram = render_views(slug, "story", page["hero_image"])
        hero_image = f"https://khalilellahlagha.github.io/assets/projects/{page['hero_image'][0]}"
    extra_stylesheet = (
        f'<link rel="stylesheet" href="{clean(page["stylesheet"])}?v={asset_version(page["stylesheet"])}">'
    ) if page.get('stylesheet') else ''
    metrics = ''.join(
        f'<div class="metric"><strong>{clean(value)}</strong><span>{translated((fr, en))}</span></div>'
        for value, fr, en in page["metrics"]
    )
    chapter_nav = ''.join(
        f'<li><a href="#{clean(chapter["id"])}" aria-label="{clean(chapter["title"][0])}" '
        f'data-label-fr="{clean(chapter["title"][0])}" data-label-en="{clean(chapter["title"][1])}">'
        f'<span class="chapter-label-full">{translated(chapter["title"])}</span>'
        f'<span class="chapter-label-short" aria-hidden="true">{translated(page.get("chapter_labels", {}).get(chapter["id"], CHAPTER_LABELS[chapter["id"]]))}</span>'
        '</a></li>'
        for chapter in page["chapters"]
    )
    chapters = ''.join(render_chapter(chapter, n, page) for n, chapter in enumerate(page["chapters"], 1))
    next_link = f'{clean(next_page["slug"])}.html'
    report_action = ''
    if page.get("reports"):
        fr, en = page["reports"]
        download = f' download="{clean(page["report_download"])}"' if page.get("report_download") else ''
        report_action = (
            f'<a class="button ghost report-link" data-fr="{clean(fr)}" data-en="{clean(en)}" '
            f'href="{clean(fr)}" target="_blank" rel="noopener"{download}>'
            + translated(page.get("report_label", ("Rapport PDF ↗", "PDF report ↗"))) + '</a>'
        )
    elif page.get("source_download"):
        report_action = '<a class="button ghost" href="' + clean(page["source_download"]) + '">' + translated(('Code source · ZIP ↓', 'Source code · ZIP ↓')) + '</a>'
    elif page.get("extra_reports"):
        report_action = '<a class="button ghost" href="#takeaway">' + translated(("Voir les rapports ↓", "See the reports ↓")) + '</a>'
    elif page.get("repo"):
        report_action = '<a class="button ghost" href="' + clean(page["repo"]) + '" target="_blank" rel="noopener">' + translated(("Code GitHub ↗", "GitHub code ↗")) + '</a>'
    return f'''<!doctype html>
<html lang="fr" data-theme="dark">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>{clean(title_fr)} — Khalil Portfolio</title>
  <meta name="description" content="{clean(page['summary'][0])}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="article"><meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{clean(title_fr)} — Khalil Portfolio">
  <meta property="og:description" content="{clean(page['summary'][0])}">
  <meta property="og:image" content="{clean(hero_image)}">
  <meta property="og:locale" content="fr_FR"><meta property="og:locale:alternate" content="en_US">
  <meta name="theme-color" content="#090e1c">
  <link rel="preload" href="../assets/fonts/space-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="../css/type.css?v={asset_version('../css/type.css')}">
  <link rel="stylesheet" href="../css/diagrams.css?v={asset_version('../css/diagrams.css')}">
  <script defer src="../js/diagrams.js?v={asset_version('../js/diagrams.js')}"></script>
  <link rel="stylesheet" href="../css/project-views.css?v={asset_version('../css/project-views.css')}"><script defer src="../js/project-views.js?v={asset_version('../js/project-views.js')}"></script>
  <link rel="stylesheet" href="project.css?v={asset_version('project.css')}"><script src="project.js?v={asset_version('project.js')}" defer></script>{extra_stylesheet}
</head>
<body>
  <div class="progress" aria-hidden="true"></div>
  <a class="skip" href="#main">{translated(('Aller au contenu','Skip to content'))}</a>
  <header class="topbar"><div class="topbar-inner">
    <a class="brand" href="../index.html#projets"><span class="mark" aria-hidden="true">KL</span><span>Khalil Portfolio</span></a>
    <span class="topbar-title">{translated(('Carnet de projet','Project story'))}</span>
    <div class="top-actions"><button type="button" class="icon-btn motion-button" data-motion-button aria-label="Suspendre les animations" hidden><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="pause-bars" d="M8 5V19M16 5V19"/><path class="play-icon" d="M7 4L20 12L7 20Z"/></svg></button><button class="icon-btn lang-toggle" type="button" aria-label="Switch to English">EN</button><button class="icon-btn theme-toggle" type="button" aria-label="Passer au thème clair" aria-pressed="true">◐</button></div>
  </div></header>
  <main id="main">
    <section class="hero" aria-labelledby="page-title"><div class="container">
      <div class="hero-grid"><div>
        <p class="eyebrow">{translated(page['eyebrow'])}</p>
        <h1 id="page-title">{translated_label(page['title'])}</h1>
        <p class="lede">{translated(page['summary'])}</p>
        <div class="hero-actions"><a class="button primary" href="#problem">{translated(('Découvrir le projet ↓','Explore the project ↓'))}</a>{report_action}</div>
        <div class="hero-index"><span>{translated(page['scope'])}</span></div>
      </div>{diagram}</div>
    </div></section>
    <section class="metric-band" aria-label="Repères du projet" data-label-fr="Repères du projet" data-label-en="Project highlights"><div class="container metrics">{metrics}</div></section>
    <div class="container story-shell">
      <nav class="chapter-nav" aria-label="Chapitres" data-label-fr="Chapitres" data-label-en="Chapters"><p>{translated(('Dans ce projet','In this project'))}</p><ol>{chapter_nav}</ol></nav>
      <div class="story">{chapters}</div>
    </div>
    <section class="next"><div class="container next-inner"><div><p class="next-kicker">{translated(('Projet suivant','Next project'))}</p><h2>{translated_label(next_page['title'])}</h2></div><a class="button primary" href="{next_link}">{translated(('Continuer →','Continue →'))}</a></div></section>
  </main>
  <footer class="footer"><div class="container footer-inner"><span>Khalil Portfolio</span><a href="../index.html#projets">{translated(('Tous les projets ↑','All projects ↑'))}</a></div></footer>
</body></html>
'''


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    home = here.parent / "index.html"
    refresh_homepage(home)
    content = home.read_text(encoding="utf-8")
    import re
    for slug, markup in (("grid", single_line()), ("ladder", ladder()), ("lift", lift_braking())):
        content = re.sub(f"<!-- {slug} begin -->.*?<!-- {slug} end -->",
                         f"<!-- {slug} begin -->{markup}<!-- {slug} end -->", content, flags=re.S)
    content = re.sub(r'((?:css/(?:type|diagrams)\.css|js/diagrams\.js))\?v=[a-f0-9]+',
                     lambda m: m[1]+"?v="+asset_version("../"+m[1]), content)
    home.write_text(re.sub(r"[ \t]+$", "", content, flags=re.M), encoding="utf-8")
    for index, page in enumerate(PAGES):
        destination = here / f"{page['slug']}.html"
        destination.write_text(render(page, PAGES[(index + 1) % len(PAGES)]), encoding="utf-8")
        print(destination)
