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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'REST API for collecting payments from customers via mobile money (MTN MOMO, Orange Money), QR code in-store payments, and web redirect checkout. Supports direct mobile wallet charges, payment request '
  name: TranZak Payment Collections API
  slug: tranzak-payment-collections-api
- description: REST API for sending funds to Tranzak users, mobile money wallets (MTN MOMO, Orange Money), and CEMAC bank accounts. Supports single transfers, payout account top-ups, and transfer history retrieval.
  name: TranZak Transfers (Disbursements) API
  slug: tranzak-transfers-disbursements-api
- description: REST API for sending bulk payments to up to 2,000 recipients in a single request. Supports file-based upload for internal Tranzak users, mobile wallets, and bank accounts, with job status tracking and
  name: TranZak Bulk Payments API
  slug: tranzak-bulk-payments-api
- description: REST API for sending marketing bulk SMS messages and OTP/verification codes. Supports up to 500 recipients per call with per-character pricing (160 characters per SMS unit).
  name: TranZak SMS API
  slug: tranzak-sms-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/tranzak/security/tranzak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tranzak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tranzak.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developer.tranzak.me/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/HolyCorn-Software/tranzak-node
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tranzaktech
- group: company
  title: ''
  type: Blog
  url: https://community.tranzak.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://tranzak.net/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://tranzak.net/
- group: other
  title: ''
  type: X
  url: https://twitter.com/tranzak_fintech
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/tranzak/refs/heads/main/plans/tranzak-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/tranzak/refs/heads/main/rate-limits/tranzak-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/tranzak/refs/heads/main/finops/tranzak-finops.yml
created: '2026-06-13'
description: TranZak is an African fintech platform headquartered in Douala, Cameroon, providing REST APIs for mobile money collections, merchant payments, bulk disbursements, bill payments, and SMS services across sub-Saharan Africa. The platform bridges banked and unbanked populations by supporting MTN Mobile Money, Orange Money, and CEMAC bank networks, with sandbox and production environments, webhook notifications, and support for up to 2,000 recipients in a single bulk payment request.
finops:
- has_sources: false
  method: generated
  name: TranZak Finops
  primary_unit: ''
  service_category: ''
  slug: tranzak-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tranzak.png
layout: provider
modified: '2026-06-13'
name: TranZak
nav: Providers
network: true
overview: 'TranZak is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Mobile Money, Payments, Africa, and Cameroon.


  TranZak''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: TranZak Plans Pricing
  plan_count: 3
  slug: tranzak-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: TranZak Rate Limits
  slug: tranzak-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 14.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - cameroon
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tranzak/tranzak-2026-06-20T195635.png
security:
- kind: domain-security
  name: TranZak Domain Security
  slug: tranzak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tranzak
tags:
- Fintech
- Mobile Money
- Payments
- Africa
- Cameroon
- Disbursements
- SMS
- Bill Payments
website: https://tranzak.net/
---
