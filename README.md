<div align="center">

<img src="docs/readme/banner.svg" alt="HR Management — Odoo 18 : congés, employés, pointeuses biométriques" width="100%" />

<br />

<p>
  <img src="https://img.shields.io/badge/Odoo-18.0-714B67?style=for-the-badge&logo=odoo&logoColor=white" alt="Odoo 18" />
  <img src="https://img.shields.io/badge/Python-3.10+-714B67?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/PostgreSQL-DB-714B67?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/ZKTeco-pyzk_0.9-017E84?style=for-the-badge" alt="pyzk" />
  <img src="https://img.shields.io/badge/ISO-9001:2015-017E84?style=for-the-badge" alt="ISO 9001:2015" />
  <img src="https://img.shields.io/badge/License-LGPL--3-555?style=for-the-badge" alt="LGPL-3" />
</p>

<p>
  <b>Trois modules Odoo 18 pour piloter les RH : congés, dossiers employés et pointage biométrique.</b><br />
  <sub>Adaptés au droit du travail marocain · Automatisés par crons · Traçables de bout en bout</sub>
</p>

<p>
  <a href="#-modules">Modules</a> &nbsp;·&nbsp;
  <a href="#-architecture">Architecture</a> &nbsp;·&nbsp;
  <a href="#-pointage">Pointage</a> &nbsp;·&nbsp;
  <a href="#-installation">Installation</a> &nbsp;·&nbsp;
  <a href="#-tâches-planifiées">Crons</a> &nbsp;·&nbsp;
  <a href="#-sécurité">Sécurité</a>
</p>

</div>

<br />

## 🧩 Modules

<table>
<tr>
<td width="33%" valign="top">
<h3>👤 employee</h3>
<sub><code>Employee_custom</code> · 18.0.1.0.0</sub>
<p>Enrichit la fiche employé.</p>
<ul>
<li><b>Badge pointeuse</b>, date d'embauche, type (Ouvrier · Employé · Cadre)</li>
<li><b>Types de département</b> : Siège, Agence, Warehouse, Aéroport</li>
<li><b>Shift</b> jour / nuit, proposé selon le département</li>
<li><b>Solde congé</b> : +1,5 j / mois, bonus d'ancienneté tous les 5 ans</li>
<li><b>Périodes d'essai</b> 1 &amp; 2 avec alertes email et note dans le chatter</li>
<li>Solde modifiable uniquement par les administrateurs</li>
</ul>
</td>
<td width="33%" valign="top">
<h3>🌴 holiday</h3>
<sub><code>HR New Time Off - Mapping FR</code> · 1.0</sub>
<p>Refond la gestion des congés.</p>
<ul>
<li>Saisie par <b>plage complète</b>, <b>demi-journée</b> ou <b>heures</b></li>
<li>Catégories : payée, impayée, maladie, autres</li>
<li>Congés <b>maternité</b>, <b>mariage</b>, <b>décès</b> avec quotas suivis</li>
<li>Circuit : <i>Non confirmé → Manager → RH</i>, congé pour un autre employé, remplaçant</li>
<li><b>Jours fériés marocains</b> et avertissement s'ils tombent dans la demande</li>
<li><b>Alertes d'expiration</b> du solde (cycle de 2 ans, 90 j avant)</li>
<li>Assistant « Total solde congé »</li>
</ul>
</td>
<td width="33%" valign="top">
<h3>🕒 attendance_devices</h3>
<sub><code>Attendance Devices</code> · 1.2</sub>
<p>Relie les pointeuses à <code>hr.attendance</code>.</p>
<ul>
<li>Pointeuses <b>ZKTeco</b> en réseau via <code>pyzk</code>, lecture en parallèle</li>
<li>Pointages bruts conservés et journal de synchronisation</li>
<li><b>Shifts</b> configurables : horaires, pause, samedi, seuil de nuit</li>
<li>Calcul des pauses, heures nettes et <b>statuts</b> automatiques</li>
<li>Génération des <b>absences</b>, prise en compte des congés validés</li>
<li><b>Contrôle de dérive</b> d'horloge des pointeuses</li>
<li>Vue d'ensemble et filtres par date / département</li>
</ul>
</td>
</tr>
</table>

<br />

## 🏗️ Architecture

