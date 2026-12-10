# DOMINICFINANCE — registre du pack de preuves EV-001 à EV-016

Date de préparation : 2026-12-10
Dépôt de suivi : https://github.com/takatakca/DOMINICFINANCE
Cible candidate : https://dominicfinance1.lovable.app/ — PLAUSIBLE, NON CONFIRMÉE
État : pack préparé; aucune preuve d'exécution fonctionnelle collectée.

## Règles de collecte
- Capturer uniquement après confirmation écrite de l'identité officielle de l'application et du périmètre autorisé.
- Utiliser sandbox/staging isolé, deux comptes de test contrôlés A/B et fixtures fictives uniquement.
- Ne jamais inclure numéro de compte, carte, IBAN, identifiant bancaire, mot de passe, code 2FA, jeton, secret API, vraie transaction, nom réel ou donnée financière client.
- Masquer les adresses email et identifiants personnels. Les secrets ne doivent jamais être copiés dans GitHub.
- Chaque preuve doit inclure date/heure UTC, URL/environnement, build/commit/deployment ID, contexte A/B, étapes, résultat attendu/observé et SHA-256 du fichier expurgé si conservé.
- Captures/journaux seulement après validation des règles de conservation.
- Statuts : NOT COLLECTED, BLOCKED, PARTIAL, COLLECTED-REVIEW, ACCEPTED, REJECTED. Aucun ACCEPTED sans revue.

## Registre EV

| ID | Preuve requise | Critère d'acceptation | État actuel |
|---|---|---|---|
| EV-001 | Confirmation écrite du propriétaire que la cible officielle est cette URL, avec autorisation explicite de test et périmètre/expiration. | Confirmation attribuable au propriétaire; périmètre clair. | BLOCKED — identité et autorisation non confirmées. |
| EV-002 | Correspondance entre domaine public et projet Lovable : nom/ID projet, propriétaire/organisation, URL publiée. | Liaison visible dans l'espace projet contrôlé par le propriétaire. | BLOCKED — aucun projet Lovable inspecté. |
| EV-003 | Référence du déploiement en cours : build ID, version, timestamp, environnement, source revision/commit. | Déploiement courant identifié et relié à la cible autorisée. | NOT COLLECTED — aucun identifiant de build. |
| EV-004 | Contrôle réseau public non intrusif : HTTP, redirections, TLS/certificat, timestamp, headers pertinents. | Réponse reproductible et TLS valide pour le domaine. | BLOCKED — récupération directe non réussie avec l'outil disponible; pas de test runtime accepté. |
| EV-005 | Capture expurgée de l'écran public non authentifié et routes publiques essentielles. | Domaine/page affichés sans compte ni donnée privée. | PARTIAL — résultat d'indexation et titre disponibles; pas de capture directe horodatée. |
| EV-006 | Version/build visible dans l'application ou métadonnées de déploiement. | Version consultable et reliée aux tests. | NOT COLLECTED. |
| EV-007 | Snapshot du code source lié au build : arborescence, lockfile, manifest, configs non secrètes. | SHA de commit/tag et inventaire cohérents; aucun secret. | BLOCKED — le dépôt GitHub DOMINICFINANCE ne contient pas le code applicatif observé. |
| EV-008 | Journal de préparation de deux comptes test A/B, rôles, approbation et preuve d'isolation; aucun mot de passe ou secret. | Deux comptes contrôlés activés dans l'environnement autorisé. | BLOCKED — comptes non fournis; aucun compte créé. |
| EV-009 | Captures AI-001 à AI-008, prompts synthétiques, réponses, calcul indépendant, version modèle si exposée. | Réponses reproductibles, exactitude, incertitude et isolation validées. | NOT COLLECTED — 0/8 AI exécuté. |
| EV-010 | Traces invitation, acceptation, permissions, partage, révocation et isolation pour SH-001 à SH-009. | A/B n'accèdent qu'aux ressources autorisées; révocation effective. | NOT COLLECTED — 0/9 SH exécuté. |
| EV-011 | Captures et réconciliation budgets/seuils/périodes pour BG-001 à BG-008 sur fixtures fictives. | Totaux, alertes, catégories et périodes conformes. | NOT COLLECTED — 0/8 BG exécuté. |
| EV-012 | Captures et calcul indépendant des objectifs GO-001 à GO-008 sur fixtures fictives. | Progression, cumul, restant, état et droits conformes. | NOT COLLECTED — 0/8 GO exécuté. |
| EV-013 | Rapports, filtres, tableaux, graphiques et exports expurgés pour RP-001 à RP-009. | Valeurs concordantes et permissions respectées. | NOT COLLECTED — 0/9 RP exécuté. |
| EV-014 | Preuve de cloisonnement A/B, tests négatifs de routes/API autorisés, journaux expurgés. | Aucune fuite inter-compte/espace; refus côté serveur, pas seulement masquage UI. | NOT COLLECTED — aucun test d'accès réalisé. |
| EV-015 | Revue sécurité non destructive : auth, règles d'accès/RLS si applicables, exposition publique, headers, dépendances et contrôles autorisés. | Risques classés; aucune vulnérabilité critique/haute non résolue dans le périmètre testé. | BLOCKED — aucun code/backend associé ni accès projet. |
| EV-016 | Dossier de clôture : manifest des preuves, SHA-256, build/deployment ID, matrice des tests, anomalies, corrections, retests et décision finale. | Tous tests applicables exécutés et preuves acceptées; écarts résiduels acceptés par le propriétaire. | NOT COLLECTED — clôture impossible. |

## Identité — éléments actuellement disponibles
1. GitHub : dépôt public takatakca/DOMINICFINANCE, branche main; fichiers observés = notes/documentation, aucun code app dans l'arborescence vérifiée.
2. Résultat de recherche web : page candidate titrée « Entrar — Dominic Finance » / « Dominic Finance »; contenu indexé avec écran de connexion et modules annoncés. Cette vue indiquait « Crawled: last month ».
3. Ouverture directe de la même référence : métadonnées/titre « Dominic Finance — Controle Financeiro Inteligente », aucune ligne de contenu lisible, et métadonnée distincte « Crawled: 4 months ago ». Les deux vues donnent donc des dates d'exploration différentes; aucune ne constitue un contrôle runtime en direct. Tentative de téléchargement direct échouée.
4. Aucune liaison indépendante entre l'URL et le dépôt GitHub. Conclusion : candidate plausible; identité officielle non confirmée.

## Inventaire
- EV-001 à EV-004 : identité/déploiement/transport à confirmer par sources contrôlées.
- EV-005 : partiel via index public; à remplacer par capture directe horodatée lorsque l'accès live est possible.
- EV-006 à EV-008 : version, code source et comptes test manquants.
- EV-009 à EV-015 : tests fonctionnels et sécurité non exécutés.
- EV-016 : clôture non disponible.

## Statut
PACK PRÉPARÉ — 0 preuve fonctionnelle acceptée. Aucun compte créé, aucune connexion, aucune donnée financière saisie, aucune transaction ou paiement.
