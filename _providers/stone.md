---
access_model:
  confidence: low
  label: Free · Requires approval
  onboarding: approval
  pricing: free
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
- description: The Stone Online transactional API for authorizing, capturing, canceling, and querying payment transactions for online and physical sales platforms. Supports credit card, debit, and voucher payments w
  name: Stone Online API
  slug: stone-online-api
- description: 'Stone''s open banking REST API providing digital account management, internal and external transfers, Pix instant payments, boleto issuance, payment links, QR code generation, contacts, receipts, KYC, '
  name: Stone OpenBank API
  slug: stone-openbank-api
- description: API for connecting point-of-sale systems to Stone payment terminals (maquininhas), enabling merchants to integrate physical payment acceptance into their business software.
  name: Stone Connect API
  slug: stone-connect-api
- description: Backoffice API for monitoring sales, installments, cancellations, and financial reconciliation data for Stone merchants.
  name: Stone Conciliation API
  slug: stone-conciliation-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/stone/security/stone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stone.com.br
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openbank.stone.com.br/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/stone-payments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stone-co
- group: company
  title: ''
  type: Blog
  url: https://conteudo.stone.com.br/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stone.com.br/devcenter
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.openbank.stone.com.br
- group: other
  title: ''
  type: X
  url: https://x.com/sejastone
- group: commercial
  href: https://artifacts.apis.io/stone/plans/stone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stone/rate-limits/stone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stone/finops/stone-finops.yml
  title: ''
  type: FinOps
  url: finops/stone-finops.yml
created: '2026-06-13'
description: Stone is a Brazilian financial technology company offering REST APIs for payment processing, Pix instant payments, digital banking accounts, boleto issuance, credit products, payment links, and stone-terminal management for merchants. Their platform enables businesses to authorize, capture, cancel, and query transactions across online and physical sales channels.
finops:
- has_sources: false
  method: generated
  name: Stone Finops
  primary_unit: ''
  service_category: ''
  slug: stone-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stone.png
jsonld:
- class_count: 0
  name: Stone Context
  property_count: 0
  slug: stone
layout: provider
modified: '2026-06-13'
name: Stone
nav: Providers
network: true
overview: 'Stone is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, Pix, Brazil, and Digital Banking.


  The Stone catalog on APIs.io includes 1 JSON-LD context.


  Stone''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Stone Plans Pricing
  plan_count: 3
  slug: stone-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Stone Rate Limits
  slug: stone-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 16.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 17.4
    discoverability: 69.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stone/stone-2026-06-20T194556.png
security:
- kind: domain-security
  name: Stone Domain Security
  slug: stone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stone
tags:
- Payments
- Fintech
- Pix
- Brazil
- Digital Banking
- Payment Processing
- Boleto
- Financial Technology
website: https://www.stone.com.br
---
