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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/arcol/security/arcol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arcol.io
- group: company
  title: ''
  type: Blog
  url: https://arcol.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://arcol.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.arcol.io
- group: start
  title: ''
  type: Login
  url: https://app.arcol.io
- group: operate
  title: ''
  type: Support
  url: https://help.arcol.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcol.io/privacy-policy
- group: other
  href: https://artifacts.apis.io/arcol/privacy/arcol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcol-privacy-policy.yml
created: '2026-07-17'
description: Arcol is a browser-based, real-time collaborative building design and documentation platform for the architecture, engineering, and construction (AEC) industry, often described as a "Figma for BIM." Founded in 2021 by Paul O'Carroll and based in New York City, Arcol keeps massing, floorplans, metrics, estimating, and construction documentation connected in a single cloud-native workspace so early design decisions stay constructible. It supports multiplayer editing (built on Liveblocks), IFC and Excel import/export, a Rhino integration, and AI-assisted modeling. Arcol is backed by Cowboy Ventures and Craft Ventures. A public plugin API and developer SDK are described on the roadmap but are not yet published, so this profile currently exposes no programmatic API surface.
image: https://framerusercontent.com/assets/HnDaP5FKA9gqHyRoPpGMJzI1Qg.png
layout: provider
modified: '2026-07-18'
name: Arcol
nav: Providers
network: true
overview: 'Arcol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, AEC, Architecture, and BIM.


  Arcol''s developer surface includes engineering blog, pricing, signup flow, support, and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.16
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcol/arcol-2026-07-25T201102.png
security:
- kind: domain-security
  name: Arcol Domain Security
  slug: arcol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arcol
tags:
- Company
- Vertical Software
- AEC
- Architecture
- BIM
- Building Design
- Collaboration
- Construction
- Design Software
website: https://www.arcol.io
---
