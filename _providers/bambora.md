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
api_count: 1
apis:
- description: Payment APIs for merchants to accept payments, manage transactions, and access financial data.
  name: Bambora API
  slug: bambora-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bambora/hosts/bambora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bambora-hosts.yml
- group: other
  href: https://artifacts.apis.io/bambora/vendors/bambora-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bambora-vendors.yml
- group: build
  href: https://artifacts.apis.io/bambora/packages/bambora-packages.yml
  title: ''
  type: SDKs
  url: packages/bambora-packages.yml
- group: build
  href: https://artifacts.apis.io/bambora/packages/bambora-packages.yml
  title: ''
  type: Packages
  url: packages/bambora-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worldline.com/sv-se/compliancy/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worldline.com/sv-se/compliancy/privacy
- group: start
  title: ''
  type: Login
  url: https://worldline.com/sv-se/home/top-navigation/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bambora
- group: auth
  href: https://artifacts.apis.io/bambora/security/bambora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bambora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bambora.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bambora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bambora.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bambora.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.bambora.com/contact
- group: other
  href: https://artifacts.apis.io/bambora/privacy/bambora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bambora-privacy-policy.yml
coverage:
  checked: '2026-10-15'
  detail: Developer portal returns HTML for typical OpenAPI URLs, providing no machine‑readable contract.
  evidence:
  - status: 200
    url: https://developer.bambora.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Bambora, now part of Worldline, provides payment solutions for businesses, including card acquiring, online checkout, invoicing, and open banking services. The company offers a unified platform for merchants to accept payments across channels, manage transactions, and access financial data APIs. With a focus on security and compliance, Bambora serves retailers, e‑commerce, and enterprises in Europe and beyond.
layout: provider
modified: '2026-10-15'
name: Bambora
nav: Providers
network: true
overview: 'Bambora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, and Europe.


  Bambora''s developer surface includes documentation, API reference, support, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 11.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bambora/bambora-2026-11-03T121524.png
security:
- kind: domain-security
  name: Bambora Domain Security
  slug: bambora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bambora
tags:
- Company
- Payments
- Fintech
- Europe
website: https://bambora.com/
---
