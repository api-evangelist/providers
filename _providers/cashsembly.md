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
- description: Cashsembly provides a set of financial calculator endpoints accessible via a public API.
  name: Cashsembly API
  slug: cashsembly-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cashsembly/hosts/cashsembly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cashsembly-hosts.yml
- group: other
  href: https://artifacts.apis.io/cashsembly/vendors/cashsembly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cashsembly-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cashsembly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cashsembly.com/privacy
- group: auth
  href: https://artifacts.apis.io/cashsembly/security/cashsembly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashsembly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cashsembly.com/
- group: commercial
  href: https://artifacts.apis.io/cashsembly/terms/cashsembly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cashsembly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cashsembly/privacy/cashsembly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cashsembly-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cashsembly/data-license/cashsembly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cashsembly-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: OpenAPI spec endpoints on api.cashsembly.com return 404, and no documentation host is listed.
  evidence:
  - status: 404
    url: https://api.cashsembly.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: Cashsembly provides free financial calculators for both Canada and the United States, covering a wide range of personal finance topics such as income tax, capital gains, GST/HST, mortgage calculations, retirement planning, and more. Users can access tools for budgeting, net worth tracking, loan payments, and investment projections, all without needing to register. The platform aims to simplify complex financial calculations for individuals and professionals alike.
image: https://cashsembly.com/og/home.png
layout: provider
modified: '2026-10-16'
name: Cashsembly
nav: Providers
network: true
overview: Cashsembly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Calculators, Personal Finance, and Canada.
random_paper: 27
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cashsembly/cashsembly-2026-11-03T123443.png
security:
- kind: domain-security
  name: Cashsembly Domain Security
  slug: cashsembly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cashsembly
tags:
- Company
- Finance
- Calculators
- Personal Finance
- Canada
- USA
website: https://cashsembly.com/
---
