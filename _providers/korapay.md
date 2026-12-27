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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Kora Agentic Access
  operation_count: 30
  slug: korapay-agentic-access
  summary_line: 30 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.korapay.com/merchant/api/v1
  baseurl_source: declared
  description: Real-time available and pending balances per currency.
  name: Kora Balances API
  slug: korapay-balances-api
- baseURL: https://api.korapay.com/merchant/api/v1
  baseurl_source: declared
  description: Pay-ins - card, bank transfer, mobile money, and pay-with-bank.
  name: Kora Charges API
  slug: korapay-charges-api
- baseURL: https://api.korapay.com/merchant/api/v1
  baseurl_source: declared
  description: Exchange rates and multi-currency conversions.
  name: Kora Currency Conversion API
  slug: korapay-currency-conversion-api
- baseURL: https://api.korapay.com/merchant/api/v1
  baseurl_source: declared
  description: Bank / mobile-money lookups, account resolution, and payout utilities.
  name: Kora Misc API
  slug: korapay-misc-api
- baseURL: https://api.korapay.com/merchant/api/v1
  baseurl_source: declared
  description: Disbursements to bank accounts and mobile money wallets.
  name: Kora Payouts API
  slug: korapay-payouts-api
- baseURL: https://api.korapay.com/merchant/api/v1
  baseurl_source: declared
  description: Refunds for completed pay-in transactions.
  name: Kora Refunds API
  slug: korapay-refunds-api
- baseURL: https://api.korapay.com/merchant/api/v1
  baseurl_source: declared
  description: Dedicated NGN and USD virtual bank accounts.
  name: Kora Virtual Bank Accounts API
  slug: korapay-virtual-bank-accounts-api
artifact_total: 22
collections:
- collection_type: open
  name: Kora (Korapay) Merchant Balances API
  slug: open-korapay-balances-api
- collection_type: open
  name: Kora (Korapay) Merchant Balances Charges API
  slug: open-korapay-charges-api
- collection_type: open
  name: Kora (Korapay) Merchant Balances Currency Conversion API
  slug: open-korapay-currency-conversion-api
- collection_type: open
  name: Kora (Korapay) Merchant Balances Misc API
  slug: open-korapay-misc-api
- collection_type: open
  name: Kora (Korapay) Merchant Balances Payouts API
  slug: open-korapay-payouts-api
- collection_type: open
  name: Kora (Korapay) Merchant Balances Refunds API
  slug: open-korapay-refunds-api
- collection_type: open
  name: Kora (Korapay) Merchant Balances Virtual Bank Accounts API
  slug: open-korapay-virtual-bank-accounts-api
- collection_type: open
  name: Kora (Korapay) Merchant API
  slug: open-korapay
common:
- group: other
  href: https://artifacts.apis.io/korapay/capabilities/korapay-capability-edges.yml
  title: Kora Business Capability Map
  type: CapabilityMap
  url: capabilities/korapay-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.korahq.com/blog
- group: agent
  href: https://artifacts.apis.io/korapay/agentic-access/korapay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/korapay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/korapay/security/korapay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/korapay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/korapay/authentication/korapay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/korapay-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/korapay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/korapay
- group: company
  title: ''
  type: Website
  url: https://www.korahq.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.korapay.com/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/korapay/plans/korapay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/korapay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/korapay/rate-limits/korapay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/korapay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/korapay/finops/korapay-finops.yml
  title: ''
  type: FinOps
  url: finops/korapay-finops.yml
created: '2026-07-12'
description: Kora (formerly Korapay) is a pan-African payments infrastructure company that lets businesses collect payments, disburse payouts, run settlements, issue cards, verify identities, and check balances across African markets. The Kora merchant REST API (base https://api.korapay.com/merchant/api/v1) supports pay-ins via card, bank transfer, mobile money, and pay-with-bank; single, bulk, and remittance payouts; NGN and USD virtual bank accounts; balances; refunds; and multi-currency conversion, with test and live modes authenticated by public and secret API keys and webhook events verified with an HMAC SHA-256 signature.
finops:
- has_sources: true
  method: generated
  name: Kora Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: korapay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/korapay.png
layout: provider
modified: '2026-10-06'
name: Kora
nav: Providers
network: true
overview: 'Kora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Balances API, Charges API, Currency Conversion API, and 4 more. Tagged areas include Payments, Payment Gateway, Africa, Nigeria, and Collection.


  The Kora catalog on APIs.io includes 1 Spectral governance ruleset.


  Kora''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Kora Plans Pricing
  plan_count: 3
  slug: korapay-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Kora Rate Limits
  slug: korapay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Kora API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: korapay-rules
score:
  band: thin
  composite: 28.8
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
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.6
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/korapay/korapay-2026-07-25T224217.png
security:
- kind: authentication
  name: Kora Authentication
  slug: korapay-authentication
  summary_line: http/hmac/encryption · 4 schemes
- kind: domain-security
  name: Kora Domain Security
  slug: korapay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: korapay
tags:
- Payments
- Payment Gateway
- Africa
- Nigeria
- Collection
- Payouts
- Disbursements
- Virtual Bank Account
- Cards
- Fintech
website: https://www.korahq.com
---
