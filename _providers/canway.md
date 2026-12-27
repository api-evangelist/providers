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
- group: other
  href: https://artifacts.apis.io/canway/hosts/canway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canway-hosts.yml
- group: other
  href: https://artifacts.apis.io/canway/vendors/canway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/canway-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canway.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canway.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/canway/security/canway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canway.com
- group: commercial
  href: https://artifacts.apis.io/canway/terms/canway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canway/privacy/canway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canway-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/canway/data-license/canway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/canway-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.canway.com
  - status: 403
    url: https://equityzen.com/company/canway
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Canway Holdings Ltd. is a Swiss holding company operating in the European cannabis industry. It acquires, invests in, and manages cannabis businesses across the value chain, including cultivation, processing, distribution, and retail. The group includes brands such as Green Passion, CannaBroker, and Dolocan, offering premium CBD products and innovative wellness solutions. Its mission is sustainable growth, regulatory compliance, and delivering high‑quality cannabis experiences worldwide.
layout: provider
modified: '2026-10-06'
name: Canway
nav: Providers
network: true
overview: Canway is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cannabis, Holding, Swiss, and Healthcare.
random_paper: 3
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canway/canway-2026-11-03T123149.png
security:
- kind: domain-security
  name: Canway Domain Security
  slug: canway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: canway
tags:
- Company
- Cannabis
- Holding
- Swiss
- Healthcare
website: https://www.canway.com
---
