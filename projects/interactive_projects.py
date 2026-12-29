"""Static markup and bilingual notes for the two interactive project diagrams."""
from html import escape

def pair(fr, en):
    return f'<span lang="fr">{escape(fr)}</span><span lang="en">{escape(en)}</span>'

def words(fr,en):
    return f'<text class="if-fr">{escape(fr)}</text><text class="if-en">{escape(en)}</text>'

def labelled(x,y,fr,en):
    return f'<g transform="translate({x} {y})">{words(fr,en)}</g>'

def single_line():
    # Nominal bus voltages are 20 kV (1-4) and 410 V (5-13).
    nodes={1:(43,146),2:(119,146),3:(192,73),4:(192,217),5:(315,73),6:(315,217),
           7:(413,217),8:(430,33),9:(430,113),10:(504,150),11:(504,217),12:(413,290),13:(586,217)}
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
    transformers=''.join(f'<g class="grid-xfmr {attrs(n)}" transform="translate(253 {y})"><circle cx="-8" r="13"/><circle cx="8" r="13"/></g>' for n,y in [(3,73),(4,217)])
    buses=''.join(f'<g class="grid-node {attrs(i)}" transform="translate({x} {y})" data-bus="{i}"><circle r="16"/><text y="6">{i}</text></g>' for i,(x,y) in nodes.items())
    buttons=''.join(f'<button type="button" data-route="{key}" aria-pressed="{str(key=="ups").lower()}">{pair(fr,en)}</button>' for key,fr,en in [('ups','ASI','UPS'),('motor','Moteur','Motor'),('office','Bureaux','Offices')])
    return f'''<div class="interactive-diagram grid-study" data-active="ups">
    <div class="diagram-head"><span>{pair("Schéma unifilaire", "Single-line diagram")}</span><span class="voltage">20 kV <span aria-hidden="true">→</span> 410 V</span></div>
    <svg class="grid-svg" role="img" aria-labelledby="net-label net-context" viewBox="0 0 628 330">
      <title id="net-label" data-fr-label="Réseau radial à 13 nœuds" data-en-label="13-bus radial grid">Réseau radial à 13 nœuds / 13-bus radial grid</title>
      <desc id="net-context">Réseau industriel à deux transformateurs. Industrial network with two transformers.</desc>
      {''.join(wires)}{transformers}{buses}
      <g class="circuit-labels">
        {labelled(43,190,'Source','Source')}{labelled(253,45,'TR1','TR1')}{labelled(253,254,'TR2','TR2')}
        {labelled(506,39,'Moteur 1','Motor 1')}{labelled(506,119,'Moteur 2','Motor 2')}
        {labelled(561,185,'Bureaux','Offices')}{labelled(463,296,'ASI','UPS')}
      </g>
    </svg>
    <div class="line-tools" hidden><div class="route-switch" role="group" aria-label="Départ à suivre" data-label-fr="Départ à suivre" data-label-en="Select a feeder">{buttons}</div>
    <div class="route-label" aria-live="polite" aria-atomic="true"><span>{pair('Nœud','Bus')}</span> <b>12</b></div></div>
    <div class="route-note">
      <p data-result="ups">{pair("Au nœud 12, le redresseur de l’ASI alimente le bus continu du centre de données.", "At bus 12, the UPS rectifier feeds the data centre’s DC bus.")}</p>
      <p data-result="motor" hidden>{pair("Le moteur du nœud 8 est alimenté par TR1. Il partage avec le second moteur le départ amont jusqu’au nœud 5.", "Transformer TR1 supplies the motor at bus 8. Both motors share the same feeder up to bus 5.")}</p>
      <p data-result="office" hidden>{pair("Le départ des bureaux passe par TR2 et les nœuds 7 et 11 avant d’atteindre le nœud 13.", "The office feeder runs through TR2 and buses 7 and 11 before reaching bus 13.")}</p>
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
      <div class="route-switch" role="group" aria-label="Simulation du cycle" data-label-fr="Simulation du cycle" data-label-en="Simulate the cycle">
        <button type="button" data-run="true">{pair('Marche','Start')}</button>
        <button type="button" data-run="false">{pair('Arrêt','Stop')}</button>
      </div>
      <span class="ladder-indicator" role="status"><span data-state="false">{pair('À l’arrêt','Stopped')}</span><span data-state="true" hidden>{pair('En marche','Running')}</span></span>
    </div>
    <div class="route-note"><p>{pair('Démonstration simplifiée du maintien de la sortie après une impulsion de marche.', 'A simplified demonstration of how the output stays on after a start pulse.')}</p></div>
    </div>'''

