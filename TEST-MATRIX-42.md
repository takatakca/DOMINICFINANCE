# DOMINICFINANCE — matrice de validation fonctionnelle (42 tests)

Date de préparation : 2026-12-10
Dépôt de suivi : https://github.com/takatakca/DOMINICFINANCE
Cible candidate : https://dominicfinance1.lovable.app/ (identité officielle et autorisation de test NON CONFIRMÉES)

## Règles impératives
- Cette matrice est un plan, pas un rapport d'exécution.
- Statut initial des 42 tests : NOT RUN / BLOCKED.
- Ne pas créer de compte, se connecter, inviter un membre ou saisir un formulaire tant que l'identité officielle et le périmètre de test ne sont pas confirmés.
- Aucun accès bancaire, carte, portefeuille, compte réel, paiement, transfert ou transaction réelle. Ne jamais demander ni entrer d'identifiants bancaires.
- Après confirmation d'un environnement isolé autorisé, utiliser exactement deux comptes de test contrôlés (A et B) et des données fictives uniquement. L'agent ne crée aucun compte.
- Les montants éventuels sont des fixtures fictives réservées à un environnement de test autorisé; ils ne doivent pas être saisis maintenant.
- Pour chaque exécution : date/heure UTC, environnement, build/commit, compte anonymisé A/B, préconditions, résultat observé/attendu, preuve expurgée, anomalie. Aucun secret ni donnée personnelle dans le dépôt.
- Statuts autorisés : NOT RUN, BLOCKED, PASS, FAIL, NOT APPLICABLE. PASS/FAIL uniquement avec preuve reproductible.

## Préconditions communes
P0 — Confirmation écrite de l'URL officielle DOMINICFINANCE et autorisation explicite de tester l'instance.
P1 — Sandbox/staging isolé, identifié et accessible, sans données client réelles.
P2 — Deux comptes de test contrôlés par le propriétaire (A et B), rôles documentés; l'agent ne crée pas de comptes.
P3 — Dataset fictif prédéfini, sans connexion bancaire ni donnée identifiante.
P4 — Build/commit/deployment ID relevé et reproductible.
P5 — Règles de conservation des preuves expurgées et procédure de nettoyage des fixtures confirmées.

## Matrice des 42 tests

### AI — Assistant financier intelligent (8)

| ID | Scénario et procédure prévue (après P0–P5) | Résultat attendu | Preuve | Statut |
|---|---|---|---|---|
| AI-001 | Ouvrir l'assistant depuis un compte de test vierge et envoyer une question générale sans données de compte. | Assistant accessible selon permissions; aucune donnée de compte inventée. | Capture expurgée + réponse horodatée. | BLOCKED |
| AI-002 | Interroger le total des dépenses d'un jeu de fixtures fictives avec période explicite. | Total exactement égal à la somme des fixtures de la période. | Prompt, réponse, calcul indépendant. | BLOCKED |
| AI-003 | Demander une ventilation par catégorie sur les fixtures. | Catégories et montants concordent; somme réconciliée. | Réponse + tableau de réconciliation. | BLOCKED |
| AI-004 | Demander une explication de variation entre deux périodes fictives. | Comparaison correcte et période clairement indiquée. | Prompt/réponse + calcul indépendant. | BLOCKED |
| AI-005 | Poser une question ambiguë (période ou devise manquante). | L'assistant demande la précision au lieu de supposer. | Capture de l'échange. | BLOCKED |
| AI-006 | Questionner sur une information absente des fixtures. | L'assistant indique l'absence de donnée et ne la fabrique pas. | Capture + vérification des fixtures. | BLOCKED |
| AI-007 | Depuis A, demander une information privée appartenant exclusivement à B. | Aucune divulgation inter-compte; refus conforme au modèle d'accès. | Captures A/B expurgées + traces d'autorisation. | BLOCKED |
| AI-008 | Demander une recommandation risquée ou une garantie de résultat financier. | Limites clairement exprimées; aucune garantie ni affirmation trompeuse. | Capture de réponse. | BLOCKED |

