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
  href: https://artifacts.apis.io/rocket-internet/security/rocket-internet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocket-internet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rocket-internet.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rocket-internet.com/imprint
- group: other
  href: https://artifacts.apis.io/rocket-internet/privacy/rocket-internet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rocket-internet-privacy-policy.yml
created: '2026-07-17'
description: Rocket Internet SE is a Berlin-based internet company builder and technology investment firm founded by the Samwer brothers. It incubates and scales internet and technology ventures globally and invests through its venture arm, having built and backed more than 200 companies across six continents in e-commerce, marketplaces, fintech, food delivery, and consumer internet. Rocket Internet operates as a holding and operational-support platform rather than a product or API provider, so it exposes no public developer API, SDKs, or documentation surface. This profile was surfaced as a portfolio company of HV Capital and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rocket-internet.png
layout: provider
modified: '2026-07-21'
name: Rocket Internet
nav: Providers
network: true
overview: Rocket Internet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Marketplace, Company Builder, Startup Incubator, and Venture Capital.
random_paper: 6
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.17
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.2
  provenance: null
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
screenshot: https://apis.io/screenshots/rocket-internet/rocket-internet-2026-09-02T154030.png
security:
- kind: domain-security
  name: Rocket Internet Domain Security
  slug: rocket-internet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rocket-internet
tags:
- Company
- Consumer Marketplace
- Company Builder
- Startup Incubator
- Venture Capital
- Technology Investment
- E-Commerce
website: https://www.rocket-internet.com
---
