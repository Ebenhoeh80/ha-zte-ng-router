[![HACS Default](https://img.shields.io/badge/HACS-Default-orange.svg)](https://github.com/hacs/integration)
![Installation Count](https://img.shields.io/badge/dynamic/json?color=41BDF5&logo=home-assistant&label=integration%20usage&suffix=%20installs&cacheSeconds=15600&url=https://analytics.home-assistant.io/custom_integrations.json&query=$.zte_ng_router.total)

[English](README.md) · [Deutsch](README.de.md) · **Français** · [Español](README.es.md)

# ZTE NG Router – Intégration personnalisée pour Home Assistant

[![Sponsor sur GitHub](https://img.shields.io/badge/%E2%9D%A4%20Sponsor%20sur%20GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Ebenhoeh80)
[![Faire un don via PayPal](https://img.shields.io/badge/%E2%9D%A4%20Faire%20un%20don-PayPal-00457C.svg?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/pool/9p84qTHCFr?sr=wccr)
[![Offrez-moi un café](https://img.shields.io/badge/%E2%98%95%20Offrez--moi%20un%20caf%C3%A9-FFDD00.svg?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/daneben)

Cette intégration cible les **plateformes de routeurs ZTE NG récentes** qui partagent une structure de firmware et d'API commune.


### Modèles pris en charge
- **ZTE G5TC** – 5G FWA / CPE d'intérieur  
- **ZTE G5TS** – 5G CPE d'intérieur (Wi-Fi 6)  
- **ZTE G5C**  
- **ZTE G5 Max**  
- **ZTE G5 Ultra**

<img width="241" height="340" alt="image" src="https://github.com/user-attachments/assets/5c20d64b-420c-4eb6-9755-0bcd7ee9628e" />
<img width="232" height="317" alt="image" src="https://github.com/user-attachments/assets/f106729c-4dea-4360-8d36-cc292df123d0" />

> ⚠️ La prise en charge dépend de la **version du firmware et des personnalisations de l'opérateur**. Gardez à l'esprit que, tant que l'intégration fonctionne, vous serez déconnecté de la WebUI à chaque interrogation, car ces appareils n'autorisent qu'une seule connexion à la fois.

Si vous rencontrez un problème avec cette intégration, pensez à le signaler via un ticket.

## Installation

Cliquez ici pour ouvrir directement HACS dans Home Assistant et installer cette intégration personnalisée.

[![HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Ebenhoeh80&repository=ha-zte-ng-router&category=integration)

## Fonctionnalités

La disponibilité des fonctions dépend du modèle de routeur et du firmware.

- Statut de connexion et durée de fonctionnement  
- Technologie d'accès (4G / 5G / NR)  
- Mesures du signal radio (RSRP, RSRQ, SINR, PCI, bandes)  
- Informations WAN / IP externe  
- Compteurs de trafic et débit actuel  
- Volumes quotidiens de téléchargement et d'envoi, et compteurs cumulés d'erreurs et de pertes de paquets
- Paramètres de limite mensuelle en lecture seule, seuil d'avertissement, statut de dépassement et calendrier de réinitialisation du trafic
- Utilisation de la RAM correspondant au pourcentage affiché par la WebUI du routeur (mémoire disponible, arrondie au pour cent)
- Statut des mises à jour du firmware, version proposée et progression du téléchargement
- Vérification manuelle du firmware et bouton distinct pour lancer la mise à jour
- Latitude et longitude GNSS avec statut de fix, source et heure de fix d'origine du routeur
- Trackers optionnels pour les clients WLAN et LAN, avec MAC, IP, nom d'hôte et historique de présence
- Lecture de la boîte de réception SMS (nombre, non lus, capacité de stockage et horodatage du dernier message)
- Événement `zte_ng_router_sms_received` pour les SMS entrants (voir [SMS reçus](#sms-reçus))
- Rédaction et envoi de SMS (via un champ texte et un bouton de Home Assistant)  
- Informations sur l'appareil (modèle, firmware, IMEI/ICCID lorsque disponibles)  
- Diagnostic téléchargeable avec les réglages sélectionnés, la méthode de connexion, le statut des interrogations et l'identité du firmware ; sans URL du routeur ni données brutes
- Commandes optionnelles (par ex. redémarrage, activation ou désactivation des données mobiles)

Si une fonction manque, ouvrez un ticket pour la signaler.

### Noms des entités

Les noms des entités utilisent le système de traduction standard de Home Assistant, avec des traductions anglaises et allemandes. Home Assistant ajoute automatiquement le nom de l'appareil. Les identifiants d'entité existants, les unique IDs, les noms personnalisés et les choix d'activation ou de désactivation sont conservés. Les noms d'hôte des clients réseau ne sont pas traduits.

### Groupes d'interrogation

- **Rapide** (5 secondes par défaut) : débits de téléchargement et d'envoi, horodatage de connexion, utilisation CPU/RAM, volumes quotidiens de téléchargement et d'envoi, erreurs et pertes de paquets.
- **Lent/complet** (60 secondes par défaut) : autres capteurs, y compris le trafic mensuel, les réglages et le statut des limites de données, le calendrier de réinitialisation, le statut et la progression du firmware, ainsi que le GNSS.

Les deux intervalles sont configurables. Les compteurs quotidiens et de paquets sont déjà fournis par la requête de trafic rapide ; la RAM ajoute `meminfo` à la requête CPU existante. Ces capteurs n'ajoutent donc aucune requête HTTP au cycle d'interrogation rapide. Les actions manuelles sur le firmware demandent une actualisation complète, sans intégrer en permanence les métadonnées du firmware à l'interrogation rapide.

### Suivi des clients réseau

1. Dans le dialogue **Configurer** de l'intégration, activez **Track network clients (Wi-Fi and LAN)**.
2. Après la détection, ouvrez **Paramètres > Appareils et services > Entités**, filtrez sur cette intégration et incluez les entités désactivées. Activez les trackers souhaités.
3. Ajoutez ces entités `device_tracker` à un tableau de bord, à une automatisation ou à une personne sous **Paramètres > Personnes**. Les nouveaux trackers sont désactivés par défaut ; vos choix d'activation ou de désactivation ultérieurs sont conservés.

Le suivi est désactivé par défaut et n'ajoute aucune requête lorsqu'il est désactivé. Lorsqu'il est activé, les listes de clients sont lues pendant l'interrogation lente/complète, et non pendant l'interrogation rapide. Les routeurs UBUS qui exposent `router_wireless_access_list` et `router_lan_access_list` sont pris en charge ; aucune API client GoForm n'est supposée. Les clients WLAN actifs et les clients LAN filaires sont suivis, pas les listes hors ligne ni les baux DHCP. La couverture des réseaux invités, mesh et switchs dépend de ce que le routeur signale. L'appel LAN partage le lot de clients avec les pages WLAN et la vérification finale du nombre ; il n'ajoute donc aucune requête HTTP supplémentaire à ce cycle d'interrogation lente.

Chaque tracker est identifié par l'entrée du routeur et par la MAC normalisée ; un changement d'IP ou de nom d'hôte ne crée donc pas d'entités en double. Il expose le nom d'hôte, l'IPv4, l'IPv6 (si fourni), le `interface_type` brut et `last_seen` en UTC. Aucune correspondance bande ou SSID n'est inventée. `connection_type` vaut `wifi`, `lan` ou `wifi+lan` lorsqu'une MAC figure dans les deux listes ; `connection_types` expose ces valeurs sous forme de liste. La même MAC conserve un seul tracker lorsque le type de connexion change. Les MAC filaires et sans fil distinctes restent des trackers séparés, car leur identité physique ne peut pas être déduite. Les adresses IP des trackers déconnectés sont les dernières valeurs connues. Les MAC, IP et noms d'hôte de la liste des clients ne sont pas écrits dans les journaux bruts d'interrogation.

`home` signifie « vu sur le WLAN ou le LAN de ce routeur », et non la preuve qu'une personne se trouve physiquement à la maison. Un retour est signalé lors de la prochaine interrogation réussie. Une absence n'est signalée qu'après la **Client absence grace period** (180 secondes par défaut, configurable de 0 à 3600), à partir du premier instantané complet où ce client manque. Avec l'intervalle lent par défaut, la détection d'un départ prend donc environ 3 à 4 minutes. Toutes les pages et les nombres finaux d'appareils doivent concorder avant qu'une absence soit confirmée. Si une liste de clients échoue, les observations de l'autre liste restent utilisables, mais les clients manquants deviennent indisponibles au lieu d'être signalés absents. Une variation du nombre ou l'échec des deux listes rend tous les trackers indisponibles ; les autres capteurs restent utilisables. Les pauses d'interrogation figent le dernier état et réinitialisent le délai de grâce d'absence. Les redémarrages restaurent les identités des trackers existants et les métadonnées `last_seen` des trackers activés, mais ne restaurent pas un état de présence supposé. Les clients hors ligne peuvent rester inconnus après un redémarrage jusqu'à la confirmation du délai de grâce.

Les téléphones qui utilisent des adresses MAC privées aléatoires peuvent apparaître comme de nouveaux clients. Il s'agit d'un suivi en lecture seule : il ne bloque, ne déconnecte ni ne modifie aucun client ni aucun routeur.

### Firmware et GNSS

Les métadonnées du firmware et le GNSS sont lus lors de l'interrogation complète normale, et non pendant l'interrogation rapide. La lecture du statut du firmware ne recherche pas de mises à jour et ne lance aucun téléchargement. Utilisez **Check Firmware Update** pour demander au routeur de rechercher ; les interrogations suivantes affichent le résultat. **Start Firmware Update** n'est disponible que lorsque l'état signalé propose une mise à jour ou qu'un paquet téléchargé est prêt. Avant d'approuver le téléchargement ou de lancer l'installation, cet état est vérifié à nouveau. Selon le firmware, approuver un téléchargement peut aussi déclencher l'installation et redémarrer le routeur, ce qui interrompt l'accès Internet. Cette intégration ne lance automatiquement aucune mise à jour du firmware. Ces commandes utilisent les méthodes UBUS définies par la WebUI du routeur ; les API non prises en charge ne sont pas supposées. L'installation n'a pas été testée en conditions réelles, afin de ne pas perturber la connexion.

Les coordonnées GNSS peuvent correspondre à une position enregistrée plutôt qu'à un fix actuel. Vérifiez **GNSS Fix** et l'attribut `fix_time` avant de les considérer comme actuelles. Les coordonnées ne sont pas incluses dans les journaux de débogage bruts d'interrogation. Le trafic quotidien utilise la limite de jour du routeur, et non une remise à zéro à minuit calculée séparément par Home Assistant. Les échecs facultatifs de lecture du firmware ou du GNSS n'empêchent pas la mise à jour des autres capteurs.

### Limites de données

L'interrogation complète normale lit aussi `get_wwandst_monthlimit` et `get_wwandst_clearday` dans le lot mensuel existant. Les capteurs indiquent si la limite est activée, son type et sa valeur configurée, le pourcentage d'avertissement, le statut de dépassement, la remise à zéro automatique du compteur et le jour de réinitialisation mensuelle (1 à 31). Les limites désactivées conservent leurs valeurs configurées. Les champs manquants ou non pris en charge sont inconnus, et non supposés nuls ou désactivés. Ces capteurs ne modifient jamais les réglages.

**Data Limit Value** conserve la valeur entière du routeur, sans statistique ni conversion supposée en octets ou en Go. Son attribut `value_unit` vaut `s` pour une limite de durée de connexion (telle que définie par le service WebUI) et `router_native` pour une limite de volume ; l'unité de volume n'a pas été vérifiée. Le jour de réinitialisation est un numéro de jour du mois, et non un horodatage.

## Authentification

L'intégration vérifie la connexion au routeur pendant la configuration. Lorsque le routeur confirme qu'il a rejeté le mot de passe enregistré, Home Assistant vous demande le nouveau mot de passe et l'interrogation est suspendue. Les erreurs de connexion et les réponses de connexion ambiguës ne déclenchent pas de réauthentification.

## Prérequis

- Connectivité réseau locale entre Home Assistant et l'IP du routeur

## HTTP et HTTPS

Utilisez l'URL du routeur avec le protocole pris en charge par son firmware. HTTP continue de fonctionner sans interrupteur de consentement supplémentaire. HTTPS est déjà pris en charge, et **Verify TLS certificate** conserve son comportement actuel.

Pour un certificat HTTPS auto-signé, vous pouvez éventuellement saisir son **empreinte SHA-256** lors de la configuration ou dans les options de l'intégration. Vérifiez cette empreinte auprès d'une source fiable et indépendante avant de la saisir. Le champ accepte 64 caractères hexadécimaux, avec des deux-points facultatifs et une casse indifférente.

Une empreinte est prioritaire sur **Verify TLS certificate** et contrôle le certificat exact du serveur au lieu de sa chaîne d'autorités de certification. Elle s'applique à la vérification de connexion, à la réauthentification, à UBUS et à GoForm. Les connexions épinglées ne suivent pas les redirections ; utilisez l'URL HTTPS directe du routeur. Un changement de certificat est refusé tant que l'empreinte n'a pas été vérifiée et mise à jour. Aucune nouvelle tentative non sécurisée ni repli vers HTTP n'est effectué.

Laissez l'empreinte vide pour utiliser le réglage de vérification existant ; la vider rétablit ce réglage. HTTP n'a pas de certificat : supprimez donc toute empreinte lors du passage à HTTP. Les entrées existantes ne nécessitent aucune migration ni modification.

## SMS reçus

Par défaut, le capteur `Latest SMS` affiche l'horodatage du message le plus récent et les métadonnées de la boîte de réception, sans numéros d'expéditeur ni texte de message. Les automatisations existantes qui utilisent `latest_number`, `latest_text`, `recent_messages` ou l'état précédent du capteur peuvent continuer à fonctionner : activez **Restore the SMS preview in the Latest SMS sensor** dans les options de l'intégration pour retrouver l'ancien comportement.

Les nouveaux messages entrants déclenchent `zte_ng_router_sms_received`. L'événement contient `entry_id`, `name`, `id` et `date`. La première lecture réussie de la boîte de réception après le démarrage ou le rechargement établit la référence sans déclencher d'événements. Pour inclure `number` et `text`, activez **Include sender and text in received SMS events**. Cette option est indépendante de l'aperçu du capteur :

```yaml
triggers:
  - trigger: event
    event_type: zte_ng_router_sms_received
actions:
  - action: notify.notify
    data:
      message: "SMS from {{ trigger.event.data.number }}: {{ trigger.event.data.text }}"
```

Les contenus que vous avez choisi d'exposer peuvent être visibles par d'autres utilisateurs de Home Assistant et stockés dans le recorder. Pour exclure les futurs contenus d'événements de la base de données, ajoutez `zte_ng_router_sms_received` aux [types d'événements exclus du recorder](https://www.home-assistant.io/integrations/recorder/#event_types). Désactiver l'une des deux options n'efface pas les données déjà enregistrées.

## Chiffrement SMS

Certains firmwares, notamment le G51F / MC7510 signalé dans [le ticket #8](https://github.com/rosenrot00/ha-zte-ng-router/issues/8), exigent un chiffrement AES-GCM pour les destinataires et le corps des SMS. L'intégration utilise automatiquement les identifiants de firmware et de modèle issus de l'interrogation normale, ainsi que le format SMS réellement renvoyé par le routeur. Les champs AES-GCM ne sont reconnus qu'après un déchiffrement authentifié réussi ; les routeurs existants à champs en clair, comme le G5TC, conservent leur traitement. L'indice de modèle G51F / MC7510 provient du ticket et n'a pas été testé en conditions réelles sur un G51F.

Aucune sélection manuelle du modèle de routeur ou du chiffrement n'est nécessaire. Les installations existantes fonctionnent sans reconfiguration ; les anciennes sélections de modèle enregistrées sont ignorées. Si ni les métadonnées ni les messages de la boîte de réception ne permettent d'identifier le format SMS (par exemple un modèle inconnu avec une boîte vide), l'envoi est bloqué avec un message d'erreur explicite, plutôt que de deviner ou d'envoyer un SMS de test. Les lectures de SMS restent groupées. Les envois échoués ne sont pas réessayés avec un autre mode de chiffrement.

---

## ❤️ Soutenir ce projet

<div align="center">

**Ce fork est maintenu sur mon temps libre ; l'intégration d'origine est l'œuvre de [rosenrot00](https://github.com/rosenrot00/ha-zte-ng-router). Toute contribution volontaire couvre le temps passé et le matériel de test.**

Le parrainage est volontaire et n'achète ni support, ni fonctionnalités, ni délais de réponse. Chaque contribution, même modeste, aide. Merci ! 🙏

</div>

[![Sponsor sur GitHub](https://img.shields.io/badge/%E2%9D%A4%20Sponsor%20sur%20GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Ebenhoeh80)
[![Faire un don via PayPal](https://img.shields.io/badge/%E2%9D%A4%20Faire%20un%20don-PayPal-00457C.svg?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/pool/9p84qTHCFr?sr=wccr)
[![Offrez-moi un café](https://img.shields.io/badge/%E2%98%95%20Offrez--moi%20un%20caf%C3%A9-FFDD00.svg?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/daneben)
