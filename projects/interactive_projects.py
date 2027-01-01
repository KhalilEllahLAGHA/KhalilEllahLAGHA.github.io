"""Static markup and bilingual notes for the interactive project diagrams."""
from html import escape

def pair(fr, en):
    return f'<span lang="fr">{escape(fr)}</span><span lang="en">{escape(en)}</span>'

def words(fr,en):
    return f'<text class="if-fr">{escape(fr)}</text><text class="if-en">{escape(en)}</text>'

def labelled(x,y,fr,en):
    return f'<g transform="translate({x} {y})">{words(fr,en)}</g>'

def single_line():
    # TR1 and TR2 supply 410 V at no load on their nominal tap. TR3 feeds the offices.
    nodes={1:(43,146),2:(119,146),3:(192,73),4:(192,217),5:(315,73),6:(315,217),
           7:(413,217),8:(430,33),9:(430,113),10:(490,150),11:(490,217),12:(413,290),13:(586,217)}
    lines=[(1,2),(2,3),(2,4),(3,5),(4,6),(5,8),(5,9),(6,7),(6,12),(7,10),(7,11),(11,13)]
    branches={'ups':[1,2,4,6,12],'motor':[1,2,3,5,8],'office':[1,2,4,6,7,11,13]}
    def attrs(n,m=None):
        opts=[name for name,ids in branches.items() if n in ids and (m is None or m in ids)]
        return ' '.join(['is-'+name for name in opts])
    wires=[]
    for a,b in lines:
        x,y=nodes[a];u,v=nodes[b];turn=f'H{(x+u)//2} V{v} ' if v!=y else ''
        d=f'M{x} {y} {turn}H{u}'
        wires.append(f'<g class="grid-leg {attrs(a,b)}" data-line="{a}-{b}"><path class="cable" d="{d}"/><path class="charge" d="{d}"/></g>')
    transformers=''.join(f'<g class="grid-xfmr {attrs(n)}" transform="translate({x} {y})"><circle cx="-8" r="13"/><circle cx="8" r="13"/></g>' for n,x,y in [(3,253,73),(4,253,217),(11,538,217)])
    buses=''.join(f'<g class="grid-node {attrs(i)}" transform="translate({x} {y})" data-bus="{i}"><circle r="16"/><text y="6">{i}</text></g>' for i,(x,y) in nodes.items())
    buttons=''.join(f'<button type="button" data-route="{key}" aria-pressed="{str(key=="ups").lower()}">{pair(fr,en)}</button>' for key,fr,en in [('ups','ASI','UPS'),('motor','Moteur','Motor'),('office','Bureaux','Offices')])
    return f'''<div class="interactive-diagram grid-study" data-active="ups">
    <div class="diagram-head"><span>{pair("Schéma unifilaire", "Single-line diagram")}</span><span class="voltage">20 kV <span aria-hidden="true">→</span> 410 V {pair("à vide", "at no load")}</span></div>
    <svg class="grid-svg" role="img" aria-label="Réseau radial à 13 nœuds. TR1 dessert les moteurs aux nœuds 8 et 9. TR2 alimente le variateur en 10, l’ASI en 12 et, par TR3, les bureaux en 13." data-label-fr="Réseau radial à 13 nœuds. TR1 dessert les moteurs aux nœuds 8 et 9. TR2 alimente le variateur en 10, l’ASI en 12 et, par TR3, les bureaux en 13." data-label-en="13-bus radial grid. TR1 feeds the motors at buses 8 and 9. TR2 supplies the drive at 10, the UPS at 12 and the offices at 13 via TR3." viewBox="0 0 628 330">
      <title id="net-label" data-fr-label="Réseau radial à 13 nœuds" data-en-label="13-bus radial grid">Réseau radial à 13 nœuds / 13-bus radial grid</title>
      <desc id="net-context">Réseau radial à 13 nœuds. TR1 dessert les moteurs aux nœuds 8 et 9. TR2 alimente le variateur en 10, l’ASI en 12 et, par TR3, les bureaux en 13. 13-bus radial grid. TR1 feeds the motors at buses 8 and 9. TR2 supplies the drive at 10, the UPS at 12 and the offices at 13 via TR3.</desc>
      {''.join(wires)}{transformers}{buses}
      <g class="circuit-labels">
        {labelled(43,190,'Source','Source')}{labelled(253,45,'TR1','TR1')}{labelled(253,254,'TR2','TR2')}
        {labelled(506,39,'Moteur 1','Motor 1')}{labelled(506,119,'Moteur 2','Motor 2')}
        {labelled(565,156,'Variateur','Drive')}{labelled(538,254,'TR3','TR3')}{labelled(573,187,'Bureaux','Offices')}{labelled(463,296,'ASI','UPS')}
      </g>
    </svg>
    <div class="line-tools" hidden><div class="route-switch" role="group" aria-label="Départ à suivre" data-label-fr="Départ à suivre" data-label-en="Select a feeder">{buttons}</div>
    <div class="route-label" aria-live="polite" aria-atomic="true"><span>{pair('Nœud','Bus')}</span> <b>12</b></div></div>
    <div class="route-note">
      <p data-result="ups">{pair("Au nœud 12, l’ASI de 60 kVA alimente une charge de 50 kW sur le bus continu de 540 V.", "At bus 12, the 60 kVA UPS supplies a 50 kW load on the 540 V DC bus.")}</p>
      <p data-result="motor" hidden>{pair("Le moteur du nœud 8 est alimenté par TR1. Il partage avec le second moteur le départ amont jusqu’au nœud 5.", "Transformer TR1 supplies the motor at bus 8. Both motors share the same feeder up to bus 5.")}</p>
      <p data-result="office" hidden>{pair("Après TR2, le départ des bureaux passe par les nœuds 7 et 11. TR3 (100 kVA) alimente le nœud 13.", "After TR2, the office feeder runs through buses 7 and 11. TR3 (100 kVA) supplies bus 13.")}</p>
    </div></div>'''

