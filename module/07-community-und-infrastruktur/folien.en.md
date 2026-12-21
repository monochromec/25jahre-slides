---
title: "Community and Infrastructure"
subtitle: "25 Years of Freifunk"
lang: en
---

<!--
Module 07 · Audience: tech, internal (community meetups, WCW, tech conferences) · Duration: approx. 8 minutes
Long version: all slides. Short version: slides with {.kurz}.
Outline: see INHALTE.md, section "Community und Infrastruktur".
Figures: keep them current from the Freifunk API (https://api.freifunk.net). As of 12/2026: freifunk-karte.de counts ~310 communities and ~25,000 nodes.
-->

## Many communities, no headquarters {.kurz}

- Each community is independent: its own name, firmware and rules
- No top-down, no umbrella organization giving instructions
- What connects them are values, protocols and shared resources

::: notes
Approx. 90 seconds.

People from outside often think Freifunk is an organization. It isn't. There is no management and no headquarters handing out routers or issuing policies.

There are hundreds of local groups – Freifunk München, Freifunk Rheinland, Freifunk Nordwest, a dozen villages in eastern Germany – each building networks on its own initiative. They go by different names, use different firmware and hold their own meetups.

Three things connect them: shared values (module 1), shared protocols (module 2), and shared infrastructure and services. The last of these is what this module is about.
:::

## Where the network stands today {.kurz}

- Around **300 communities** in the Freifunk API
- More than **25,000 active nodes**
- Source: freifunk-karte.de / api.freifunk.net, as of late 2026

::: notes
Approx. 60 seconds. Pull fresh figures from the API before every talk.

The figures change constantly – nodes go offline, communities are added. Rather than quoting an old number, take a quick look at https://api.freifunk.net or https://www.freifunk-karte.de and keep this up to date.

What matters is the order of magnitude: thousands of routers, hundreds of groups, without anyone having ordered it. That is the result of 25 years of decentralized work.
:::

## Shared resources

- **Förderverein Freie Netzwerke e. V.** (since 2003): legal representation, donations, press
- **Freifunk Rheinland e. V.** and other regional associations
- Shared infrastructure: servers, upstream, knowledge

::: notes
Approx. 90 seconds.

Even though there is no headquarters, there are associations that take on work individual communities can't manage alone.

The Förderverein Freie Netzwerke e. V. was founded in 2003, shortly after freifunk.net started. It represents Freifunk politically and legally, accepts donations and is the point of contact for press and authorities.

Freifunk Rheinland e. V. is an example of regional cooperation: several communities sharing servers, backbone and know-how.

This structure is typical of Freifunk: no top-down, but communities joining forces voluntarily to achieve together what they couldn't alone.
:::

## The Freifunk API

- A common JSON format for community data
- Each community describes itself: location, contact, firmware, node count
- Built on top of it: map, feeds, calendar, firmware wizard

::: notes
Approx. 2 minutes. This is the central technical slide for a tech audience.

The idea is simple: if there is no headquarters, you still need a way to know who is out there. The Freifunk API is an open format in which each community maintains a file about itself: name, location, contact, website, firmware used, routing protocol, number of nodes.

These files are collected at api.freifunk.net. From them you build tools that then work for all communities: freifunk-karte.de, which shows all nodes on a map; aggregated news feeds and calendars; automatic firmware update servers.

The nice thing is that it is a "do-ocracy" approach. Nobody ordered everyone to maintain this file. But because the benefit is so obvious, almost everyone does. The format has also been adopted internationally, for free networks in other countries.
:::

## Services that communities share

- Map: freifunk-karte.de
- Firmware: update servers, image wizard, firmware assistants
- Monitoring: node count, uptime, metrics per community
- News and calendar via API feeds

::: notes
Approx. 90 seconds.

It is worth looking concretely at what is built on the API:

Map: freifunk-karte.de shows all nodes listed with geodata in the API files – one of the most useful overviews we have.

Firmware: communities run update servers, so routers get new firmware versions automatically without anyone lifting a finger. The image wizard builds the right firmware for your router from a form.

Monitoring: each community can monitor its nodes and read in the data from the API.

A small community could hardly build all this alone. Because the format is open, everyone benefits.
:::

## Meeting and exchanging ideas

- **Wireless Community Weekend** at c-base in Berlin, every year
- **Chaos Communication Congress and Camps**: giving talks, talking face to face, building infrastructure
- Community meetups all over the country, mostly regular

::: notes
Approx. 90 seconds.

The network lives on people who meet.

The Wireless Community Weekend has been held at c-base in Berlin for years – where it all began in 2002 with the weekly meetings at the hackerspace. For a weekend, people from all over Europe come together, swap hardware, build improvised antennas and argue about routing protocols.

At the Chaos Communication Congress and the Camps there are Freifunk talks and workshops. It is also where international communities get to know each other – from Funkfeuer in Vienna to free networks in Greece, Spain or Germany.

And then there are the local meetups: usually monthly, usually in a back room, often with a crate of Mate. That is where new people start.
:::

## Connecting with international networks

- The Freifunk API format is used in other countries too
- Conferences such as **Battle of the Mesh** connect communities across Europe
- Google Summer of Code has funded Freifunk projects

::: notes
Approx. 60 seconds.

Freifunk is a German term, but the idea is international. Free networks in other countries are adopting the API format. "Battle of the Mesh" brings mesh communities from all over Europe together to compare routing protocols in a real-world environment – a tech meeting and a community meeting in one.

And through programs such as Google Summer of Code, Freifunk projects have repeatedly been developed with paid support. This shows that the work is respected open-source work, not a fringe hobby.
:::

## How to get started {.kurz}

- Look for your local community: community.freifunk.net
- No community there? Create an API file and get going
- Set up the first routers, arrange meetups

::: notes
Approx. 60 seconds. Transition to module 05.

For tech people the way in is easy: find the local community, go to a meetup, start joining in. If there is no community yet, the API file is the first step – it makes the community visible and connects it with the rest.

That closes the circle: module 05 explains what getting started looks like in practice.
:::
