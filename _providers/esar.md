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
  type: Blog
  url: https://www.esarcar.com/ar/blogs/
- group: auth
  href: https://artifacts.apis.io/esar/security/esar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esarcar.com
- group: operate
  title: ''
  type: Support
  url: mailto:support@esarcar.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ESARCAR
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/esarcar/
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/esar-car-rental/id6755410743
created: '2026-07-17'
description: Esar (ايسار) is a Saudi Arabia and UAE based car rental marketplace that connects vehicle owners with renters through a mobile app, offering luxury, sports, family, and 4x4 vehicles across Riyadh, Jeddah, Mecca, and Dubai. The platform lets car owners list vehicles to earn recurring returns while giving travelers on-demand access to a curated fleet at competitive daily rates. Headquartered in Jeddah, Esar is an early-stage startup backed by 500 Global and the Taqadam accelerator. This API Evangelist profile tracks the company as a portfolio lead; no public developer API surface has been found to date.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/esar.png
layout: provider
modified: '2026-10-06'
name: Esar
nav: Providers
network: true
overview: 'Esar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Car Rental, Mobility, Marketplace, and Transportation.


  Esar''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/esar/esar-2026-07-25T213623.png
security:
- kind: domain-security
  name: Esar Domain Security
  slug: esar-domain-security
  summary_line: TLSv1.3 · HSTS
slug: esar
tags:
- Company
- Car Rental
- Mobility
- Marketplace
- Transportation
- Saudi Arabia
- Travel
website: https://esarcar.com
---