def ladder():
    return f'''<div class="interactive-diagram ladder-study" data-running="false">
    <div class="diagram-head"><span>{pair("Marche et arrêt", "Start and stop")}</span><span>STEP 7</span></div>
    <svg viewBox="0 0 600 285" role="img" aria-label="Auto-maintien d’une sortie en langage Ladder" data-label-fr="Auto-maintien d’une sortie en langage Ladder" data-label-en="Ladder diagram of an output holding circuit">
      <g class="rails"><path d="M37 34V252 M563 34V252"/></g>
      <g class="feed"><path d="M37 101H121 M145 101H201V215H285 M201 101H285 M121 82V120 M145 82V120 M114 123L152 79"/></g>
      <g class="ladder-contact"><path d="M285 81V121 M309 81V121 M309 101H397 M285 195V235 M309 195V235 M309 215H397V101 M397 101H463 M519 101H563 M478 77Q451 101 478 125 M504 77Q531 101 504 125"/></g>
      <circle class="output-lamp" cx="491" cy="101" r="11"/>
      <g class="circuit-labels">{labelled(133,58,'Arrêt','Stop')}{labelled(297,58,'Marche','Start')}{labelled(297,175,'Maintien','Hold')}{labelled(491,58,'Sortie','Output')}</g>
    </svg>
    <div class="line-tools" hidden>
      <div class="route-switch" role="group" aria-label="Commandes du schéma de principe" data-label-fr="Commandes du schéma de principe" data-label-en="Controls for the illustrative diagram">
        <button type="button" data-run="true">{pair('Marche','Start')}</button>
        <button type="button" data-run="false">{pair('Arrêt','Stop')}</button>
      </div>
      <span class="ladder-indicator" role="status"><span data-state="false">{pair('À l’arrêt','Stopped')}</span><span data-state="true" hidden>{pair('En marche','Running')}</span></span>
    </div>
    <div class="route-note"><p>{pair('Le voyant représente l’état mémorisé de la sortie. Les boutons illustrent le principe de l’auto-maintien.', 'The indicator shows the stored output state. The buttons illustrate the principle of a holding circuit.')}</p></div>
    </div>'''