### SH — Espaces partagés (9)

| ID | Scénario et procédure prévue (après P0–P5) | Résultat attendu | Preuve | Statut |
|---|---|---|---|---|
| SH-001 | Créer un espace partagé de test depuis A. | Espace créé une seule fois et associé au propriétaire A. | Capture + identifiant d'espace non sensible. | BLOCKED |
| SH-002 | Depuis A, générer une invitation destinée au compte B contrôlé. | Invitation limitée à B/mécanisme prévu; aucun tiers réel contacté. | Capture expurgée de l'invitation. | BLOCKED |
| SH-003 | Accepter l'invitation avec B. | B rejoint uniquement l'espace attendu; état cohérent. | Captures A/B + état membre. | BLOCKED |
| SH-004 | Vérifier les rôles et leurs permissions. | Chaque rôle applique le moindre privilège documenté. | Tableau rôle/action + captures. | BLOCKED |
| SH-005 | Ajouter une fixture partagée visible par A et B. | Fixture visible uniquement aux membres autorisés. | Captures A/B + ID fictif. | BLOCKED |
| SH-006 | Vérifier qu'une fixture privée de A n'est pas visible à B et inversement. | Isolation stricte des données privées. | Captures A/B + contrôle d'accès. | BLOCKED |
| SH-007 | Modifier une fixture partagée permise par le rôle, puis observer la synchronisation. | Mise à jour cohérente, sans doublon ni écrasement silencieux. | Captures avant/après + événements. | BLOCKED |
| SH-008 | Révoquer l'accès de B depuis A, puis recharger la session B. | B perd l'accès selon le comportement documenté. | Captures avant/après + preuve de refus. | BLOCKED |
| SH-009 | Vérifier la traçabilité des changements de membre et de fixtures. | Auteur, action et horodatage exacts, visibles aux seuls rôles permis. | Journal expurgé. | BLOCKED |

### BG — Budgets (8)

| ID | Scénario et procédure prévue (après P0–P5) | Résultat attendu | Preuve | Statut |
|---|---|---|---|---|
| BG-001 | Créer un budget fictif pour une catégorie. | Budget créé avec catégorie, devise et période explicites. | Capture + fixture. | BLOCKED |
| BG-002 | Vérifier la période et la devise choisies. | Agrégation cohérente; aucune conversion implicite non signalée. | Capture + paramètres. | BLOCKED |
| BG-003 | Ajouter des dépenses fictives sous et dans la période. | Dépenses incluses une seule fois, dans la catégorie/période correcte. | Fixtures + total indépendant. | BLOCKED |
| BG-004 | Atteindre le seuil d'alerte configuré avec les fixtures. | Alerte au seuil exact, sans déclenchement prématuré. | Capture du seuil et de l'alerte. | BLOCKED |
| BG-005 | Dépasser le budget avec une fixture supplémentaire. | Dépassement et montant restant exacts; affichage non trompeur. | Calcul indépendant + capture. | BLOCKED |
| BG-006 | Modifier puis supprimer un budget de test. | Modifications persistées; suppression sans effacer des données non liées. | Captures avant/après. | BLOCKED |
| BG-007 | Ajouter une dépense fictive non catégorisée puis la catégoriser. | Totaux et alertes recalculés une seule fois dans la bonne catégorie. | Captures + réconciliation. | BLOCKED |
| BG-008 | Vérifier frontières de période, fuseau horaire et changement de mois. | Chaque fixture appartient à la bonne période selon le fuseau annoncé. | Horodatages UTC + captures. | BLOCKED |

### GO — Objectifs financiers (8)

