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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Hazelight's online store providing product and order data.
  name: Hazelight Store API
  slug: hazelight-store-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hazelight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hazelight/llms/hazelight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hazelight-llms.txt
- group: agent
  href: https://artifacts.apis.io/hazelight/well-known/hazelight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hazelight-well-known.yml
- group: other
  href: https://artifacts.apis.io/hazelight/hosts/hazelight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hazelight-hosts.yml
- group: other
  href: https://artifacts.apis.io/hazelight/vendors/hazelight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hazelight-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hazelight.se/press
- group: auth
  href: https://artifacts.apis.io/hazelight/security/hazelight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hazelight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hazelight.se/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hazelight.se/privacy-policy
- group: other
  href: https://artifacts.apis.io/hazelight/privacy/hazelight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hazelight-privacy-policy.yml
created: '2026-10-14'
description: Hazelight is a Swedish video game development studio founded in 2014, known for creating cooperative multiplayer games that emphasize narrative and emotional storytelling. Their flagship titles include "A Way Out" and "It Takes Two," both of which have received critical acclaim for innovative gameplay mechanics and award-winning design. Hazelight focuses on delivering high-quality, story-driven experiences that bring players together, fostering collaboration and shared adventure across platforms.
image: https://hazelight.se/__og-image__/image/og.png
layout: provider
modified: '2026-10-14'
name: Hazelight
nav: Providers
network: true
overview: Hazelight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, Cooperative, and Sweden.
random_paper: 0
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 10.1
  provenance:
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/hazelight/hazelight-2026-11-03T133250.png
security:
- kind: domain-security
  name: Hazelight Domain Security
  slug: hazelight-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hazelight
tags:
- Company
- Gaming
- Video Games
- Cooperative
- Sweden
- Studio
website: https://hazelight.se/
---
