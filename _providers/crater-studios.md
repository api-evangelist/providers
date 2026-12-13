---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/crater-studios/security/crater-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crater-studios-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/crater-studios/llms/crater-studios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crater-studios-llms.txt
- group: company
  title: ''
  type: Website
  url: https://craterstudios.ai
- group: company
  title: ''
  type: Website
  url: https://www.craterstudiosgames.com
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/dwarven-realms-769933876901969931
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@craterstudios_official
- group: other
  title: ''
  type: Twitch
  url: https://www.twitch.tv/craterrman
created: '2026-07-17'
description: Crater Studios is an AI-native game studio that builds core AI systems for game design, decision making, and live operations, trained on real player behavior in production environments. The company uses its own live game launches as production laboratories, shipping titles such as Dwarven Realms, Gravebound, and Doomspire on Steam while building agentic tooling around them - a GDD Maker that turns raw concepts into production-ready game design documents, a conversational decision engine wired to live telemetry, automated playtesting agents, content moderation, and localization. Crater publishes a set of playable browser prototypes on craterstudios.ai subdomains as proof that its design agents can produce working core loops. Surfaced as an a16z portfolio company. As of this enrichment pass Crater Studios publishes no public API, developer portal, documentation, SDKs, or machine-readable specification - its AI systems are internal platform infrastructure rather than a developer
  product.
image: https://craterstudios.ai/og-image.png
layout: provider
modified: '2026-07-20'
name: Crater Studios
nav: Providers
network: true
overview: 'Crater Studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Games, Game Development, and Artificial Intelligence.


  Crater Studios'' developer surface includes YouTube channel and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.22
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crater-studios/crater-studios-2026-07-25T210647.png
security:
- kind: domain-security
  name: Crater Studios Domain Security
  slug: crater-studios-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crater-studios
tags:
- Company
- Gaming
- Games
- Game Development
- Artificial Intelligence
- AI Agents
- Live Operations
website: https://craterstudios.ai
---
