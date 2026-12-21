---
title: "Technology Today"
subtitle: "25 Years of Freifunk"
lang: en
---

<!--
Module 04 · Audience: tech · Duration: approx. 11 minutes
Short version: slides with {.kurz} (approx. 4 minutes).
Facts as of: December 2026 (Gluon 2026.1). Check version numbers before the talk.
Deliberately only what applies to many communities. Where communities differ, the slide says so.
Prerequisite: module 02 "How it works" (mesh, backbone) is known.
-->

## What's inside the router today {.kurz}

- **OpenWrt** as the base, Freifunk software on top
- **Gluon**: the firmware framework of most German communities
- There are other approaches too, e.g. Berlin with the **Falter firmware** on vanilla OpenWrt
- Each community builds its own images with its own configuration

::: notes
Approx. 75 seconds.

The router in the window is an ordinary consumer router, just with different firmware. The base is almost everywhere OpenWrt, a Linux for routers.

Gluon is a framework that communities use to build preconfigured images for public mesh networks from OpenWrt. Gluon is not a finished firmware. So each community ships its own image with its own settings, domains and servers.

There are other approaches too: Freifunk Berlin, for example, builds "Falter" on almost unmodified OpenWrt with its own package feed.

Feel free to add for a tech audience: this is one reason why "the Freifunk technology" can't be described in a single sentence. The next slides show the patterns that recur.
:::

## And it keeps moving

- **Gluon 2026.1**: OpenWrt 25.12, Linux 6.12, batman-adv 2025.4
- OpenWrt 25.12 uses **apk** instead of opkg
- Tunneldigger support was removed in Gluon 2025.1
- New hardware is added continuously, old devices drop out

::: notes
Approx. 60 seconds. For a tech audience only, otherwise leave it out.

As of December 2026: Gluon 2026.1 is based on the OpenWrt 25.12 branch and uses Linux 6.12 and batman-adv 2025.4. Updates are only supported from version 2023.2 onwards. So communities have to keep up regularly.

A detail administrators will notice: OpenWrt 25.12 switched package managers, from opkg to apk. The corresponding section in a community's Gluon configuration therefore now has a different name.

Tunneldigger, an L2TP-based mesh VPN, was dropped in Gluon 2025.1. More on that shortly.

Tip: check the numbers against gluon.readthedocs.io before the talk; a lot changes here every year.
:::

## Mesh on layer 2: one big virtual switch {.kurz}

- **batman-adv** connects routers as if they were all on the same switch
- One shared network, devices move from router to router without interruption
- Wi-Fi mesh mostly via **802.11s**
- Large networks are split into several **domains**

::: notes
Approx. 90 seconds. This is the standard pattern of many Gluon communities.

B.A.T.M.A.N. advanced works at layer 2, i.e. below IP. From the end devices' point of view the network looks like one single huge switch. This has a big advantage: roaming "just works", a phone can move between two routers on the same IP network.

The price: in a layer-2 network, broadcasts and multicasts end up everywhere. That can't be scaled up indefinitely. So larger communities split their area into domains, each with its own gateways and address ranges. Newer batman-adv versions also help distribute multicast more selectively instead of flooding everything.

The Wi-Fi mesh itself mostly runs on the 802.11s standard today. The older ad-hoc links (IBSS) are increasingly disappearing, and some communities have already switched them off.
:::

## Mesh on layer 3: routing instead of bridging

- Each area gets its own IP network
- **Routing daemons** such as Babel or OLSR distribute the routes
- The network scales better, but roaming takes more effort
- Example: the Berlin backbone with **babeld**

::: notes
Approx. 75 seconds.

The alternative to the big bridge is classic routing. Each area has its own subnet, and routing daemons distribute which network is reachable where. Babel is a distance-vector protocol (RFC 6126), OLSR a link-state one. The actual forwarding is done by the Linux kernel; the daemon only exchanges the information.

The advantages: it scales better, and there is no huge broadcast domain. The drawback: subnets have to be allocated, and roaming for end devices is no longer automatic.

In Berlin the backbone is organized like this: each site is its own layer-2 domain, and the sites are connected to each other by layer-3 routing with babeld. Other communities use Babel in their backbone too.

Important for context: neither is "right" and the other "wrong". Communities have chosen according to size, terrain and history.
:::

## Mesh VPN: connecting islands, bundling traffic

