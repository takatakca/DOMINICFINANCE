# DOMINICFINANCE — suivi du dépôt, branche applicative et validation LIVE

Dernière réconciliation documentaire : **2026-12-14**. Pour le dernier détail des cycles de vérification, lire d'abord le [handoff, worklog et la file d'actions](HANDOFF-2026-12-14.md) avant toute reprise.

## Dépôt GitHub

- Dépôt : https://github.com/takatakca/DOMINICFINANCE
- Visibilité : public
- Branches observées : `main` et `claude/gmail-financial-extraction-t5qvy0`; les deux sont non protégées.
- `main` contient la documentation de validation de la cible Lovable (11 fichiers Markdown avant le handoff du 2026-12-14), pas le code de l'interface.
- La branche `claude/gmail-financial-extraction-t5qvy0` contient une pipeline Python distincte d'extraction financière locale à partir d'exports Gmail. Elle est divergente, sans PR, et n'est pas identifiée comme source de l'app Lovable. Ne pas la fusionner avant décision et revue de l'opérateur; consulter le dernier handoff pour le compte ahead/behind vérifié après les mises à jour documentaires.
- PR (tous états) : aucune; GitHub Actions sur `main` : zéro run; releases : aucune.
- Les endpoints API de déploiement/environnements sont refusés par le connecteur; cet échec ne prouve pas l'absence de déploiement externe.

## App publique candidate

URL candidate : https://dominicfinance1.lovable.app/

Identité officielle, propriétaire du workspace, projet Lovable, build/deployment ID et source commit non confirmés. La recherche indexée présente un ancien extrait de connexion, mais l'ouverture directe récente donne zéro ligne lisible. Le contrôle DNS local échoue; ce n'est pas une preuve que le site est hors ligne pour tous. Voir le handoff du 14 décembre pour les éléments et limitations exacts.

## Validation

- Application : **0/42 tests exécutés**, aucun PASS/FAIL.
- Preuves fonctionnelles : **0/16 ACCEPTED**.
- La branche Gmail a 8 tests unitaires synthétiques réussis lors de la dernière passe; ils sont indépendants des 42 tests de l'application. Un défaut statique du résumé financier reste à corriger avant toute intégration.
- Matrice : [TEST-MATRIX-42.md](TEST-MATRIX-42.md).
- Registre de preuves : [EVIDENCE-PACK-EV-001-016.md](EVIDENCE-PACK-EV-001-016.md).
- Statut consolidé et handoff : [HANDOFF-2026-12-14.md](HANDOFF-2026-12-14.md).
- Statut précédent conservé comme historique : [STATUS-2026-12-11.md](STATUS-2026-12-11.md).

## Actions externes

Le propriétaire/opérateur réel du workspace Lovable doit confirmer l'URL officielle, donner accès au projet, fournir project ID/slug, domaine publié/Live, build ID, source commit et dépôt lié, puis fournir un sandbox autorisé avec comptes A/B préprovisionnés et fixtures fictives. Matt est concerné uniquement s'il contrôle réellement ce workspace.

L'administrateur ChatGPT/workspace doit réactiver Google Drive. État vérifié : `DISABLED_BY_ADMIN`, `NOT_AVAILABLE`, `installed=false`; aucun fichier Drive n'a été lu, écrit ou synchronisé.

## Règles de périmètre

Aucun achat, paiement, commande, connexion Gmail, utilisation de données financières réelles, approbation/partage de données personnelles, reset, changement DNS, déploiement ou courriel. Aucune donnée de mailbox ni sortie financière ne doit être poussée dans ce dépôt public.
