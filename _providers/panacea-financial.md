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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Panacea Financial platform offering deposit products, loans, and banking services for doctors.
  name: Panacea Financial API
  slug: panacea-financial-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/panacea-financial/well-known/panacea-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/panacea-financial-well-known.yml
- group: other
  href: https://artifacts.apis.io/panacea-financial/hosts/panacea-financial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/panacea-financial-hosts.yml
- group: other
  href: https://artifacts.apis.io/panacea-financial/vendors/panacea-financial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/panacea-financial-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://panaceafinancial.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://panaceafinancial.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://panaceafinancial.com/resources/category/press/
- group: start
  title: ''
  type: Login
  url: https://panaceafinancial.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.panaceafinancial.com/getting-started?hsLang=en
- group: docs
  title: ''
  type: Documentation
  url: https://help.panaceafinancial.com/
- group: auth
  href: https://artifacts.apis.io/panacea-financial/security/panacea-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panacea-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://panaceafinancial.com/
coverage:
  checked: '2026-12-18'
  detail: Docs are public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://panaceafinancial.com/get-started/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Panacea Financial is a financial platform built for doctors, offering a range of deposit products, loans, and banking services. As a division of Primis Bank, it provides FDIC‑insured deposits, practice loans, SBA financing, and specialized financial solutions tailored to healthcare professionals. The company aims to support medical practitioners throughout their careers with tailored financial products and resources.
image: https://panaceafinancial.com/wp-content/uploads/2025/04/group-of-doctors-walking-down-stairs-on-medical-co-2022-02-02-04-50-35-utc-1.jpg
layout: provider
modified: '2026-12-18'
name: Panacea Financial
nav: Providers
network: true
overview: 'Panacea Financial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Loans, Banking, Payments, Practice Loans, and Student Loan Refinance.


  Panacea Financial''s developer surface includes getting-started guide, documentation, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 20.4
      score: 14.1
      weight: 0.15
    base: 15.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.67
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Panacea Financial Domain Security
  slug: panacea-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: panacea-financial
tags:
- Loans
- Banking
- Payments
- Practice Loans
- Student Loan Refinance
- Deposit Services
- Contract Review
website: https://panaceafinancial.com/
---
