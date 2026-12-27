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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/wildlife-studios/security/wildlife-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wildlife-studios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wildlifestudios.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wildlifestudios.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wildlifestudios.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://newsroom.wildlifestudios.com/
created: '2026-07-17'
description: 'Wildlife Studios is one of the world''s largest mobile game developers and publishers, founded in Brazil in 2011. It builds and operates free-to-play games played globally, with more than 4.7 billion downloads across a portfolio of over 60 titles including Zooba, Sniper 3D, Tennis Clash, War Machines, and Sky Warriors, and runs a publishing division for third-party studios. Wildlife is a consumer gaming company: its public surface is player-facing games and corporate/careers content, not a developer platform. As of this enrichment pass it publishes no public developer portal, API documentation, OpenAPI/AsyncAPI specification, SDKs, or MCP server. Surfaced as a portfolio company of bessemer-venture-partners and tracked in the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wildlife-studios.png
layout: provider
modified: '2026-07-21'
name: Wildlife Studios
nav: Providers
network: true
overview: 'Wildlife Studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Mobile Games, and Games.


  Wildlife Studios'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wildlife-studios/wildlife-studios-2026-09-02T170746.png
security:
- kind: domain-security
  name: Wildlife Studios Domain Security
  slug: wildlife-studios-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: wildlife-studios
tags:
- Company
- Consumer
- Gaming
- Mobile Games
- Games
- Entertainment
- Game Publishing
website: https://www.wildlifestudios.com/
---
