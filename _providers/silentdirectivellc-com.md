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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/silentdirectivellc-com/hosts/silentdirectivellc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/silentdirectivellc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/silentdirectivellc-com/vendors/silentdirectivellc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/silentdirectivellc-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/silentdirectivellc-com/security/silentdirectivellc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silentdirectivellc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://silentdirectivellc.com/
- group: company
  title: ''
  type: About
  url: https://silentdirectivellc.com/about
- group: other
  title: ''
  type: Services
  url: https://silentdirectivellc.com/services
- group: operate
  title: ''
  type: Contact
  url: https://silentdirectivellc.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://silentdirectivellc.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://silentdirectivellc.com/terms
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found on any discovered host.
  evidence:
  - status: 404
    url: https://silentdirectivellc.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Silent Directive LLC is a small company based in Sheridan, Wyoming that builds and runs websites, mobile apps, and digital products for small businesses and everyday customers across the United States. They offer clean, fast websites, consumer apps, and coaching/consulting services, handling everything from development to hosting and support with a direct, no‑runaround approach.
layout: provider
modified: '2026-11-24'
name: Silent Directive LLC
nav: Providers
network: true
overview: Silent Directive LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Web Development, Mobile App, Digital Products, Consulting, and Small Business.
random_paper: 13
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Silent Directive LLC Domain Security
  slug: silentdirectivellc-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: silentdirectivellc-com
tags:
- Web Development
- Mobile App
- Digital Products
- Consulting
- Small Business
- Wyoming
website: https://silentdirectivellc.com/
---
