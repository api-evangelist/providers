---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: REST API for processing payments, authorizations, cancellations, and refunds through the Toss Payments platform. Supports card, virtual account, mobile phone, bank transfer, and digital wallet payment
  name: Toss Payments API
  slug: toss-payments-api
- description: Legacy REST API for Toss Pay payment transactions, merchant approval flows, refunds, and payment status checks. Operates on the pay.toss.im domain with API key authentication.
  name: Toss Pay API
  slug: toss-pay-api
- description: Event-driven webhook system for receiving real-time notifications on payment status changes, virtual account deposits, cancellations, BrandPay method updates, and marketplace payout results.
  name: Toss Payments Webhooks
  slug: toss-payments-webhooks
- description: API for marketplace and platform operators to disburse funds to registered sellers. Supports seller registration, payout requests, and event-driven payout status updates via webhooks.
  name: Toss Payments Payouts API
  slug: toss-payments-payouts-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/toss/security/toss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toss-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toss.im
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tosspayments.com/en
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/tosspayments
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/toss
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viva-republica
- group: company
  title: ''
  type: Blog
  url: https://toss.tech
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.tosspayments.com/en/overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tosspayments.com
- group: other
  title: ''
  type: X
  url: https://x.com/toss_im
- group: commercial
  href: https://artifacts.apis.io/toss/plans/toss-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toss-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/toss/rate-limits/toss-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toss-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toss/finops/toss-finops.yml
  title: ''
  type: FinOps
  url: finops/toss-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/toss/apps-in-toss-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/toss/apps-in-toss-harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/toss/necto
created: 2026-06-13
description: Toss is a Korean financial super-app operated by Viva Republica that provides REST APIs for payments, banking, credit scoring, identity verification, and financial services across the Toss ecosystem. The Toss Payments platform supports card payments, virtual accounts, mobile phone billing, bank transfers, and digital wallets including TossPay, KakaoPay, NaverPay, and SamsungPay, serving over 30 million registered users across South Korea.
finops:
- has_sources: false
  method: generated
  name: Toss Finops
  primary_unit: ''
  service_category: ''
  slug: toss-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toss.png
layout: provider
modified: '2026-06-13'
name: Toss
nav: Providers
network: true
overview: 'Toss is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Payments API, and 3 more. Tagged areas include Payments, Fintech, Banking, South Korea, and Digital Wallet.


  Toss'' developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Toss Plans Pricing
  plan_count: 3
  slug: toss-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Toss Rate Limits
  slug: toss-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 23.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 17.9
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/toss/toss-2026-06-20T195501.png
security:
- kind: domain-security
  name: Toss Domain Security
  slug: toss-domain-security
  summary_line: TLSv1.2 · DMARC
slug: toss
tags:
- Payments
- Fintech
- Banking
- South Korea
- Digital Wallet
- Credit Scoring
- Identity Verification
- Financial Services
- Super App
website: https://toss.im
---
