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
- group: agent
  href: https://artifacts.apis.io/haulpay/llms/haulpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haulpay-llms.txt
- group: other
  href: https://artifacts.apis.io/haulpay/hosts/haulpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haulpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/haulpay/vendors/haulpay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/haulpay-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://haulpay.io/help/
- group: company
  title: ''
  type: Newsroom
  url: https://haulpay.io/category/news/
- group: other
  title: ''
  type: Leadership
  url: https://haulpay.io/category/management/
- group: auth
  href: https://artifacts.apis.io/haulpay/security/haulpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haulpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://haulpay.io/
- group: docs
  title: ''
  type: Documentation
  url: https://haulpay.io/integration/
- group: docs
  title: ''
  type: APIReference
  url: https://haulpay.io/integration/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://haulpay.io/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haulpay.io/privacy-policy/
coverage:
  checked: '2026-11-15'
  detail: Integration page mentions API docs but provides no machine‑readable specification URL
  evidence:
  - status: 200
    url: https://haulpay.io/integration/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: HaulPay provides digital freight finance, payments, and a load board platform for carriers and brokers. Their solutions include carrier and broker factoring, fuel card services, and API integration for automating factoring, payments, booking, and invoicing. HaulPay aims to make trucking and logistics more fair and accessible through transparent financing and technology, offering a self‑service portal and partner integrations.
image: https://haulpay.io/wp-content/uploads/2023/12/HaulPay-logo-min-1.png
layout: provider
modified: '2026-11-15'
name: HaulPay
nav: Providers
network: true
overview: 'HaulPay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freight, Finance, Payments, and Logistics.


  HaulPay''s developer surface includes support, documentation, API reference, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 13.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haulpay/haulpay-2026-12-08T213957.png
security:
- kind: domain-security
  name: HaulPay Domain Security
  slug: haulpay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: haulpay
tags:
- Company
- Freight
- Finance
- Payments
- Logistics
website: https://haulpay.io/
---
