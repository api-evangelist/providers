---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Openpay Agentic Access
  operation_count: 48
  slug: openpay-agentic-access
  summary_line: 48 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Store and manage cards at merchant or customer level.
  name: Openpay Cards API
  slug: openpay-cards-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Create and manage charges to cards, stores, and banks.
  name: Openpay Charges API
  slug: openpay-charges-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Manage customer records.
  name: Openpay Customers API
  slug: openpay-customers-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Charge commission fees to a customer's Openpay balance.
  name: Openpay Fees API
  slug: openpay-fees-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Send funds to registered bank accounts.
  name: Openpay Payouts API
  slug: openpay-payouts-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Templates defining amount and frequency for recurring charges.
  name: Openpay Plans API
  slug: openpay-plans-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Associate customers and cards to plans for recurring billing.
  name: Openpay Subscriptions API
  slug: openpay-subscriptions-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Client-side tokenization of card data.
  name: Openpay Tokens API
  slug: openpay-tokens-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Move funds between Openpay customers.
  name: Openpay Transfers API
  slug: openpay-transfers-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Register and manage webhook endpoints for event notifications.
  name: Openpay Webhooks API
  slug: openpay-webhooks-api
- baseURL: https://api.openpay.mx/v1
  baseurl_source: declared
  description: Manage customer bank accounts used as payout destinations.
  name: Openpay Bank Accounts API
  slug: openpay-bank-accounts-api
artifact_total: 30
collections:
- collection_type: open
  name: Openpay BankAccounts API
  slug: open-openpay-bankaccounts-api
- collection_type: open
  name: Openpay BankAccounts Cards API
  slug: open-openpay-cards-api
- collection_type: open
  name: Openpay BankAccounts Charges API
  slug: open-openpay-charges-api
- collection_type: open
  name: Openpay BankAccounts Customers API
  slug: open-openpay-customers-api
- collection_type: open
  name: Openpay BankAccounts Fees API
  slug: open-openpay-fees-api
- collection_type: open
  name: Openpay BankAccounts Payouts API
  slug: open-openpay-payouts-api
- collection_type: open
  name: Openpay BankAccounts Plans API
  slug: open-openpay-plans-api
- collection_type: open
  name: Openpay BankAccounts Subscriptions API
  slug: open-openpay-subscriptions-api
- collection_type: open
  name: Openpay BankAccounts Tokens API
  slug: open-openpay-tokens-api
- collection_type: open
  name: Openpay BankAccounts Transfers API
  slug: open-openpay-transfers-api
- collection_type: open
  name: Openpay BankAccounts Webhooks API
  slug: open-openpay-webhooks-api
- collection_type: open
  name: Openpay API
  slug: open-openpay
common:
- group: company
  title: ''
  type: Blog
  url: https://www.openpay.mx/blog/
- group: other
  href: https://artifacts.apis.io/openpay/capabilities/openpay-capability-edges.yml
  title: Openpay Business Capability Map
  type: CapabilityMap
  url: capabilities/openpay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openpay/agentic-access/openpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openpay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openpay/security/openpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openpay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openpay/authentication/openpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openpay-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/open-pay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openpay
- group: company
  title: ''
  type: Website
  url: https://www.openpay.mx
- group: docs
  title: ''
  type: Documentation
  url: https://documents.openpay.mx/docs/api
- group: commercial
  href: https://artifacts.apis.io/openpay/plans/openpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openpay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openpay/rate-limits/openpay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openpay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openpay/finops/openpay-finops.yml
  title: ''
  type: FinOps
  url: finops/openpay-finops.yml
created: '2026-06-21'
description: Openpay is a Mexican and Colombian online payments platform, part of the BBVA group, offering a REST API for accepting card payments, cash/store payments, and bank transfers (SPEI). The API covers charges, customers, cards, tokens, subscriptions, plans, payouts, transfers, fees, and webhooks under a per-merchant base path with HTTP Basic authentication using a private API key.
finops:
- has_sources: true
  method: generated
  name: Openpay Finops
  primary_unit: ''
  service_category: Payment Processing
  slug: openpay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openpay.png
layout: provider
modified: '2026-10-06'
name: Openpay
nav: Providers
network: true
overview: 'Openpay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Cards API, Charges API, Customers API, and 8 more. Tagged areas include Payments, Fintech, Cards, SPEI, and Subscription.


  The Openpay catalog on APIs.io includes 1 Spectral governance ruleset.


  Openpay''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Openpay Plans Pricing
  plan_count: 2
  slug: openpay-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Openpay Rate Limits
  slug: openpay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Openpay API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: openpay-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 49.2
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openpay/openpay-2026-08-07T190624.png
security:
- kind: authentication
  name: Openpay Authentication
  slug: openpay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Openpay Domain Security
  slug: openpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openpay
tags:
- Payments
- Fintech
- Cards
- SPEI
- Subscription
website: https://www.openpay.mx
---
