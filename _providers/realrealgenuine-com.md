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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Real Real Genuine platform
  name: Real Real Genuine API
  slug: real-real-genuine-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/realrealgenuine-com/a2a/realrealgenuine-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/realrealgenuine-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/realrealgenuine-com/well-known/realrealgenuine-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realrealgenuine-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/realrealgenuine-com/hosts/realrealgenuine-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realrealgenuine-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/realrealgenuine-com/security/realrealgenuine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realrealgenuine-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realrealgenuine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://realrealgenuine.com/rrg
- group: docs
  title: ''
  type: APIReference
  url: https://realrealgenuine.com/api/rrg/catalogue
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realrealgenuine.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realrealgenuine.com/privacy
coverage:
  detail: Provider docs are served as a JavaScript‑rendered site, preventing machine‑readable discovery of an OpenAPI spec.
  evidence:
  - status: 200
    url: https://realrealgenuine.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Real Real Genuine is a fashion-first marketplace on the VIA network, offering a curated commerce platform for personal shoppers, brands, and curators. It provides an agent‑ready environment with NFT product listings, brand details, and open design briefs, enabling seamless integration and innovative shopping experiences across the network.
layout: provider
modified: '2026-11-22'
name: Real Real Genuine
nav: Providers
network: true
overview: 'Real Real Genuine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Fashion, A‑commerce, Personal Shopper, and Brands.


  Real Real Genuine''s developer surface includes documentation, API reference, and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Real Real Genuine Domain Security
  slug: realrealgenuine-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: realrealgenuine-com
tags:
- Marketplace
- Fashion
- A‑commerce
- Personal Shopper
- Brands
- Retailers
- Agentic Commerce
website: https://realrealgenuine.com/
---
