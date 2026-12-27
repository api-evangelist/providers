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
  href: https://artifacts.apis.io/manappuram/hosts/manappuram-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manappuram-hosts.yml
- group: other
  href: https://artifacts.apis.io/manappuram/vendors/manappuram-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manappuram-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.manappuram.com/terms-conditions-avail-online-gold-loan-interest-rate-12-pa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.manappuram.com/others/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.manappuram.com/news
- group: auth
  href: https://artifacts.apis.io/manappuram/security/manappuram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manappuram-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.manappuram.com
coverage:
  checked: '2026-12-14'
  detail: The website provides only loan services and no public developer API documentation.
  evidence:
  - status: 200
    url: https://www.manappuram.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Manappuram Finance Limited is a leading non‑banking financial company (NBFC) in India offering a range of loan products including gold loans, micro‑finance, housing finance, and SME lending. It serves over a crore customers through its extensive branch network, providing quick disbursement, competitive interest rates, and digital services via its online portal and mobile app.
image: https://www.manappuram.com/themes/custom/mfl_bootstrap/MFL-logo.png
layout: provider
modified: '2026-12-14'
name: Manappuram
nav: Providers
network: true
overview: Manappuram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, NBFC, Gold Loans, India, and Financial Services.
random_paper: 34
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.88
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Manappuram Domain Security
  slug: manappuram-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: manappuram
tags:
- Finance
- NBFC
- Gold Loans
- India
- Financial Services
website: https://www.manappuram.com
---