def chapter(key,fr,en,text,english,*extra):
    return {'id':key,'title':(fr,en),'intro':(text,english),'paragraphs':list(extra),'points':[]}

GRID = {
    'slug':'industrial-network-ups','interactive':'grid',
    'title':('Réseau industriel et alimentation sans interruption','Industrial power network and UPS'),
    'eyebrow':('M2 CSEE · Projet d’équipe','M2 CSEE · Team project'),
    'scope':('Université Grenoble Alpes · MATPOWER · Modèles dq','Université Grenoble Alpes · MATPOWER · dq models'),
    'summary':('Comment réduire les pertes du réseau et maintenir la tension du centre de données quand sa charge augmente ? En équipe, nous avons étudié les câbles, les transformateurs et le redresseur de l’alimentation sans interruption (ASI).', 'How can we reduce network losses and keep the data centre voltage stable as its load increases? We assessed the network cables and transformers, then studied how the uninterruptible power supply (UPS) rectifier responds to load changes.'),
    'metrics':[('13','nœuds du réseau radial','buses in the radial network'),('50 kW','puissance de la charge continue','DC load power'),('540 V','consigne du bus continu','DC bus reference')],
    'chapters':[
     chapter('problem','Du poste source aux récepteurs','From the source to the loads',
       'TR1 alimente deux moteurs. Deux départs de 500 m partent de TR2. Le premier dessert le variateur et les bureaux. Le second alimente l’ASI.',
       'TR1 supplies two motors. Two 500 m feeders leave TR2. One serves the variable-speed drive and the offices. The other supplies the UPS.',
       ('À vide, TR1 et TR2 délivrent 410 V pour leur rapport nominal. À pleine charge, la tension entre phases au nœud 12 passe de 356,32 V dans le réseau initial à 396,41 V dans la variante économique.','At the nominal tap, TR1 and TR2 each deliver 410 V at no load. At full load, the line-to-line voltage at bus 12 rises from 356.32 V in the original network to 396.41 V in the lower-cost design.')),
     chapter('method','Comparer les variantes du réseau','Comparing network options',
       'Avec MATPOWER, nous avons comparé les sections des câbles basse tension, la puissance des transformateurs et l’emplacement des batteries de condensateurs.',
       'We used MATPOWER to compare low-voltage cable sizes, transformer ratings and capacitor bank locations.',
       ('À pleine charge sous 20 kV, avec les résistances des câbles basse tension calculées à 90 °C, les pertes simulées passent de 31,17 à 21,97 kW. Le gain atteint 9,2 kW. Le coût estimé suppose le réemploi du câble en cuivre de 95 mm².','At full load with a 20 kV supply and low-voltage cable resistances evaluated at 90 °C, simulated losses fall from 31.17 to 21.97 kW, a reduction of 9.2 kW. The estimate assumes we can reuse the existing 95 mm² copper cable.')),
     chapter('evidence','Étudier la réponse du redresseur','Studying the rectifier response',
       'Pour étudier le redresseur de l’ASI séparément, nous avons comparé un modèle commuté à un modèle moyen en repère dq. Sur le modèle commuté, nous avons augmenté le courant de charge de 10 A avec un pas de simulation de 5 µs.',
       'We studied the UPS rectifier in isolation by comparing a switching model with an averaged dq model. We applied a +10 A load step to the switching model using a 5 µs simulation time step.',
       ('Avec le second réglage du correcteur proportionnel-intégral (PI 2), la tension moyenne revient à moins de 1 V de sa valeur initiale et y reste après 46,92 ms, contre 82,56 ms avec le PI 1.','With the revised proportional–integral settings (PI 2), the average voltage returns to within 1 V of its initial value and stays there after 46.92 ms, compared with 82.56 ms for PI 1.')),
     chapter('takeaway','Séparer la moyenne des pointes','Distinguishing averages from peaks',
       'Sur le réseau complet à pleine charge, le filtre passif réaccordé ramène la distorsion harmonique du courant à 3,40 % au variateur et à 2,63 % sur le départ de l’ASI. À mi-charge, avec les câbles à 90 °C, le taux sur ce départ atteint 3,86 % et le facteur de puissance tombe à 0,819.',
       'In the full network at rated load, retuning the passive filter brings total current harmonic distortion down to 3.40% at the drive and 2.63% on the UPS feeder. At half load with the cables at 90 °C, the UPS feeder reaches 3.86% and its power factor drops to 0.819.',
       ('À pleine charge, avec le PI 2 et 500 µF, un échelon de +10 A écarte la tension moyenne de 23,53 V de sa valeur initiale. L’écart instantané à la consigne de 540 V atteint 59,29 V. Seule la moyenne respecte la limite de 27 V. À mi-charge, même la moyenne dépasse cette limite. Ces simulations restent à vérifier par un essai indépendant.','At full load with PI 2 and a 500 µF capacitor, a +10 A step moves the average voltage 23.53 V from its initial value. The instantaneous voltage deviates by 59.29 V from the 540 V target. Only the average meets the 27 V limit. At half load, even the average exceeds it. These simulations still need independent testing.'))
    ]
}
PLC = {
    'slug':'step7-automation','interactive':'ladder',
    'title':('Commande marche-arrêt sous Siemens STEP 7','Start and stop control in Siemens STEP 7'),
    'eyebrow':('Automatisme · Simulation','Industrial automation · Simulation'),
    'scope':('Siemens STEP 7 · Ladder · IHM','Siemens STEP 7 · Ladder · HMI'),
    'summary':('J’ai programmé en Ladder le cycle de démarrage et d’arrêt d’une machine et réalisé une interface de supervision pour la simulation.', 'I wrote the ladder logic for a machine start and stop cycle and built a monitoring interface for the simulation.'),
    'metrics':[('API','automate programmable','programmable controller'),('Ladder','logique de commande','control logic'),('IHM','interface de supervision','operator interface')],
    'chapters':[
     chapter('problem','Passer de la commande à l’état','From a command to a state',
       'Une impulsion de marche doit pouvoir démarrer un cycle. Le relâchement du bouton laisse la machine en marche jusqu’à une demande d’arrêt.',
       'A momentary start command initiates the cycle. Releasing the button leaves the machine running until a stop command arrives.'),
     chapter('method','Lire le réseau Ladder','Reading the ladder diagram',
       'Le schéma interactif illustre le principe de l’auto-maintien. Une fois la sortie activée, son contact maintient la continuité de la branche.',
       'The interactive diagram illustrates a holding circuit. Once the output turns on, its contact maintains continuity through the parallel branch.'),
     chapter('evidence','Essayer le cycle','Trying the cycle',
       'Appuyez sur Marche et observez le voyant de sortie. Appuyez sur Arrêt pour interrompre le maintien. Une nouvelle impulsion de marche relance le cycle.',
       'Press Start and watch the output indicator. Stop breaks the holding circuit. Another start pulse begins a new cycle.'),
     chapter('takeaway','Rôle de l’interface','The role of the interface',
       'Mon exercice sous STEP 7 associait un programme Ladder à une interface de supervision simulée. Sur cette page, les boutons commandent directement le voyant pour illustrer les deux états de la sortie.',
       'My STEP 7 exercise paired ladder logic with a simulated operator interface. On this page, the buttons switch the indicator directly to illustrate the two output states.')]
}