<img src="docs/readme/architecture.svg" alt="Architecture : employee, holiday et attendance_devices sur Odoo 18" width="100%" />

| Module               | Dépend de                                   | Modèles principaux |
| -------------------- | ------------------------------------------- | ------------------ |
| `employee`           | `base`, `hr`, `hr_holidays`                 | `hr.department.type` · extension de `hr.employee` |
| `holiday`            | `hr`, `hr_holidays`                         | `hr.public.holiday` · `hr.solde.expiry.alert` · extensions de `hr.leave`, `hr.leave.type` |
| `attendance_devices` | `hr`, `base`, `hr_attendance`, **`employee`** | `attendance.device` · `attendance.device.punch` · `attendance.device.sync.log` · `attendance.shift.config` · `attendance.status` |

<details>
<summary><b>📁 Structure du dépôt</b></summary>

<br />

```
HR---Management-Odoo18/
├── employee/
│   ├── models/          # hr_employee (solde, PE, shift) · hr_department_type
│   ├── data/            # types de département, crons, modèles d'email
│   ├── views/
│   └── security/
├── holiday/
│   ├── models/          # hr_leave (circuit, quotas) · jours fériés · alertes solde
│   ├── wizards/         # total solde congé · avertissement jours fériés
│   ├── controllers/     # /odoo/time-off-approval
│   ├── data/            # jours fériés marocains, cron, email d'alerte
│   ├── views/
│   └── security/        # groupes + règles d'enregistrement
├── attendance_devices/
│   ├── models/          # device, punch, sync log, shift config, statuts, hr_attendance
│   ├── wizard/          # vue d'ensemble · filtre par date
│   ├── data/            # statuts, shifts, crons
│   ├── docs/            # procédure PR-RH-01 (ISO 9001)
│   ├── views/
│   └── security/
└── requirements.txt     # lxml · python-dateutil · pyzk
```

</details>

<br />

## 🕒 Pointage

<img src="docs/readme/pipeline.svg" alt="Du badge à la paie : pointeuse, synchro, nettoyage, calcul, statuts, validation RH" width="100%" />

- **Journée de shift** : un pointage avant le seuil de nuit (06:00 par défaut) est rattaché à la veille.
- **Double badge** : deux passages à moins de 60 s sont fusionnés.
- **Pas de perte** : si une pointeuse ne répond pas, la dernière date de synchro n'avance pas et les pointages sont récupérés au cycle suivant.
- **Synchro sérialisée** : un verrou empêche deux traitements simultanés de créer des doublons.
- **Jours non travaillés** : aucune absence le dimanche, ni le samedi pour les shifts sans horaire samedi.

<img src="docs/readme/statuses.svg" alt="Statuts de présence" width="100%" />

Chaque statut **s'ajoute sans jamais être effacé** : l'historique d'une non-conformité reste inaltérable. Pour modifier une heure, les RH doivent d'abord cocher **« Résolut »** et choisir un motif dans une liste fermée (oubli de badge, mission externe, panne de pointeuse, absence justifiée, dérogation…).

<details>
<summary><b>⚙️ Seuils par défaut (configurables par shift)</b></summary>

<br />

| Critère                        | Défaut   | Effet |
| ------------------------------ | -------- | ----- |
| Tolérance de retard            | 30 min   | Au-delà → **Retard** |
| Délai d'absence matinale       | 2 h 30   | Au-delà → **Absence matinale** |
| Durée maximale de pause        | 1 h 15   | Au-delà → **Retard de pause** ou **Absence après-midi** |
| Grâce d'absence après-midi     | 2 h      | Pas de retour → **Absence après-midi** |
| Heures supplémentaires max     | 2 h      | Sans sortie → **Missing Checkout** |
| Seuil de nuit                  | 06:00    | Rattachement à la veille |
| Profondeur de détection        | 7 jours  | Scan des jours manquants |
| Tolérance de dérive d'horloge  | 60 s     | Au-delà → pointeuse non conforme |

</details>

> [!NOTE]
> Le fonctionnement complet est décrit dans la procédure qualité
> [**PR-RH-01 — Gestion du temps de présence**](attendance_devices/docs/PR-RH-01_Gestion_du_temps_de_presence.md)
> (ISO 9001:2015) : rôles RACI, circuit des anomalies, verrouillage avant paie, indicateurs et maîtrise de l'instrument de mesure.

