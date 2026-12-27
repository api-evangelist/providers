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
  href: https://artifacts.apis.io/bharat-matrimony/security/bharat-matrimony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bharat-matrimony-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bharatmatrimony.in/
created: '2026-07-17'
description: 'Bharat Matrimony is one of India''s largest online matrimonial and matchmaking services and a flagship brand of Matrimony.com Ltd, a publicly listed Indian consumer-internet company. It helps prospective brides and grooms find life partners through profile creation, community- and region-specific matrimony sites, search and matching, messaging, and premium assisted-matchmaking and wedding services. Added to the API Evangelist network via VC-portfolio discovery (Bessemer Venture Partners, Canaan Partners); no public developer API program or OpenAPI surface was found at the time of enrichment. Sector: consumer.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bharat-matrimony.png
layout: provider
modified: '2026-07-18'
name: Bharat Matrimony
nav: Providers
network: true
overview: Bharat Matrimony is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Matrimony, Matchmaking, and Dating.
random_paper: 23
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.22
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bharat-matrimony/bharat-matrimony-2026-07-25T202852.png
security:
- kind: domain-security
  name: Bharat Matrimony Domain Security
  slug: bharat-matrimony-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bharat-matrimony
tags:
- Company
- Consumer
- Matrimony
- Matchmaking
- Dating
- Relationships
- India
website: https://www.bharatmatrimony.in/
---
