---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: REST API for integrating KakaoPay online payment functionality into PC and mobile web or app environments. Supports single payments, subscription (recurring) billing, order inquiry, and payment cancel
  name: KakaoPay Online Payment API
  slug: kakaopay-online-payment-api
- description: REST API providing KakaoPay authentication services including token issuance, token refresh, user information retrieval, and consent management. Enables applications to authenticate users via their Ka
  name: KakaoPay Login API
  slug: kakaopay-login-api
- description: REST API for code-based money transfers, enabling users to send and receive money via generated links. Supports money transfer link generation, retrieval, deletion, bill-splitting settlements, and ser
  name: KakaoPay Money Transfer API
  slug: kakaopay-money-transfer-api
- description: REST API providing facial detection and comparison capabilities for identity verification and authentication within KakaoPay financial services.
  name: KakaoPay Face Recognition API
  slug: kakaopay-face-recognition-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/kakaopay/security/kakaopay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kakaopay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kakaopay.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kakaopay.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/kakaopay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kakaopay
- group: company
  title: ''
  type: Blog
  url: https://tech.kakaopay.com
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.kakao.com/docs/latest/en/app-setting/paid-api
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.kakaopay.com
- group: other
  title: ''
  type: X
  url: https://x.com/kakaocorpglobal
- group: commercial
  href: https://artifacts.apis.io/kakaopay/plans/kakaopay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kakaopay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kakaopay/rate-limits/kakaopay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kakaopay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kakaopay/finops/kakaopay-finops.yml
  title: ''
  type: FinOps
  url: finops/kakaopay-finops.yml
created: '2026-06-13'
description: KakaoPay is a Korean mobile payment platform and fintech service by Kakao Corp providing REST APIs for payment processing, QR code payments, online checkout, subscription billing, money transfers, and financial product management. The platform enables merchants and developers to integrate KakaoPay's payment infrastructure via secure REST APIs authenticated with admin keys or bearer tokens.
finops:
- has_sources: false
  method: generated
  name: KakaoPay Finops
  primary_unit: ''
  service_category: ''
  slug: kakaopay-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kakaopay.png
layout: provider
modified: '2026-06-13'
name: KakaoPay
nav: Providers
network: true
overview: 'KakaoPay is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Mobile Payments, QR Code Payments, Subscription Billing, and Money Transfer.


  KakaoPay''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: KakaoPay Plans Pricing
  plan_count: 2
  slug: kakaopay-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: KakaoPay Rate Limits
  slug: kakaopay-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 15.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kakaopay/kakaopay-2026-06-20T183907.png
security:
- kind: domain-security
  name: KakaoPay Domain Security
  slug: kakaopay-domain-security
  summary_line: TLSv1.2 · HSTS
slug: kakaopay
tags:
- Payments
- Mobile Payments
- QR Code Payments
- Subscription Billing
- Money Transfer
- Fintech
- Korean
- REST API
website: https://www.kakaopay.com
---
