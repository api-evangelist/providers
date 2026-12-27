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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://fpt-is.com/bao-mat/
- group: other
  href: https://artifacts.apis.io/fpt-is-company-limited/hosts/fpt-is-company-limited-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fpt-is-company-limited-hosts.yml
- group: other
  href: https://artifacts.apis.io/fpt-is-company-limited/vendors/fpt-is-company-limited-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fpt-is-company-limited-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://fpt-is.com/en/news
- group: start
  title: ''
  type: Login
  url: https://fpt-is.com/en/login/
- group: auth
  href: https://artifacts.apis.io/fpt-is-company-limited/security/fpt-is-company-limited-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fpt-is-company-limited-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fpt-is-company-limited/security/fpt-is-company-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fpt-is-company-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fpt-is.com/en/
- group: other
  href: https://artifacts.apis.io/fpt-is-company-limited/compliance/fpt-is-company-limited-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fpt-is-company-limited-compliance.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://fpt-is.com/en/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: FPT IS Company Limited is a Vietnamese digital transformation services provider offering a broad portfolio of IT solutions, platforms, and products across sectors such as government, finance, healthcare, and education. It delivers consulting, system integration, cloud services, AI, cybersecurity, and industry-specific applications, helping enterprises accelerate growth, improve efficiency, and innovate digitally.
image: https://cdn.fpt-is.com/en/sites/3/Banner-Trang-chu_-1751603172.jpg
layout: provider
modified: '2026-10-23'
name: FPT IS Company Limited
nav: Providers
network: true
overview: FPT IS Company Limited is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Services, Digital Transformation, Cloud, and Artificial Intelligence.
random_paper: 28
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fpt-is-company-limited/fpt-is-company-limited-2026-11-03T132439.png
security:
- kind: domain-security
  name: FPT IS Company Limited Domain Security
  slug: fpt-is-company-limited-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: trust-center
  name: FPT IS Company Limited Trust Center
  slug: fpt-is-company-limited-trust-center
  summary_line: ISO 27001, PCI DSS
slug: fpt-is-company-limited
tags:
- Company
- IT Services
- Digital Transformation
- Cloud
- Artificial Intelligence
website: https://fpt-is.com/en/
---
