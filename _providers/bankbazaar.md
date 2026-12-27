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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.bankbazaar.com/feed/
- group: agent
  href: https://artifacts.apis.io/bankbazaar/llms/bankbazaar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankbazaar-llms.txt
- group: other
  href: https://artifacts.apis.io/bankbazaar/hosts/bankbazaar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bankbazaar-hosts.yml
- group: other
  href: https://artifacts.apis.io/bankbazaar/vendors/bankbazaar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bankbazaar-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankbazaar.com/privacy-policy.html
- group: company
  title: ''
  type: Blog
  url: https://blog.bankbazaar.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bankbazaar
- group: auth
  href: https://artifacts.apis.io/bankbazaar/security/bankbazaar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankbazaar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bankbazaar.com
- group: other
  href: https://artifacts.apis.io/bankbazaar/privacy/bankbazaar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankbazaar-privacy-policy.yml
coverage:
  checked: '2026-09-27'
  detail: API spec endpoints return 403 Access Denied, no public OpenAPI or GraphQL schema is available.
  evidence:
  - status: 403
    url: https://api.bankbazaar.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: BankBazaar is India’s Largest FinTech Co-Branded Credit Card issuer & Online Platform for Free Credit Score with over 60 Million Registered Users. It offers credit card comparison, loan services, and financial products through its digital platform.
image: https://www.bankbazaar.com/images/social-share-og.webp
layout: provider
modified: '2026-10-06'
name: Bankbazaar
nav: Providers
network: true
overview: 'Bankbazaar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Credit Cards, Loans, India, and Financial Services.


  Bankbazaar''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.22
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 7.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bankbazaar/bankbazaar-2026-10-11T101527.png
security:
- kind: domain-security
  name: Bankbazaar Domain Security
  slug: bankbazaar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bankbazaar
tags:
- Fintech
- Credit Cards
- Loans
- India
- Financial Services
website: https://www.bankbazaar.com
---