<br />

## 📊 Règles de congé

| Règle | Détail |
|-------|--------|
| Acquisition mensuelle | **1,5 jour** par mois, crédité le 1ᵉʳ du mois |
| Ancienneté | **+1,5 jour / an** par tranche de 5 ans (taux mensuel augmenté), plus un bonus de 1,5 j le mois anniversaire des 5, 10, 15… ans |
| Expiration | Alerte **90 jours** avant chaque échéance de **2 ans** depuis l'embauche, avec email |
| Jours fériés | Calendrier marocain (Nouvel An, Manifeste de l'Indépendance, Fête du Travail, Fête du Trône, Oued Eddahab, Révolution du Roi et du Peuple, Fête de la Jeunesse, Marche Verte…) |
| Congés spéciaux | Maternité, mariage, décès : jours consommés / restants suivis par employé |

<br />

## 🚀 Installation

> Prérequis : **Odoo 18** (Community ou Enterprise), Python 3.10+, PostgreSQL, et un accès réseau aux pointeuses ZKTeco.

**1. Récupérer les modules**

```bash
git clone https://github.com/YassirEdk/HR---Management-Odoo18.git custom-addons
```

**2. Installer les dépendances Python**

```bash
pip install -r custom-addons/requirements.txt
```

**3. Déclarer le dossier dans `odoo.conf`**

```ini
[options]
addons_path = /chemin/vers/odoo/addons,/chemin/vers/custom-addons
```

**4. Installer les modules** — dans cet ordre, depuis *Applications* (mode développeur → *Mettre à jour la liste*) ou en ligne de commande :

```bash
odoo -c odoo.conf -d ma_base -i employee,holiday,attendance_devices
```

**5. Configurer**

1. *Employés* → renseigner le **badge**, le **département**, la **date d'embauche** et le **shift**.
2. *Présences → Pointeuses* → ajouter chaque appareil (**IP**, **port**, fuseau horaire).
3. *Présences → Configuration des shifts* → ajuster horaires et seuils.
4. Lancer une première synchronisation manuelle, puis laisser les crons prendre le relais.

<br />

## ⏱️ Tâches planifiées

| Module               | Tâche                                            | Fréquence |
| -------------------- | ------------------------------------------------ | --------- |
| `attendance_devices` | Synchroniser toutes les pointeuses               | 10 min    |
| `attendance_devices` | Rafraîchir les statuts                           | 15 min    |
| `attendance_devices` | Générer les absences                             | 30 min    |
| `attendance_devices` | Clôturer les enregistrements d'absence           | 1 h       |
| `attendance_devices` | Clôturer les sorties manquantes                  | 1 jour    |
| `attendance_devices` | Réparation nocturne (ré-import + recalcul)       | 1 jour    |
| `employee`           | Incrément mensuel du solde congé                 | 1 mois    |
| `employee`           | Vérification des périodes d'essai                | 1 jour    |
| `holiday`            | Vérification de l'expiration du solde            | 1 jour    |

<br />

## 🔐 Sécurité

| Module               | Groupes                                   |
| -------------------- | ----------------------------------------- |
| `employee`           | Gestion Employés : **RH** · **Manager**   |
| `holiday`            | Time Off : **Holiday User** · **Holiday Manager** · **Holiday RH** |
| `attendance_devices` | Attendance Devices : **HR** · **Administrator** |

- Seuls les **administrateurs** modifient le solde congé, les connexions des pointeuses et les seuils de shift.
- Les **managers** valident les congés de leur équipe ; les **RH** donnent la validation finale.
- Des **règles d'enregistrement** limitent un utilisateur simple à ses propres demandes en brouillon / non confirmées ; managers et RH ont un accès élargi.

<br />

<div align="center">

Conçu &amp; développé par<br />
<a href="https://eddakhouche-prtfl.vercel.app/"><img src="https://img.shields.io/badge/%3C%20EDDAKHOUCHE%20%2F%3E-714B67?style=for-the-badge" alt="Eddakhouche" /></a>

<br /><br />

<sub>Modules sous licence LGPL-3 · Odoo est une marque d'Odoo S.A.</sub>

</div>
