# ePitch — Product Vision

## Purpose

ePitch is an eFootball community and competitive platform designed to bring players together around the game.

It should help a player establish a recognisable identity, find and engage with other players, share football experiences, and participate in organised competition. The goal is to connect the social side of eFootball with meaningful competitive experiences in one coherent platform.

## Target users

- **Casual players** who want to share experiences, discuss the game, and meet other players.
- **Competitive players** who want organised matches, tournaments, visible results, and a record of their progress.
- **Tournament organisers and community administrators** who need practical ways to create competitions, coordinate participants, and manage results.
- **eFootball communities and squads** that want a shared place to organise, discuss tactics, and showcase their activity.

The platform should be useful to new players as well as experienced competitors. It should not assume that every member is a high-ranked or tournament-focused player.

## Product pillars

### 1. Player identity

Give each player a profile that can represent their presence in the eFootball community.

Possible profile information includes a username, avatar, short biography, eFootball ID, preferred platform, and verified activity or achievements. Players should be able to manage their own profile and discover other members.

### 2. Community

Make it easy for players to share and discuss the parts of eFootball they care about.

This pillar can include posts, comments, reactions, player connections, squad and tactical discussions, and shared highlights. Community features should encourage useful interaction rather than engagement for its own sake.

### 3. Competition

Provide a structured path from joining a competition to completing it.

The intended tournament experience includes discovery, registration, participant management, fixtures, score reporting, result confirmation, and clear tournament progression. Competitive records and rankings should be based on reliable match data, not invented or unverified statistics.

### 4. Football tools

Offer practical tools that make the platform useful between matches.

Potential tools include a tactical formation builder, squad sharing, tactical discussion spaces, and match or player analysis. These should solve real player needs and should be prioritised according to usefulness and development effort.

## Product principles

1. **Player-first:** Build around the needs of eFootball players, not around a collection of impressive-looking screens.
2. **Trustworthy competition:** Make match results, rankings, and achievements traceable to credible records. Clearly distinguish reported, confirmed, and disputed results.
3. **Real functionality over mock presentation:** A visible control should do what it promises. Use honest empty states when there is no real data.
4. **Community with purpose:** Support respectful, relevant football discussion and sharing.
5. **Accessible and responsive:** Keep the experience usable on desktop and mobile, including modest devices and slower connections.
6. **Incremental delivery:** Complete and test a small working capability before expanding its scope.
7. **Maintainable foundations:** Prefer a coherent application architecture and avoid duplicating the product across competing frontends.
8. **Privacy and safety:** Collect only information needed for the service and provide appropriate controls for accounts, content, and interactions.

## What ePitch is not

- It is not intended to be a generic social network with football branding.
- It should not present mock statistics or simulated activity as real player records.
- It is not defined by matchmaking. Player matchmaking or quick-match discovery may be explored later, but it is an optional capability rather than a confirmed core requirement.
- It should not add complex real-time or streaming systems before there is a clear user need.

## Product direction

The recommended order is to establish reliable accounts and player identity first, then build community and tournament workflows on top of that foundation. Rankings, advanced tools, and real-time experiences should follow once the underlying data and core user journeys are dependable.

See [the development roadmap](ROADMAP.md) for phases, milestones, and completion criteria.
