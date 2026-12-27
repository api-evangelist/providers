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
  href: https://artifacts.apis.io/olamoney/hosts/olamoney-hosts.yml
  title: ''
  type: Hosts
  url: hosts/olamoney-hosts.yml
- group: other
  href: https://artifacts.apis.io/olamoney/vendors/olamoney-vendors.yml
  title: ''
  type: Vendors
  url: vendors/olamoney-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.olamoney.com/support/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.olamoney.com/media/filer_public/85/86/8586b688-d32c-4b13-be0b-c67eef44881a/privacy_policy.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://www.olamoney.com/media/filer_public/63/e9/63e9912f-3122-413e-8a03-301cfbebbe4a/GrievienceOfficer.pdf
- group: docs
  title: ''
  type: Documentation
  url: https://docs.olamoney.com/
- group: auth
  href: https://artifacts.apis.io/olamoney/security/olamoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olamoney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.olamoney.com
coverage:
  checked: '2026-12-17'
  detail: GraphQL endpoint returns 403 indicating authentication required for API access.
  evidence:
  - status: 403
    url: https://www.olamoney.com/graphql
  reason: auth-required
  state: gated
created: '2026-12-17'
description: OlaMoney, operated by OLA Financial Services Private Limited, offers a suite of digital financial products including a wallet, postpaid credit, credit cards, and lending services. Based in Bangalore, India, the platform integrates with the Ola ride‑hailing ecosystem to provide seamless payments and financial solutions for millions of users. The company emphasizes KYC compliance, financial inclusion, and a range of CSR initiatives, positioning itself as a modern fintech partner for both consumers and merchants.
layout: provider
modified: '2026-12-17'
name: OlaMoney
nav: Providers
network: true
overview: 'OlaMoney is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Digital Wallet, Credit Services, and India.


  OlaMoney''s developer surface includes support, documentation, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 19.5
      score: 7.2
      weight: 0.15
    base: 9.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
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
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OlaMoney Domain Security
  slug: olamoney-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: olamoney
tags:
- Fintech
- Payments
- Digital Wallet
- Credit Services
- India
website: https://www.olamoney.com
---
