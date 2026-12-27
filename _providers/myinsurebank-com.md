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
api_count: 1
apis:
- description: Embedded insurance API offering quote, bind policies, checkout sessions and webhooks.
  name: My Insure Bank API
  slug: my-insure-bank-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://myinsurebank.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/myinsurebank-com/well-known/myinsurebank-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myinsurebank-com-security.txt
- group: agent
  href: https://artifacts.apis.io/myinsurebank-com/well-known/myinsurebank-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myinsurebank-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myinsurebank-com/hosts/myinsurebank-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myinsurebank-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myinsurebank-com/vendors/myinsurebank-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myinsurebank-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://myinsurebank.com/login
- group: auth
  href: https://artifacts.apis.io/myinsurebank-com/security/myinsurebank-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myinsurebank-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myinsurebank-com/security/myinsurebank-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myinsurebank-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myinsurebank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://myinsurebank.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://myinsurebank.com/developers/docs
- group: company
  title: ''
  type: Blog
  url: https://myinsurebank.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myinsurebank.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myinsurebank.com/terms
created: '2026-11-18'
description: My Insure Bank is Nigeria's leading insurtech marketplace, a product of PRA Insurance Brokers Limited. It aggregates over 40 insurers to offer auto, health, travel, gadget, home, business and specialty insurance, allowing users to compare, purchase and receive instant digital certificates online. Operated under NAICOM license (Reg. No. RBC-1015), the platform provides a fully paper‑less experience, powered by Paystack for secure payments, and offers tools such as AI insurance advisor, policy check‑up and instant quote generation. The service is available via web and mobile apps for Android and iOS, targeting individuals and SMEs across Africa.
layout: provider
modified: '2026-11-18'
name: My Insure Bank
nav: Providers
network: true
overview: 'My Insure Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurtech, Insurance, Nigeria, Marketplace, and Fintech.


  My Insure Bank''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 16.6
      score: 17.7
      weight: 0.15
    base: 16.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: My Insure Bank Domain Security
  slug: myinsurebank-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: My Insure Bank Vulnerability Disclosure
  slug: myinsurebank-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: myinsurebank-com
tags:
- Insurtech
- Insurance
- Nigeria
- Marketplace
- Fintech
website: https://myinsurebank.com/
---
