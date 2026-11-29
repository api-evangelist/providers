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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: A web-based archive of legal live audio recordings of the improvisational rock band Phish
  name: Phishin
  slug: phishin
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://phish.in/feeds/rss
- group: other
  href: https://artifacts.apis.io/phishin/a2a/phishin-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/phishin-a2a.yml
- group: auth
  href: https://artifacts.apis.io/phishin/security/phishin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phishin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phish.in/api-docs
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: A web-based archive of legal live audio recordings of the improvisational rock band Phish
layout: provider
mcp_servers:
- description: Remote MCP server at phish.in over HTTP; 16 tools listed.
  name: Phishin MCP Server
  slug: phishin
modified: '2026-10-06'
name: Phishin
nav: Providers
network: true
overview: Phishin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Public APIs, and A2A.
random_paper: 1
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 46.7
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phishin/phishin-2026-06-20T191641.png
security:
- kind: domain-security
  name: Phishin Domain Security
  slug: phishin-domain-security
  summary_line: TLSv1.3 · HSTS
slug: phishin
tags:
- Music
- Public APIs
- A2A
website: https://phish.in/api-docs
---
