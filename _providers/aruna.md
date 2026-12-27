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
- group: company
  title: ''
  type: Website
  url: https://aruna.id
- group: company
  title: ''
  type: About
  url: https://aruna.id/about-aruna/
- group: company
  title: ''
  type: Blog
  url: https://aruna.id/news/
- group: operate
  title: ''
  type: Support
  url: https://aruna.id/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aruna.id/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/aruna/security/aruna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aruna-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aruna/llms/aruna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aruna-llms.txt
- group: other
  href: https://artifacts.apis.io/aruna/privacy/aruna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aruna-privacy-policy.yml
created: '2026-07-17'
description: Aruna is Indonesia's largest integrated fisheries commerce platform, on a mission to make the sea a better livelihood for all by building a fair and sustainable fisheries ecosystem. Aruna connects more than 40,000 small-scale fishermen to domestic and global markets using technology, a network of processing partners, and 177+ distribution hubs (Aruna Hubs) across the Indonesian archipelago, trading 23+ seafood commodity types into 31+ countries. The company pairs commerce with sustainability work, including fisherman education, fish-population tracking, and coastal-community empowerment. Aruna is a portfolio company of Prosus Ventures and was added to the API Evangelist network as a company lead; it publishes no public API, developer portal, or machine-readable API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aruna.png
layout: provider
modified: '2026-07-18'
name: Aruna
nav: Providers
network: true
overview: 'Aruna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Fisheries, Seafood, and Supply Chain.


  Aruna''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 8.1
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
screenshot: https://apis.io/screenshots/aruna/aruna-2026-07-25T201349.png
security:
- kind: domain-security
  name: Aruna Domain Security
  slug: aruna-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aruna
tags:
- Company
- Marketplace
- Fisheries
- Seafood
- Supply Chain
- E-Commerce
- Indonesia
- Sustainability
website: https://aruna.id
---
