---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Treasury Prime Agentic Access
  operation_count: 38
  slug: treasury-prime-agentic-access
  summary_line: 38 operations · 17 acting
api_count: 1
apis:
- description: REST API covering Persons, Businesses, Accounts, Cards, Payments (ACH, Wire, Book), Transactions, Statements, Counterparties, External Transfers, and Webhooks across a network of sponsor banks.
  name: Treasury Prime Bank API
  slug: rest-api
- description: Outbound HTTP webhook delivery for account, card, transaction, payment, and KYC events.
  name: Treasury Prime Webhooks
  slug: webhooks
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Accounts API from Treasury Prime — 2 operation(s) for accounts.
  name: Treasury Prime Accounts API
  slug: treasury-prime-accounts-api
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Businesses API from Treasury Prime — 2 operation(s) for businesses.
  name: Treasury Prime Businesses API
  slug: treasury-prime-businesses-api
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Cards API from Treasury Prime — 2 operation(s) for cards.
  name: Treasury Prime Cards API
  slug: treasury-prime-cards-api
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Health API from Treasury Prime — 1 operation(s) for health.
  name: Treasury Prime Health API
  slug: treasury-prime-health-api
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Payments API from Treasury Prime — 8 operation(s) for payments.
  name: Treasury Prime Payments API
  slug: treasury-prime-payments-api
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Persons API from Treasury Prime — 1 operation(s) for persons.
  name: Treasury Prime Persons API
  slug: treasury-prime-persons-api
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Statements API from Treasury Prime — 1 operation(s) for statements.
  name: Treasury Prime Statements API
  slug: treasury-prime-statements-api
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Transactions API from Treasury Prime — 2 operation(s) for transactions.
  name: Treasury Prime Transactions API
  slug: treasury-prime-transactions-api
- baseURL: https://sandbox.treasuryprime.com/v1
  baseurl_source: declared
  description: The Webhooks API from Treasury Prime — 2 operation(s) for webhooks.
  name: Treasury Prime Webhooks API
  slug: treasury-prime-webhooks-api
artifact_total: 28
collections:
- collection_type: open
  name: Treasury Prime Bank Accounts API
  slug: open-treasury-prime-accounts-api
- collection_type: open
  name: Treasury Prime Bank Accounts Businesses API
  slug: open-treasury-prime-businesses-api
- collection_type: open
  name: Treasury Prime Bank Accounts Cards API
  slug: open-treasury-prime-cards-api
- collection_type: open
  name: Treasury Prime Bank Accounts Health API
  slug: open-treasury-prime-health-api
- collection_type: open
  name: Treasury Prime Bank Accounts Payments API
  slug: open-treasury-prime-payments-api
- collection_type: open
  name: Treasury Prime Bank Accounts Persons API
  slug: open-treasury-prime-persons-api
- collection_type: open
  name: Treasury Prime Bank Accounts Statements API
  slug: open-treasury-prime-statements-api
- collection_type: open
  name: Treasury Prime Bank Accounts Transactions API
  slug: open-treasury-prime-transactions-api
- collection_type: open
  name: Treasury Prime Bank Accounts Webhooks API
  slug: open-treasury-prime-webhooks-api
- collection_type: open
  name: Treasury Prime Bank API
  slug: open-treasury-prime
common:
- group: other
  href: https://artifacts.apis.io/treasury-prime/capabilities/treasury-prime-capability-edges.yml
  title: Treasury Prime Business Capability Map
  type: CapabilityMap
  url: capabilities/treasury-prime-capability-edges.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.treasuryprime.com/products/roadmap
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.treasuryprime.com/developers
- group: operate
  title: ''
  type: StatusPage
  url: https://status.treasuryprime.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.treasuryprime.com/policy/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.treasuryprime.com/policy/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.treasuryprime.com/docs/getting-started
- group: agent
  href: https://artifacts.apis.io/treasury-prime/agentic-access/treasury-prime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/treasury-prime-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/treasury-prime/security/treasury-prime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treasury-prime-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/treasury-prime/authentication/treasury-prime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/treasury-prime-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/treasuryprime
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/treasuryprime
- group: company
  title: ''
  type: Website
  url: https://www.treasuryprime.com/
- group: commercial
  href: https://artifacts.apis.io/treasury-prime/plans/treasury-prime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/treasury-prime-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/treasury-prime/rate-limits/treasury-prime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/treasury-prime-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/treasury-prime/finops/treasury-prime-finops.yml
  title: ''
  type: FinOps
  url: finops/treasury-prime-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.treasuryprime.com/blog
- group: commercial
  href: https://artifacts.apis.io/treasury-prime/terms/treasury-prime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/treasury-prime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/treasury-prime/privacy/treasury-prime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/treasury-prime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/treasury-prime/eligibility/treasury-prime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/treasury-prime-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/treasury-prime/data-license/treasury-prime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/treasury-prime-data-license.yml
created: '2026-05-08'
description: Treasury Prime is an embedded banking platform connecting fintechs and enterprises to a network of partner banks. Provides REST APIs for persons, businesses, accounts, cards, payments (ACH, wire, book), transactions, statements, and webhooks.
finops:
- has_sources: true
  method: generated
  name: Treasury Prime Finops
  primary_unit: ''
  service_category: FinTech
  slug: treasury-prime-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/treasury-prime.png
layout: provider
modified: '2026-05-08'
name: Treasury Prime
nav: Providers
network: true
overview: 'Treasury Prime publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Businesses API, Cards API, and 8 more. Tagged areas include Fintech, Banking as a Service, Banking, Payments, and Card Issuing.


  The Treasury Prime catalog on APIs.io includes 1 Spectral governance ruleset.


  Treasury Prime''s developer surface includes getting-started guide, authentication, engineering blog, and 18 more developer resources.'
plans:
- name: Treasury Prime Plans Pricing
  plan_count: 2
  slug: treasury-prime-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Treasury Prime Rate Limits
  slug: treasury-prime-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Treasury Prime API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: treasury-prime-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 19.5
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.35
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 52.9
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/treasury-prime/treasury-prime-2026-06-20T195641.png
security:
- kind: authentication
  name: Treasury Prime Authentication
  slug: treasury-prime-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Treasury Prime Domain Security
  slug: treasury-prime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: treasury-prime
tags:
- Fintech
- Banking as a Service
- Banking
- Payments
- Card Issuing
- ACH
- Embedded Finance
website: https://www.treasuryprime.com/
---