def chapter(key,fr,en,text,english,*extra):
    return {'id':key,'title':(fr,en),'intro':(text,english),'paragraphs':list(extra),'points':[]}

GRID = {
    'slug':'industrial-network-ups','interactive':'grid',
    'title':('Réseau industriel et alimentation sans interruption','Industrial power network and UPS'),
    'eyebrow':('M2 CSEE · Projet en cours','M2 CSEE · In progress'),
    'scope':('Université Grenoble Alpes · MATPOWER · Modèles dq','Université Grenoble Alpes · MATPOWER · dq models'),
    'summary':('Comment dimensionner un réseau industriel et alimenter un centre de données à partir de ce réseau ? J’étudie la distribution électrique et le redresseur de l’alimentation sans interruption (ASI) dans un même projet.', 'How do you size an industrial network and supply a data centre from it? I am studying the distribution network and the uninterruptible power supply (UPS) rectifier as parts of the same project.'),
    'metrics':[('13','nœuds du réseau radial','buses in the radial network'),('50 kW','puissance de l’ASI étudiée','UPS rating under study'),('540 V','consigne du bus continu','DC bus reference')],
    'chapters':[
     chapter('problem','Du poste source aux récepteurs','From the source to the loads',
       'Les moteurs, les bureaux et le centre de données partagent une partie des câbles et des transformateurs. Un choix de section se répercute sur les pertes et les tensions en aval.',
       'The motors, offices and data centre share feeders and transformers. Cable sizing affects losses and the voltage available downstream.',
       ('Le schéma permet de suivre le chemin de chaque charge depuis le poste source. Le nœud 12 relie le réseau à l’ASI du centre de données.','Select a load on the diagram to trace its path from the source. Bus 12 connects the network to the data centre UPS.')),
     chapter('method','Comparer les variantes du réseau','Comparing network options',
       'J’ai utilisé MATPOWER pour comparer les sections de câbles basse tension, la puissance des transformateurs et l’emplacement des batteries de condensateurs.',
       'I used MATPOWER to compare low-voltage cable sizes, transformer ratings and capacitor bank locations.',
       ('À pleine charge, la variante économique réduit les pertes simulées de 9,2 kW par rapport au réseau initial. Le chiffrage suppose que le câble cuivre de 95 mm² peut être réutilisé.','At full load, the lower-cost option reduces simulated losses by 9.2 kW relative to the original network. The cost estimate assumes the existing 95 mm² copper cable can be reused.')),
     chapter('evidence','Étudier la réponse du redresseur','Studying the rectifier response',
       'Pour le redresseur triphasé de l’ASI, j’ai comparé un modèle commuté à un modèle moyen en repère dq. J’ai ensuite étudié la réponse du bus continu à un échelon de courant de 10 A.',
       'I compared a switching model of the three-phase rectifier with an averaged dq model. I then studied how the DC bus responded to a 10 A current step.',
       ('En simulation, la tension moyennée revient dans la bande de ±1 V autour de la consigne en 46,92 ms avec le réglage PI révisé, contre 82,56 ms avec le réglage initial.','In simulation, the averaged voltage returns to within ±1 V of the reference in 46.92 ms with the revised PI settings, compared with 82.56 ms initially.')),
     chapter('takeaway','Séparer la moyenne des pointes','Distinguishing averages from peaks',
       'L’écart instantané dépasse encore 27 V. La rapidité du retour de la tension moyenne ne suffit donc pas pour conclure sur les pointes de tension.',
       'The instantaneous deviation still exceeds 27 V. The recovery time of the average voltage alone cannot establish whether the voltage peaks are acceptable.',
       ('Le projet est en cours. Ces résultats proviennent des simulations et restent à confronter à un essai indépendant.','The project is ongoing. These simulation results still need to be checked against an independent test.'))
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
       'L’interface rend l’état de la sortie visible pendant la simulation. La démonstration de cette page reprend le principe du cycle sous une forme simplifiée.',
       'The interface shows the output state during simulation. The demonstration on this page is a simplified illustration of the cycle.')]
}