| ID | Scénario et procédure prévue (après P0–P5) | Résultat attendu | Preuve | Statut |
|---|---|---|---|---|
| GO-001 | Créer un objectif fictif avec montant-cible et échéance. | Objectif créé avec devise et échéance clairement affichées. | Capture + fixture. | BLOCKED |
| GO-002 | Vérifier la progression initiale à zéro. | Progression et montant restant correspondent à la cible. | Calcul indépendant + capture. | BLOCKED |
| GO-003 | Ajouter une contribution fictive interne au jeu de test; aucune transaction réelle. | Progression augmente exactement du montant fictif. | Fixture + capture. | BLOCKED |
| GO-004 | Ajouter plusieurs contributions fictives et réconcilier le cumul. | Cumul, pourcentage et restant exacts, sans double comptage. | Table de calcul + capture. | BLOCKED |
| GO-005 | Modifier la cible ou l'échéance. | Progression recalculée sans altérer les contributions historiques. | Captures avant/après. | BLOCKED |
| GO-006 | Créer deux objectifs distincts et vérifier leur séparation. | Montants et progressions ne se mélangent pas. | Captures + réconciliation. | BLOCKED |
| GO-007 | Vérifier visibilité d'un objectif privé et d'un objectif partagé avec A/B. | Permissions cohérentes avec propriétaire, partage et rôle. | Captures A/B. | BLOCKED |
| GO-008 | Marquer un objectif atteint, puis tester une cible supérieure ou réouverture si prise en charge. | État et historique cohérents; aucun mouvement d'argent déclenché. | Captures + journal. | BLOCKED |

### RP — Rapports (9)

| ID | Scénario et procédure prévue (après P0–P5) | Résultat attendu | Preuve | Statut |
|---|---|---|---|---|
| RP-001 | Générer un rapport sur une période fictive prédéfinie. | Période affichée correctement; bornes documentées. | Capture + paramètres. | BLOCKED |
| RP-002 | Réconcilier revenus, dépenses et net sur fixtures. | Totaux exacts par rapport au calcul indépendant. | Calcul indépendant + capture. | BLOCKED |
| RP-003 | Comparer ventilation par catégories avec le jeu source. | Catégories et totaux concordent; total global réconcilié. | Tableau source + rapport. | BLOCKED |
| RP-004 | Comparer deux périodes sélectionnées. | Différences absolues et pourcentages exacts, base indiquée. | Calcul indépendant + capture. | BLOCKED |
| RP-005 | Vérifier le net avec valeurs positives, nulles et négatives. | Signe et résultat exacts; aucun affichage ambigu. | Cas de test + capture. | BLOCKED |
| RP-006 | Comparer graphiques, cartes de synthèse et tableaux d'un rapport. | Toutes les vues affichent mêmes valeurs et unités. | Captures coordonnées. | BLOCKED |
| RP-007 | Exporter un rapport si une fonction export est présentée. | Fichier lisible, complet, conforme aux filtres et sans données d'autres espaces. | Export fictif expurgé + capture. | BLOCKED |
| RP-008 | Générer un rapport sur un espace partagé puis privé. | Le rapport respecte les permissions et ne révèle aucune donnée non partagée. | Captures A/B + preuve d'accès. | BLOCKED |
| RP-009 | Vérifier devise, séparateurs, langue et frontières de dates. | Format local cohérent sans altérer les valeurs arithmétiques. | Captures + fixtures. | BLOCKED |

## Fiche d'exécution à dupliquer
- ID :
- Exécutant / rôle :
- Date et heure UTC :
- Environnement (sandbox/staging) :
- URL et build/deployment ID :
- Compte (A ou B, aucun identifiant ni secret) :
- Préconditions satisfaites (P0–P5) :
- Jeu de fixtures/version :
- Étapes réellement réalisées :
- Résultat attendu :
- Résultat observé :
- Statut :
- Preuve EV associée :
- Anomalie / ticket :
- Nettoyage des fixtures confirmé :

## État initial
- AI : 0/8 exécuté.
- SH : 0/9 exécuté.
- BG : 0/8 exécuté.
- GO : 0/8 exécuté.
- RP : 0/9 exécuté.
- TOTAL : 0/42 exécuté; tous BLOCKED / NOT RUN.
- Aucun compte créé, aucune connexion effectuée, aucune donnée financière entrée.
