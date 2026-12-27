---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PayMate API allows any business to integrate with PayMate to process business payments over a RESTful HTTP interface -- add vendors and customers, book and approve vendor payments, request and collect
  name: PayMate API
  slug: paymate-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/paymateindia/vendors/paymateindia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paymateindia-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/paymateindia/plans/paymateindia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paymateindia-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paymateindia/conventions/paymateindia-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paymateindia-conventions.yml
- group: design
  href: https://artifacts.apis.io/paymateindia/conventions/paymateindia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paymateindia-conventions.yml
- group: start
  href: https://artifacts.apis.io/paymateindia/sandbox/paymateindia-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paymateindia-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/paymateindia/authentication/paymateindia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paymateindia-authentication.yml
- group: design
  href: https://artifacts.apis.io/paymateindia/lifecycle/paymateindia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paymateindia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paymateindia/errors/paymateindia-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/paymateindia-error-codes.yml
- group: other
  href: https://artifacts.apis.io/paymateindia/hosts/paymateindia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paymateindia-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.paymate.in/support/home
- group: start
  title: ''
  type: GettingStarted
  url: https://support.paymate.in/support/solutions/folders/36000212191
- group: auth
  href: https://artifacts.apis.io/paymateindia/security/paymateindia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymateindia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paymate.in/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paymate.in/privacy.html
created: '2026-12-18'
description: PayMate (PayMate India Limited, formerly PayMate India Private Limited) is a Mumbai-headquartered B2B payments company offering a full-stack supply chain payments automation and credit platform for SMEs and enterprises. Businesses use it to automate procure-to-pay workflows, payables and receivables, GST and utility payments with commercial cards, e-invoicing, invoice discounting and working capital credit, with operations across India, the Middle East and Asia-Pacific.
image: https://paymate.in/imgs/pngs/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: PayMate
nav: Providers
network: true
overview: 'PayMate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, B2B Payments, Fintech, and Supply Chain Finance.


  PayMate''s developer surface includes sandbox, authentication, support, getting-started guide, and 10 more developer resources.'
plans:
- name: PayMate Plans Pricing
  plan_count: 2
  slug: paymateindia-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: PayMate Rate Limits
  slug: paymateindia-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 19.5
      score: 10.5
      weight: 0.15
    base: 20.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PayMate Authentication
  slug: paymateindia-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PayMate Domain Security
  slug: paymateindia-domain-security
  summary_line: TLSv1.2 · DMARC
slug: paymateindia
tags:
- Company
- Payments
- B2B Payments
- Fintech
- Supply Chain Finance
- Accounts Payable
- Accounts Receivable
- India
website: https://paymate.in/
---