def lift_braking():
    """Energy paths during a constant-speed descent. Cases A and B have different circuits."""
    def conduit(mode, path):
        return f'<g class="brake-path {mode}"><path class="line" d="{path}"/><path class="flow" d="{path}"/></g>'

    return f'''<div class="interactive-diagram lift-study" data-brake="recovery">
    <div class="diagram-head"><span>{pair("Énergie en descente","Energy on descent")}</span><span>{pair("30 m · 30 s","30 m · 30 s")}</span></div>
    <svg viewBox="0 0 640 329" role="img" aria-label="En descente, la machine renvoie de l’énergie à la source ou à la résistance de freinage." data-label-fr="En descente, la machine renvoie de l’énergie à la source ou à la résistance de freinage." data-label-en="The descending lift drives the motor as a generator. Energy returns to the supply or heats the braking resistor.">
      <g class="lift-structure">
        <path d="M37 273V41 M117 123V273 M77 132V88a27 27 0 1 1 54 0"/>
        <circle cx="104" cy="88" r="20"/><circle cx="104" cy="88" r="6"/>
        <path d="M104 88H196" stroke-dasharray="6 6"/>
        <rect x="48" y="132" width="57" height="80" rx="4"/><path d="M55 202V147H98V202H55 M76.5 147V202"/>
        <path class="gravity" d="M77 225V264 M67 254L77 265 87 254"/>
        <circle class="machine" cx="230" cy="88" r="34"/>
        <path class="shaft" d="M196 88H173"/>
        <path class="rotor" d="M215 96V80L230 94L245 80V96"/>
      </g>
      {conduit("shared","M264 88H302V164H335")}
      {conduit("regen","M335 164V76H383 M474 76H529")}
      {conduit("heat","M335 164V240H422")}
      <circle cx="335" cy="164" r="5" class="brake-join"/>
      <g class="brake-icon regen">
        <rect x="383" y="45" width="91" height="62" rx="7"/><path d="M388 101L468 50M399 62H424M399 70H424M437 85H461M437 93H461"/>
        <rect x="529" y="45" width="73" height="62" rx="8"/><path d="M546 76H563M554.5 67.5V84.5M575 76H589"/>
        <path class="arrow" d="M510 68L519 76 510 84"/>
      </g>
      <g class="brake-icon heat">
        <rect x="422" y="222" width="83" height="36" rx="1"/><path d="M505 240H525"/>
        <path d="M550 257q10-9 0-17t0-17M569 257q10-9 0-17t0-17M588 257q10-9 0-17t0-17" class="heat-lines"/>
        <path class="arrow" d="M389 232L398 240 389 248"/>
      </g>
      <g class="circuit-labels">
        {labelled(77,301,'Cabine','Lift car')}
        {labelled(219,153,'Machine CC','DC machine')}
        <g class="regen">{labelled(428,139,'DC–DC','DC–DC')}{labelled(562,139,'Source','Supply')}</g>
        <g class="heat">{labelled(461,296,'Résistance','Resistor')}{labelled(573,296,'Chaleur','Heat')}</g>
      </g>
    </svg>
    <div class="line-tools" hidden>
      <div class="route-switch" role="group" aria-label="Mode de freinage" data-label-fr="Mode de freinage" data-label-en="Braking method">
        <button type="button" data-braking="recovery" aria-pressed="true">{pair('Récupération','Regenerative')}</button>
        <button type="button" data-braking="resistor" aria-pressed="false">{pair('Résistance','Resistive')}</button>
      </div>
    </div>
    <div class="route-note" aria-live="polite" aria-atomic="true">
      <p data-effect="recovery">{pair("En descente, la machine fonctionne en génératrice. Le convertisseur renvoie une partie de l’énergie à la source réversible.", "On descent, the motor acts as a generator. The converter returns part of the energy to the reversible supply.")}</p>
      <p data-effect="resistor" hidden>{pair("En descente, le contacteur isole la source. La résistance de freinage dissipe l’énergie fournie par la machine.", "On descent, the contactor disconnects the supply. The braking resistor dissipates the electrical energy delivered by the motor.")}</p>
    </div></div>'''


