---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/split-pay/plans/split-pay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/split-pay-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/split-pay/llms/split-pay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/split-pay-llms.txt
- group: other
  href: https://artifacts.apis.io/split-pay/hosts/split-pay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/split-pay-hosts.yml
- group: other
  href: https://artifacts.apis.io/split-pay/vendors/split-pay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/split-pay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/split-pay/security/split-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/split-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://splitpay.com/
- group: company
  title: ''
  type: About
  url: https://splitpay.com/about-us
- group: start
  title: ''
  type: GettingStarted
  url: https://splitpay.com/get-started/car
- group: start
  title: ''
  type: Login
  url: https://app.splitpay.com/
- group: operate
  title: ''
  type: Support
  url: https://splitpay.com/help
- group: learn
  title: ''
  type: Learn
  url: https://splitpay.com/learn
- group: auth
  title: ''
  type: Security
  url: https://splitpay.com/safety-and-security
- group: company
  title: ''
  type: Careers
  url: https://splitpay.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/splitpayapp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://splitpay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://splitpay.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Split Pay (Visible Ideas Inc.) is a consumer rent/mortgage-splitting app whose llms.txt index of 70 pages links no developer docs or API, whose property-manager page states "there is no technical integration to actually implement Split Pay", and whose /developers and /api paths 404.
  evidence:
  - status: 200
    url: https://splitpay.com/llms.txt
  - status: 200
    url: https://splitpay.com/property-managers
  - status: 404
    url: https://splitpay.com/developers
  - status: 404
    url: https://splitpay.com/api
  - status: 200
    url: https://splitpay.com/
  - status: 200
    url: https://splitpay.com/about-us
  - status: 200
    url: https://splitpay.com/help
  - status: 200
    url: https://splitpay.com/terms
  - status: 200
    url: https://splitpay.com/privacy
  - status: 200
    url: https://app.splitpay.com/
  - status: 200
    url: https://splitpay.com/get-started/car
  - status: 200
    url: https://splitpay.com/learn
  - status: 200
    url: https://splitpay.com/safety-and-security
  - status: 200
    url: https://splitpay.com/careers
  - status: 200
    url: https://www.linkedin.com/company/splitpayapp
  - status: 404
    url: https://splitpay.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Split Pay is a US consumer financial technology company, operated by Visible Ideas Inc. (its App Store listing is titled Rent App), that turns a household's largest monthly bill - rent, mortgage or car payment - into two smaller payments timed to when income arrives. The landlord or lender is paid in full on the due date while the customer repays in two installments, with no credit check; underwriting uses its Lens AI cash-flow model instead of FICO scores. It offers iOS and Android apps plus programs for landlords and property managers. Split Pay is not a bank and publishes no public developer API. Listed in the Khosla Ventures portfolio.
image: https://splitpay.com/static/og-image-v2.png
layout: provider
modified: '2026-12-23'
name: Split Pay
nav: Providers
network: true
overview: 'Split Pay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Consumer Finance, Payments, and Rent.


  Split Pay''s developer surface includes getting-started guide, support, and 14 more developer resources.'
plans:
- name: Split Pay Plans Pricing
  plan_count: 1
  slug: split-pay-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 19.5
      score: 15.9
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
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
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Split Pay Domain Security
  slug: split-pay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: split-pay
tags:
- Company
- Fintech
- Consumer Finance
- Payments
- Rent
- Mortgage
- Auto Loans
- Buy Now Pay Later
- Credit
website: https://splitpay.com/
---
