# DOMINICFINANCE — journal de recontrôle public et GitHub — 2026-12-11

## Périmètre

Suite de la reprise précédente, sans reset. Contrôles en lecture seule de GitHub, du résultat public indexé, de l'ouverture directe de l'URL candidate et des états d'intégration. Aucun achat, paiement, transfert, transaction, création de compte, connexion ou saisie financière. Aucun changement applicatif, de code, de configuration ou de déploiement. Aucune donnée personnelle approuvée ou partagée. Aucun courriel envoyé.

## GitHub — état vérifié avant cette note

Dépôt : https://github.com/takatakca/DOMINICFINANCE  
Branche par défaut : `main`  
HEAD avant ce journal : `5d4aefc698e887002cb86f881dc67321327ed437`  
Branche non protégée : `protected=false`, `protection.enabled=false`.  
Arbre récursif avant ce commit : huit fichiers, tous Markdown; aucun code applicatif, manifeste, lockfile ou workflow n'est visible; `truncated=false`.

État recontrôlé :
- PR (tous états) : `[]`.
- GitHub Actions pour `main` : `total_count=0`, `workflow_runs=[]`.
- Runs associés au HEAD pour les événements `push` et `pull_request` : listes vides.
- Combined commit status du HEAD : `statuses=[]`.
- Releases : `[]`.
- Endpoint API GitHub `deployments` : toujours refusé par le connecteur avec HTTP 400 (« not an allowed public GitHub repository or search endpoint »). Cette erreur est une limite de l'outil et ne prouve pas l'absence de déploiements. Le service de déploiement Lovable/externe n'est pas observable via ce dépôt.

## Application publique candidate — élément indexé plus détaillé

URL candidate : https://dominicfinance1.lovable.app/

Nouvelles observations web recueillies le 2026-12-11 :
- Le résultat indexé s'intitule « Entrar — Dominic Finance ». Il présente un écran de connexion (« Continue With Google », champs username/email et password, bouton Sign In, possibilité Sign Up), une bannière cookies et des modules annoncés : Financial AI, Shared Spaces, Full Security, 4 Languages, Financial Goals, Budgets, Calendar, Reports, Travel Goals et Virtual Cards.
- Le résultat indexé indique `Crawled: last month`. Il s'agit de contenu extrait du cache/index, pas d'une session HTTP actuelle, et les boutons n'ont pas été utilisés.
- L'ouverture directe de la même URL dans la recherche web affiche le titre « Dominic Finance — Controle Financeiro Inteligente » et `Crawled: today`, mais renvoie **0 ligne lisible**. Cette date concerne l'exploration/indexation de la page; elle ne fournit aucun contenu d'origine, code de statut HTTP ou preuve d'une authentification/fonctionnalité en état de marche.
- Le runtime de cette session avait échoué sur la résolution DNS de ce domaine lors des essais précédents (`curl: (6) Could not resolve host`). Aucun nouveau contrôle HTTP/TLS direct de l'origine n'a pu être effectué dans cette passe.
- Aucune preuve ne relie l'URL au projet Lovable exact, à un opérateur identifié, au domaine publié d'un projet visible, à un build ID/deployment ID, à une revision source ou au dépôt GitHub ci-dessus.

Conclusion publique : **EV-005 reste PARTIAL** (texte indexé détaillé, plus titre indexé récent); ce n'est pas une preuve LIVE ACCEPTED. L'identité officielle reste **PLAUSIBLE — NON CONFIRMÉE**. EV-001/EV-002 restent BLOCKED; EV-003/EV-006 restent NOT COLLECTED; EV-004 reste BLOCKED faute de réponse HTTP/TLS directe reproductible.

## Intégrations — état courant constaté

Lovable :
- `status=ENABLED`
- `installation_policy=AVAILABLE`
- `installed=false`
L'intégration est disponible, mais non connectée. Aucun outil du workspace n'est exposé et aucun projet Lovable n'a pu être inspecté. La suggestion de connexion affichée précédemment n'est pas une connexion établie.

Google Drive :
- `status=DISABLED_BY_ADMIN`
- `installation_policy=NOT_AVAILABLE`
- `installed=false`
Aucun accès Drive disponible. Aucune note lue, écrite ou synchronisée dans Drive; **Drive n'est pas synchronisé**.

## Tests et preuves

Matrice : [TEST-MATRIX-42.md](https://github.com/takatakca/DOMINICFINANCE/blob/main/TEST-MATRIX-42.md)  
Registre EV : [EVIDENCE-PACK-EV-001-016.md](https://github.com/takatakca/DOMINICFINANCE/blob/main/EVIDENCE-PACK-EV-001-016.md)

- AI : 0/8.
- SH : 0/9.
- BG : 0/8.
- GO : 0/8.
- RP : 0/9.
- Total : **0/42 exécuté**; aucun PASS ou FAIL.
- Aucun compte A/B fourni, aucun compte créé ou connecté, aucune fixture financière saisie.
- EV-001..EV-016 : pack prêt à l'emploi, aucune preuve fonctionnelle ACCEPTED.
- Audit de code : bloqué faute de dépôt/source relié au build candidat.

## Responsable requis et action suivante

Responsable requis : **propriétaire/opérateur du workspace Lovable qui contrôle le projet correspondant (s'il existe) à `dominicfinance1.lovable.app`**. Son identité exacte ne peut être établie à partir des observations publiques et du dépôt GitHub. Ne pas supposer que le propriétaire du dépôt documentaire est la même personne.

Actions précises :
1. Connecter l'intégration Lovable à ChatGPT avec le compte détenant le workspace (état vérifié ici : `installed=false`).
2. Confirmer par écrit que cette URL est l'application officielle DOMINICFINANCE et autoriser explicitement l'inspection et le périmètre de test.
3. Rendre accessible le projet Lovable exact et fournir project ID/slug, preuve dans les paramètres du projet que le domaine est publié/actif, build/deployment ID, horodatage et source revision.
4. Identifier le vrai repo source relié au déploiement ou fournir l'export source correspondant; `takatakca/DOMINICFINANCE` ne contient que la documentation de suivi.
5. Pour exécuter la matrice : fournir un sandbox/staging isolé et autorisé, deux comptes de test A/B préprovisionnés par le propriétaire, les rôles, fixtures fictives et une procédure de nettoyage. L'agent ne crée pas les comptes et ne manipule aucune vraie donnée financière.
6. Pour Drive : l'administrateur doit réactiver l'accès au connecteur; aucune action de l'agent ne peut lever `DISABLED_BY_ADMIN`.

Ordre de reprise : confirmer EV-001/002, collecter EV-003/004 sur un chemin réseau résolu, capturer EV-005 depuis la cible directe et build identifié, valider P0–P5, inspecter la source liée, exécuter les 42 cas dans l'ordre, recueillir et faire accepter EV-001..EV-016, traiter les écarts uniquement dans l'autorisation accordée, retester, puis rédiger la clôture.

## Statut

**EN COURS — BLOQUÉ — NON 100 % LIVE-VÉRIFIÉ.**

Aucun courriel envoyé. GitHub est le seul registre mis à jour dans ChatGPT; Google Drive demeure admin-disabled et non synchronisé.