LIFT = {
    'slug':'lift-dc-dc-converter', 'interactive':'lift',
    'title':('Convertisseur DC–DC pour ascenseur','DC–DC converter for a lift drive'),
    'eyebrow':('M2 CSEE · Projet collectif en cours','M2 CSEE · Team project in progress'),
    'scope':('Électronique de puissance · Thermique · CEM','Power electronics · Thermal design · EMI'),
    'summary':('Quand la cabine descend, son moteur devient générateur. En équipe, je compare deux façons de freiner la cabine et j’étudie ce que chacune impose au convertisseur et à son refroidissement.', 'As the lift descends, its motor acts as a generator. My team is comparing two ways to brake the car. I study how each option affects the converter design and its cooling requirements.'),
    'metrics':[('1 000 kg','masse de la cabine modélisée','modelled car mass'),('30 m','course verticale','vertical travel'),('1 m/s','vitesse imposée en descente','specified descent speed')],
    'chapters':[
     chapter('problem','Que devient l’énergie de la descente ?','Where does the energy go on descent?',
       'Une cabine de 1 000 kg qui descend de 30 m libère 294,3 kJ d’énergie potentielle. À vitesse constante, la machine doit produire un couple de freinage tout au long de la descente.',
       'A 1,000 kg lift car releases 294.3 kJ of potential energy as it descends 30 m. To maintain constant speed, the machine must apply braking torque throughout the descent.',
       ('Je pars du cycle imposé pour retrouver le couple, la vitesse et le courant de la machine. Le modèle néglige l’accélération et la décélération.', 'I use the specified lift cycle to calculate the motor torque, speed and current. This model neglects acceleration and deceleration.')),
     chapter('method','Deux circuits de freinage','Two braking circuits',
       'Avec la récupération, le convertisseur renvoie une partie de l’énergie à une source réversible. L’alimentation doit donc pouvoir absorber du courant pendant la descente.',
       'With regenerative braking, the converter returns some of the energy to a reversible supply. The supply must be able to accept current during descent.',
       ('Dans la variante rhéostatique, un convertisseur élévateur alimente le moteur à la montée. En descente, une résistance de freinage absorbe l’énergie. Elle exige son propre refroidissement et la vitesse dépend de la charge.', 'In the resistive design, a boost converter supplies the motor on ascent. A braking resistor absorbs energy during descent. It needs its own cooling, and the descent speed depends on the load.')),
     chapter('evidence','Des commutations à la température de jonction','From switching events to junction temperature',
       'Je distingue les pertes par conduction des pertes de commutation du transistor et de la diode. Un modèle thermique relie ensuite la puce, le boîtier, le dissipateur et l’air ambiant pour suivre la température pendant le cycle.',
       'I separate conduction and switching losses in the transistor and diode. A thermal model then connects the chip, package, heat sink and ambient air to track junction temperature over the lift cycle.',
       ('Pour le convertisseur à récupération, nous avons retenu une fréquence de découpage de 15,3 kHz. Dans la variante rhéostatique, l’élévateur fonctionne à 92,4 kHz en montée. À la descente, la machine débite dans une résistance de 101,54 Ω.', 'We selected a switching frequency of 15.3 kHz for the regenerative converter. In the resistive design, the boost converter switches at 92.4 kHz on ascent. On descent, the motor feeds a 101.54 Ω braking resistor.')),
     chapter('takeaway','Lire les perturbations conduites','Interpreting conducted interference',
       'Je compare les spectres en modes commun et différentiel au port continu du convertisseur. Quand la fréquence de découpage change, une harmonique peut entrer dans la bande observée et devenir la raie dominante.',
       'I compare common-mode and differential-mode spectra at the DC port. Changing the switching frequency can move a harmonic into the observed band and make it the largest spectral peak.',
       ('Ces calculs servent à comparer les réglages. Le sujet ne fixe aucun seuil de conformité et l’alimentation amont n’est pas modélisée. La conformité électromagnétique côté réseau reste à vérifier.', 'The calculations help compare settings. The brief specifies no compliance threshold, and the upstream supply is outside the model. Grid-side electromagnetic compatibility remains unverified.'))
    ]
}
