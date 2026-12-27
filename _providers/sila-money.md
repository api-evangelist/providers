---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Sila Agentic Access
  operation_count: 19
  slug: sila-money-agentic-access
  summary_line: 19 operations · 13 acting
api_count: 1
apis:
- description: Sila's Virtual Accounts product issues each user a dedicated account and routing number, giving a program a real bank-account surface for receiving and settling funds. Virtual accounts appear as a pay
  name: Sila Virtual Accounts API
  slug: sila-money-virtual-accounts-api
- baseURL: https://api.silamoney.com/0.2
  baseurl_source: declared
  description: Linked external bank accounts used as funding sources.
  name: Sila Accounts API
  slug: sila-money-accounts-api
- baseURL: https://api.silamoney.com/0.2
  baseurl_source: declared
  description: Handle reservation, registration, and KYC / KYB verification.
  name: Sila Identity API
  slug: sila-money-identity-api
- baseURL: https://api.silamoney.com/0.2
  baseurl_source: declared
  description: Enumerated payment instruments and debit-card linking.
  name: Sila Payment Methods API
  slug: sila-money-payment-methods-api
- baseURL: https://api.silamoney.com/0.2
  baseurl_source: declared
  description: Money movement via issue / transfer / redeem over ACH.
  name: Sila Payments API
  slug: sila-money-payments-api
- baseURL: https://api.silamoney.com/0.2
  baseurl_source: declared
  description: ECDSA keypair (wallet) registration and management.
  name: Sila Wallets API
  slug: sila-money-wallets-api
artifact_total: 19
collections:
- collection_type: open
  name: Sila Money Accounts API
  slug: open-sila-money-accounts-api
- collection_type: open
  name: Sila Money Accounts Identity API
  slug: open-sila-money-identity-api
- collection_type: open
  name: Sila Money Accounts Payment Methods API
  slug: open-sila-money-payment-methods-api
- collection_type: open
  name: Sila Money Accounts Payments API
  slug: open-sila-money-payments-api
- collection_type: open
  name: Sila Money Accounts Wallets API
  slug: open-sila-money-wallets-api
- collection_type: open
  name: Sila Money API
  slug: open-sila-money
common:
- group: company
  title: ''
  type: Blog
  url: https://www.silamoney.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.silamoney.com/ach/rss.xml
- group: other
  href: https://artifacts.apis.io/sila-money/capabilities/sila-money-capability-edges.yml
  title: Sila Business Capability Map
  type: CapabilityMap
  url: capabilities/sila-money-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sila-money/agentic-access/sila-money-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sila-money-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sila-money/security/sila-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sila-money-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sila-money/authentication/sila-money-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sila-money-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.silamoney.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silamoney.com/docs/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sila-Money
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/silamoney
- group: commercial
  href: https://artifacts.apis.io/sila-money/plans/sila-money-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sila-money-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sila-money/rate-limits/sila-money-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sila-money-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sila-money/finops/sila-money-finops.yml
  title: ''
  type: FinOps
  url: finops/sila-money-finops.yml
created: '2026-07-12'
description: Sila is an embedded-finance / banking-as-a-service platform that exposes a money API for fintech developers. A single REST API covers identity verification (KYC/KYB), digital wallets, linked bank accounts, virtual accounts, debit-card payment methods, and money movement over the ACH network via an issue / transfer / redeem model. Every request is signed client-side with ECDSA (secp256k1) signatures over a Keccak-256 hash of the JSON message body, sent in "authsignature" and "usersignature" (and "businesssignature" for KYB) headers. As of the review date (2026-07-12) the sandbox and production hosts, the ReadMe-hosted docs, and multiple SDKs are live and actively maintained.
finops:
- has_sources: true
  method: generated
  name: Sila Finops
  primary_unit: ''
  service_category: Embedded Finance and Payments
  slug: sila-money-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sila-money.png
layout: provider
modified: '2026-10-06'
name: Sila
nav: Providers
network: true
overview: 'Sila publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Identity API, Payment Methods API, and 3 more. Tagged areas include Embedded Finance, Banking as a Service, Payments, Digital Wallet, and ACH.


  The Sila catalog on APIs.io includes 1 Spectral governance ruleset.


  Sila''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Sila Plans Pricing
  plan_count: 2
  slug: sila-money-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Sila Rate Limits
  slug: sila-money-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Sila API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: sila-money-rules
score:
  band: thin
  composite: 28.9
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
    base: 31.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.9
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
    contract_quality: 54.7
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/sila-money/sila-money-2026-09-02T155444.png
security:
- kind: authentication
  name: Sila Authentication
  slug: sila-money-authentication
  summary_line: signature · 3 schemes
- kind: domain-security
  name: Sila Domain Security
  slug: sila-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sila-money
tags:
- Embedded Finance
- Banking as a Service
- Payments
- Digital Wallet
- ACH
- KYC
- KYB
- Money Transfer
- Fintech
- Banking API
- Virtual Accounts
website: https://www.silamoney.com/
---
