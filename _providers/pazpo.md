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
  href: https://artifacts.apis.io/pazpo/security/pazpo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pazpo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pazpo.id
created: '2026-07-17'
description: 'Pazpo was an Indonesian property-technology (proptech) marketplace that billed itself as the country''s first property search engine ("Mesin Pencari Properti Pertama di Indonesia"), letting users buy, sell, and rent homes, shophouses (ruko), apartments, warehouses, offices, and land across Jakarta, Tangerang, and the wider Indonesian market via web and a companion mobile app. It was surfaced as a portfolio company of 500 Global (500 Startups) and added to the API Evangelist network as a lead for the enrichment pipeline. The enrichment pass found the company defunct: the pazpo.id domain no longer resolves (DNS lookup fails), and by 2024 the lapsed domain had been taken over by an unrelated Indonesian online-gambling ("togel") site. No live website, developer portal, API, SDK, or documentation surface exists to harvest; historical detail here is reconstructed from Internet Archive captures (2015-2017).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pazpo.png
layout: provider
modified: '2026-07-20'
name: Pazpo
nav: Providers
network: true
overview: Pazpo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property, PropTech, and Marketplace.
random_paper: 34
score:
  band: minimal
  composite: 0.0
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pazpo/pazpo-2026-10-11T112420.png
security:
- kind: domain-security
  name: Pazpo Domain Security
  slug: pazpo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pazpo
tags:
- Company
- Real Estate
- Property
- PropTech
- Marketplace
- Indonesia
- Defunct
website: https://pazpo.id
---
