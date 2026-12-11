# DOMINICFINANCE — second recheck GitHub, intégrations et preuve publique — 2026-12-11

## Scope
Reprise en lecture seule, sans reset. Aucun achat, paiement, transfert, transaction, création/connexion de compte, saisie de données financières, changement applicatif, modification de configuration ou déploiement. Aucune donnée personnelle approuvée ou partagée. Aucun courriel envoyé.

## GitHub — état constaté avant publication de ce journal
Dépôt : https://github.com/takatakca/DOMINICFINANCE  
Branche par défaut : `main`  
HEAD avant cette note : `1c25c7ee45095744fa92d20afd0cf8af1bf82b9f`  
Dépôt public; permissions du connecteur : admin/maintain/push disponibles.  
Branche `main` : `protected=false`, `protection.enabled=false`.

Contrôles relancés :
- PR tous états : `[]`.
- GitHub Actions pour `main` : `total_count=0`, `workflow_runs=[]`.
- Runs sur le HEAD ci-dessus pour `push` : `[]`; pour `pull_request` : `[]`.
- Combined status du HEAD : `statuses=[]`.
- Releases : `[]`.
- Arbre Git récursif : `truncated=false`, huit fichiers, tous Markdown. Aucun code applicatif, manifest/lockfile ou workflow GitHub Actions visible.
- L'endpoint API `/repos/takatakca/DOMINICFINANCE/deployments` reste non autorisé par le connecteur (HTTP 400, endpoint non admis). Une tentative d'ouverture web de la même API n'a pas été accessible. Ces restrictions d'outil ne démontrent ni présence ni absence d'un déploiement.

La branche principale n'a pas été modifiée au-delà de la publication de ce journal. Aucun merge ou changement de protection n'a été tenté.

## Preuve publique candidate — contrôle répété
URL candidate : https://dominicfinance1.lovable.app/

- La recherche publique fournit toujours un extrait titré « Entrar — Dominic Finance » avec un écran de connexion et des modules marketing (Financial AI, Shared Spaces, sécurité, langues, budgets, calendrier, rapports, objectifs et cartes virtuelles). Le résultat indique `Crawled: last month`; ce contenu est un extrait indexé, non une vérification du runtime.
- L'ouverture directe via la recherche affiche le titre « Dominic Finance — Controle Financeiro Inteligente », `Crawled: today`, mais zéro ligne lisible. Aucun code HTTP, certificat TLS, contenu de session ou parcours fonctionnel n'est établi.
- Vérification directe depuis l'environnement d'exécution : `getent` ne renvoie aucune adresse; `curl -sSIL --max-time 10 https://dominicfinance1.lovable.app/` échoue avec `curl: (6) Could not resolve host`. C'est une limite DNS de cet environnement, pas une preuve que le site est hors ligne pour tous.

État des preuves : EV-005 reste PARTIAL (élément de recherche indexé seulement); aucune preuve LIVE n'est ACCEPTED. EV-001/EV-002 restent BLOCKED, EV-003/EV-006 NOT COLLECTED, EV-004 BLOCKED faute de réponse HTTP/TLS directe reproductible. L'URL officielle, le projet Lovable correspondant, son propriétaire et son lien avec le dépôt sont toujours non confirmés.

## Intégrations
Lovable : `status=ENABLED`, `installation_policy=AVAILABLE`, `installed=false`. Aucun espace de travail/projet Lovable n'est accessible dans cette session; aucune inspection du projet n'a eu lieu.

Google Drive : `status=DISABLED_BY_ADMIN`, `installation_policy=NOT_AVAILABLE`, `installed=false`. **Drive est indisponible et non synchronisé** : aucun fichier Drive n'a été lu, écrit ou mis à jour.

## Tests
Matrice : https://github.com/takatakca/DOMINICFINANCE/blob/main/TEST-MATRIX-42.md  
Pack EV : https://github.com/takatakca/DOMINICFINANCE/blob/main/EVIDENCE-PACK-EV-001-016.md

Résultat : 0/42 tests exécutés (AI 0/8, SH 0/9, BG 0/8, GO 0/8, RP 0/9); aucun PASS/FAIL. 0/16 preuves fonctionnelles acceptées. Aucun compte A/B ni sandbox/staging fournis; aucun compte n'a été créé et aucune donnée financière réelle manipulée.

## Blocage propriétaire/opérateur — responsable et action précise
Responsable requis : propriétaire/opérateur du workspace Lovable qui contrôle le projet supposé servir `dominicfinance1.lovable.app`. Son identité n'est pas établie par les preuves publiques ou le dépôt documentaire; ne pas présumer que le propriétaire GitHub et l'opérateur Lovable sont la même personne.

Actions requises :
1. Le propriétaire connecte Lovable à ChatGPT avec le compte du workspace (état vérifié : `installed=false`) et confirme explicitement que l'URL est l'application officielle DOMINICFINANCE, avec autorisation de lecture et périmètre de tests.
2. Il rend accessible le projet Lovable exact et fournit le project ID/slug, la preuve des paramètres de domaine indiquant le domaine publié/actif, le build/deployment ID, son horodatage, l'environnement et la révision source.
3. Il identifie le dépôt source réellement relié à ce build ou fournit l'export source. Le dépôt GitHub audité ici ne contient que des documents de suivi.
4. Avant tout test, il prépare un environnement sandbox/staging isolé, deux comptes de test A/B, rôles, données fictives et procédure de nettoyage. Les comptes doivent être préprovisionnés par le propriétaire; aucun compte ne sera créé par l'agent.
5. L'administrateur ChatGPT réactive Google Drive; l'agent ne peut pas lever `DISABLED_BY_ADMIN`.

Après ces prérequis : collecter EV-001 à EV-004 sur la cible/build confirmé, confirmer EV-005 depuis l'origine directe, inspecter le code relié, exécuter les 42 scénarios dans l'ordre défini, recueillir et accepter EV-001..EV-016, traiter les écarts dans le seul périmètre autorisé, retester et consigner la clôture.

## Conclusion
**EN COURS — BLOQUÉ — PAS 100 % FINALISÉ NI LIVE-VÉRIFIÉ.** Le seul avancement sûr dans cette passe est ce contrôle et sa consignation GitHub. Aucun courriel envoyé. Drive explicitement non synchronisé.