- Islands of routers are joined into one network over the internet
- The routers set up encrypted tunnels to the community's **gateways**
- Today mostly **WireGuard**, often still **fastd**
- A "peer selector" spreads the routers across the available gateways

::: notes
Approx. 90 seconds. This is the slide that best explains why Freifunk networks look the way they do.

Not every router can see another one by radio. A mesh VPN therefore connects local meshes over the internet. Each router sets up a tunnel to a community gateway. Gluon supports two methods for this: fastd, a lean userspace daemon, and WireGuard, an in-kernel tunnel with high throughput. With WireGuard, VXLAN carries batman-adv's layer-2 traffic.

One peculiarity: WireGuard only knows fixed peers. Gluon solves this with a peer selector. Each router picks a gateway at random, tries the connection and moves on to the next one if it fails. This spreads the load, and a failed gateway blocks nobody.

A side effect: in most communities, users' internet traffic leaves the network via the gateways and not via the connection of the person who set up the router. Historically this was an important reason while Störerhaftung still applied (more in module 06). In many communities it still works this way today.

Optional for a tech audience: for the switch-over, Gluon ships a key derivation tool (gluon-mesh-vpn-key-translate). The matching WireGuard key is derived from an existing fastd key, and nobody has to enter a new one.
:::

## Backbone: connecting sites by directional radio

- Sites on roofs and towers, connected by **directional radio links**
- Nodes running OpenWrt and open-source routing
- Configuration is managed centrally, e.g. with **Ansible**
- If something fails, the data finds another way

::: notes
Approx. 75 seconds. A photo of a real site from your own community fits here.

The backbone is the motorway of the network. Rooftop sites and towers are connected over kilometers by directional radio. Berlin has been building its backbone on directional radio for years, and the nodes there are configured with Ansible from a Git repository.

The key principle is redundancy: if every site is connected to at least two others, one failure doesn't take down the whole network. It is the same idea as the mesh on a small scale.

It is also a community achievement: sites have to be found, negotiated, installed and maintained. Technology is only part of the work.
:::

## Uplinks and peering: Freifunk on the internet {.kurz}

- Gateways pass traffic on to the global internet
- Some communities run their own autonomous system with **BGP**
- The **ICVPN** connects communities with each other
- Several uplinks reduce dependence on a single provider

::: notes
Approx. 75 seconds.

The traffic has to get onto the internet somewhere. This happens at the gateways, and they need uplinks, i.e. connections to network operators or data centers.

Some communities and associations go all the way: they run their own backbone with their own autonomous system and speak BGP with their upstreams and peering partners. That is what small internet providers do too, only here it is non-profit.

There is also the ICVPN, a VPN between communities over which they exchange routes via BGP. This lets Freifunk networks reach each other directly, without going over the public internet.

To put this in context for the audience: whether a community does this itself or "rides along" with a larger association varies. It is a good example of the communities' independence (see module 07).
:::

## Around it all: updates, maps, data

- **Autoupdater**: routers fetch signed firmware updates themselves
- **Maps** (e.g. Meshviewer) show nodes and links
- The **Freifunk API** collects community metadata for the map and apps
- Wiki, forums and chat: documentation and help from people for people

::: notes
Approx. 60 seconds.

Technology doesn't work without operations. Thousands of routers can't be updated by hand. So Gluon comes with an autoupdater that fetches updates from the community's mirror servers, and Berlin has a similar mechanism for Falter.

Maps and statistics show what is going on in the network and help with troubleshooting. The Freifunk API collects standardized metadata from the communities. The shared map and other applications are built from it (more in module 07).

And what can't be automated, the community solves: wiki articles, forums, chats, meetups. Anyone wanting to get into the technical side will find most answers there.
:::

## There is no single Freifunk technology

- **Firmware**: Gluon images or vanilla OpenWrt with a package feed
- **Mesh**: layer 2 with batman-adv or layer 3 with routing daemons
- **Connectivity**: mesh VPN to gateways or a backbone between sites
- Usually a **mix** of several patterns

::: notes
Approx. 60 seconds. A good slide for questions.

These are not opposites but different emphases. Many communities mix them: a layer-2 mesh in the neighborhood, a layer-3 backbone in between, a VPN for remote routers.

The differences also show Freifunk's strength: each community decides for itself what suits it. So anyone who wants to join should first ask the local community which firmware and which devices it supports (see module 05).
:::
