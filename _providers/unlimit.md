---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Unlimit Agentic Access
  operation_count: 49
  slug: unlimit-agentic-access
  summary_line: 49 operations · 18 acting
api_count: 1
apis:
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Account details (APMs) API from Unlimit, for account details (apms).
  name: Unlimit Account details (APMs) API
  slug: unlimit-account-details-apms-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Authorization API from Unlimit, for authorization.
  name: Unlimit Authorization API
  slug: unlimit-authorization-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Get banks (APMs) API from Unlimit, for get banks (apms).
  name: Unlimit Get banks (APMs) API
  slug: unlimit-get-banks-apms-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Invoices API from Unlimit, for invoices.
  name: Unlimit Invoices API
  slug: unlimit-invoices-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Limits API from Unlimit, for limits.
  name: Unlimit Limits API
  slug: unlimit-limits-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Payment authentication API from Unlimit, for payment authentication.
  name: Unlimit Payment authentication API
  slug: unlimit-payment-authentication-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Payments (ACT/OFT) API from Unlimit, for payments (act/oft).
  name: Unlimit Payments (ACT/OFT) API
  slug: unlimit-payments-act-oft-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Payments (cards) API from Unlimit, for payments (cards).
  name: Unlimit Payments (cards) API
  slug: unlimit-payments-cards-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Payouts (cards) API from Unlimit, for payouts (cards).
  name: Unlimit Payouts (cards) API
  slug: unlimit-payouts-cards-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Recurrings API from Unlimit, for recurrings.
  name: Unlimit Recurrings API
  slug: unlimit-recurrings-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Refunds API from Unlimit, for refunds.
  name: Unlimit Refunds API
  slug: unlimit-refunds-api
- baseURL: https://cardpay.com
  baseurl_source: declared
  description: The Reports API from Unlimit, for reports.
  name: Unlimit Reports API
  slug: unlimit-reports-api
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/unlimit/errors/unlimit-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/unlimit-decline-codes.yml
- group: agent
  href: https://artifacts.apis.io/unlimit/agentic-access/unlimit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unlimit-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unlimit/rules/unlimit-rules.yml
  title: ''
  type: Spectral
  url: rules/unlimit-rules.yml
- group: design
  href: https://artifacts.apis.io/unlimit/vocabulary/unlimit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unlimit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unlimit/conventions/unlimit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unlimit-conventions.yml
- group: start
  href: https://artifacts.apis.io/unlimit/sandbox/unlimit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unlimit-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/unlimit/authentication/unlimit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unlimit-authentication.yml
- group: design
  href: https://artifacts.apis.io/unlimit/errors/unlimit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unlimit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unlimit/conformance/unlimit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unlimit-conformance.yml
- group: build
  href: https://artifacts.apis.io/unlimit/packages/unlimit-packages.yml
  title: ''
  type: Packages
  url: packages/unlimit-packages.yml
- group: commercial
  href: https://artifacts.apis.io/unlimit/plans/unlimit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unlimit-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/unlimit/llms/unlimit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unlimit-llms.txt
- group: other
  href: https://artifacts.apis.io/unlimit/hosts/unlimit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unlimit-hosts.yml
- group: other
  href: https://artifacts.apis.io/unlimit/vendors/unlimit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unlimit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unlimit/security/unlimit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unlimit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unlimit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://integration.unlimit.com/doc-guides/8aeqt9fxje07g-overview
- group: docs
  title: ''
  type: APIReference
  url: https://integration.unlimit.com
- group: company
  title: ''
  type: Blog
  url: https://www.unlimit.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unlimit.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unlimit.com/website-terms-of-use/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cardpay
- group: build
  title: ''
  type: Postman
  url: https://github.com/cardpay/postman-sdk-v3
- group: build
  title: ''
  type: SDKs
  url: https://integration.unlimit.com/doc-guides/sjwh6uzy9yofn-backend-sdk
coverage:
  checked: '2026-12-06'
  detail: Integration portal https://integration.unlimit.com returns HTML with JavaScript and no OpenAPI document, while attempts to fetch typical spec URLs (e.g., https://api.unlimit.com/openapi.json) failed.
  evidence:
  - status: 200
    url: https://integration.unlimit.com
  - status: 0
    url: https://api.unlimit.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Unlimit provides a global payments and payouts platform enabling businesses to operate across borders. Founded in 2009, Unlimit offers API-driven solutions for payment processing, card issuance, spend management, and BaaS, serving markets in EMEA, APAC, LATAM and Africa. Their vision is to eliminate financial borders for businesses worldwide, delivering scalable fintech services through a unified API platform.
image: https://cdn.unlimit.com/wp-content/uploads/2025/06/22234823/Unlimit-thumbnail.jpg
layout: provider
modified: '2026-12-06'
name: Unlimit
nav: Providers
network: true
overview: 'Unlimit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account details (APMs) API, Authorization API, Get banks (APMs) API, and 9 more. Tagged areas include Fintech, Payments, API Platform, Global, and BaaS.


  The Unlimit catalog on APIs.io includes 1 Spectral governance ruleset.


  Unlimit''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, and 19 more developer resources.'
plans:
- name: Unlimit Plans Pricing
  plan_count: 1
  slug: unlimit-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Unlimit API Rules
  rule_count: 31
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 2
  slug: unlimit-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 38.2
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unlimit Authentication
  slug: unlimit-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Unlimit Domain Security
  slug: unlimit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unlimit
tags:
- Fintech
- Payments
- API Platform
- Global
- BaaS
- Payouts
- Card Payments
- Recurring Payments
website: https://www.unlimit.com/
---
