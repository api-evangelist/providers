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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/those-beyond/security/those-beyond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/those-beyond-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thosebeyond.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thosebeyond.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://medium.com/cauldron-co
- group: other
  href: https://artifacts.apis.io/those-beyond/privacy/those-beyond-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/those-beyond-privacy-policy.yml
created: '2026-07-17'
description: Those Beyond is a fandom entertainment company that merges gaming and community into immersive, location-based and online experiences for fans, gamers, and creators. Built by the Cauldron Co studio and backed by Seedcamp, it runs interactive worlds and events tied to major fandoms (including Invincible- and SCP-branded experiences) alongside a Discord community. Its public surface is a consumer marketing site on Squarespace; as of this enrichment pass it publishes no developer API, SDK, OpenAPI, or /.well-known/ discovery documents.
image: https://static1.squarespace.com/static/639c7fc9b5a46a5bc6789ece/t/63add4a353cb3e267500db35/1672336547699/ThoseBeyond-Social.jpg?format=1500w
layout: provider
modified: '2026-07-21'
name: Those Beyond
nav: Providers
network: true
overview: 'Those Beyond is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Fandom, Community, and Event.


  Those Beyond''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/those-beyond/those-beyond-2026-09-02T163559.png
security:
- kind: domain-security
  name: Those Beyond Domain Security
  slug: those-beyond-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: those-beyond
tags:
- Company
- Gaming
- Fandom
- Community
- Event
- Entertainment
- Immersive Experiences
website: https://www.thosebeyond.io
---
