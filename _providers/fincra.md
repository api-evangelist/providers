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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Fincra Agentic Access
  operation_count: 23
  slug: fincra-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.fincra.com
  baseurl_source: declared
  description: The Account Resolution API from Fincra — 1 operation(s) for account resolution.
  name: Fincra Account Resolution API
  slug: fincra-account-resolution-api
- baseURL: https://api.fincra.com
  baseurl_source: declared
  description: The Banks API from Fincra — 1 operation(s) for banks.
  name: Fincra Banks API
  slug: fincra-banks-api
- baseURL: https://api.fincra.com
  baseurl_source: declared
  description: The Beneficiaries API from Fincra — 2 operation(s) for beneficiaries.
  name: Fincra Beneficiaries API
  slug: fincra-beneficiaries-api
- baseURL: https://api.fincra.com
  baseurl_source: declared
  description: The Collections API from Fincra — 4 operation(s) for collections.
  name: Fincra Collections API
  slug: fincra-collections-api
- baseURL: https://api.fincra.com
  baseurl_source: declared
  description: The Conversions API from Fincra — 3 operation(s) for conversions.
  name: Fincra Conversions API
  slug: fincra-conversions-api
- baseURL: https://api.fincra.com
  baseurl_source: declared
  description: The Payouts API from Fincra — 3 operation(s) for payouts.
  name: Fincra Payouts API
  slug: fincra-payouts-api
- baseURL: https://api.fincra.com
  baseurl_source: declared
  description: The Quotes API from Fincra — 1 operation(s) for quotes.
  name: Fincra Quotes API
  slug: fincra-quotes-api
- baseURL: https://api.fincra.com
  baseurl_source: declared
  description: The Virtual Accounts API from Fincra — 4 operation(s) for virtual accounts.
  name: Fincra Virtual Accounts API
  slug: fincra-virtual-accounts-api
artifact_total: 24
collections:
- collection_type: open
  name: Fincra Account Resolution API
  slug: open-fincra-account-resolution-api
- collection_type: open
  name: Fincra Account Resolution Banks API
  slug: open-fincra-banks-api
- collection_type: open
  name: Fincra Account Resolution Beneficiaries API
  slug: open-fincra-beneficiaries-api
- collection_type: open
  name: Fincra Account Resolution Collections API
  slug: open-fincra-collections-api
- collection_type: open
  name: Fincra Account Resolution Conversions API
  slug: open-fincra-conversions-api
- collection_type: open
  name: Fincra Account Resolution Payouts API
  slug: open-fincra-payouts-api
- collection_type: open
  name: Fincra Account Resolution Quotes API
  slug: open-fincra-quotes-api
- collection_type: open
  name: Fincra Account Resolution Virtual Accounts API
  slug: open-fincra-virtual-accounts-api
- collection_type: open
  name: Fincra API
  slug: open-fincra
common:
- group: other
  href: https://artifacts.apis.io/fincra/capabilities/fincra-capability-edges.yml
  title: Fincra Business Capability Map
  type: CapabilityMap
  url: capabilities/fincra-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fincra/agentic-access/fincra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fincra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fincra/security/fincra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fincra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fincra/authentication/fincra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fincra-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fincra
- group: company
  title: ''
  type: Website
  url: https://www.fincra.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fincra.com
- group: commercial
  href: https://artifacts.apis.io/fincra/plans/fincra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fincra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fincra/rate-limits/fincra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fincra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fincra/finops/fincra-finops.yml
  title: ''
  type: FinOps
  url: finops/fincra-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.fincra.com/feed/
created: '2026-06-21'
description: Fincra is an African cross-border payments infrastructure provider whose REST API lets businesses collect, hold, convert, and disburse money across multiple currencies. The platform covers collections (virtual accounts and direct charges), payouts/disbursements to banks and mobile money, FX conversions with quotes, beneficiary management, and webhooks, secured with an api-key plus Bearer token.
finops:
- has_sources: true
  method: generated
  name: Fincra Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: fincra-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fincra.png
layout: provider
modified: '2026-06-21'
name: Fincra
nav: Providers
network: true
overview: 'Fincra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account Resolution API, Banks API, Beneficiaries API, and 5 more. Tagged areas include Payments, Cross-Border, Collection, Payouts, and Foreign Exchange.


  The Fincra catalog on APIs.io includes 1 Spectral governance ruleset.


  Fincra''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Fincra Plans Pricing
  plan_count: 2
  slug: fincra-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Fincra Rate Limits
  slug: fincra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Fincra API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: fincra-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.19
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
    contract_quality: 53.8
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fincra/fincra-2026-07-25T214519.png
security:
- kind: authentication
  name: Fincra Authentication
  slug: fincra-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Fincra Domain Security
  slug: fincra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fincra
tags:
- Payments
- Cross-Border
- Collection
- Payouts
- Foreign Exchange
- Fintech
- Africa
- Cross-Border Payments
website: https://www.fincra.com
---
