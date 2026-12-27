---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/bindbridge/security/bindbridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bindbridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bindbridge.com
- group: company
  title: ''
  type: Blog
  url: https://bindbridge.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bindbridge.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bindbridge
- group: other
  href: https://artifacts.apis.io/bindbridge/privacy/bindbridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bindbridge-privacy-policy.yml
created: '2026-07-17'
description: Bindbridge is an AI-driven molecular discovery company founded in 2025 and based in Cambridge, UK, developing next-generation crop protection through targeted protein degradation. Its BRIDGE platform uses AI to discover and design molecular glues and targeted protein degraders with novel modes of action against weeds and crop diseases, combining AI candidate generation, computational docking, molecular dynamics simulation, and free-energy binding calculations to accelerate agricultural R&D across herbicides, insecticides, and fungicides. The company raised $3.8M to help reduce billion-dollar crop losses and is backed by Speedinvest. Added to the API Evangelist network as a portfolio-lead company profile; it publishes no public API or developer surface as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bindbridge.png
layout: provider
modified: '2026-07-18'
name: Bindbridge
nav: Providers
network: true
overview: 'Bindbridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Biotechnology, Artificial Intelligence, and Molecular Discovery.


  Bindbridge''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.19
  coverage:
    artifact_dirs: 5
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bindbridge/bindbridge-2026-07-25T203002.png
security:
- kind: domain-security
  name: Bindbridge Domain Security
  slug: bindbridge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bindbridge
tags:
- Company
- Agriculture
- Biotechnology
- Artificial Intelligence
- Molecular Discovery
- Crop Protection
- Drug Discovery
website: https://bindbridge.com
---
