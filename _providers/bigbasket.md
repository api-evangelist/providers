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
  href: https://artifacts.apis.io/bigbasket/security/bigbasket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigbasket-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigbasket.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BigBasket
- group: build
  href: https://artifacts.apis.io/bigbasket/packages/bigbasket-packages.yml
  title: ''
  type: Packages
  url: packages/bigbasket-packages.yml
created: '2026-07-17'
description: 'bigbasket is India''s largest online grocery and daily-essentials retailer, now part of the Tata Group, delivering fresh produce, packaged foods, household, and personal-care products across Indian cities via web and mobile apps (bigbasket, bbnow, and bbdaily subscription delivery). Surfaced as a Bessemer Venture Partners portfolio company and added to the API Evangelist network. bigbasket operates as a consumer app rather than an API platform: it publishes no public developer portal, API documentation, or client SDKs. Its only first-party public developer surface is the github.com/BigBasket organization and the open-source @bb-tech react-admin UI component libraries on npm.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bigbasket.png
layout: provider
modified: '2026-07-18'
name: bigbasket
nav: Providers
network: true
overview: bigbasket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Grocery, and Retail.
random_paper: 20
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.67
  coverage:
    artifact_dirs: 6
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bigbasket/bigbasket-2026-07-25T202926.png
security:
- kind: domain-security
  name: bigbasket Domain Security
  slug: bigbasket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bigbasket
tags:
- Company
- Consumer
- E-Commerce
- Grocery
- Retail
- Online Grocery
- India
website: https://www.bigbasket.com/
---
