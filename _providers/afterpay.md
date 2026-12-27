---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Create and confirm Afterpay checkouts for merchant integrations.
  name: Afterpay Checkout API
  slug: afterpay-checkout-api
- description: Auth, capture, void and refund Afterpay payments.
  name: Afterpay Payments API
  slug: afterpay-payments-api
- description: Retrieve merchant-level configuration and supported regions.
  name: Afterpay Configuration API
  slug: afterpay-configuration-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/afterpay/security/afterpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/afterpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/afterpay/security/afterpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afterpay-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/afterpay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/afterpay-com-au
- group: company
  title: ''
  type: Website
  url: https://www.afterpay.com/
- group: commercial
  href: https://artifacts.apis.io/afterpay/plans/afterpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/afterpay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/afterpay/rate-limits/afterpay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/afterpay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/afterpay/finops/afterpay-finops.yml
  title: ''
  type: FinOps
  url: finops/afterpay-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.afterpay.com/llms.txt
created: '2026-05-08'
description: Afterpay (acquired by Block / Square) is a buy-now-pay-later platform offering Pay-in-4 installments at thousands of merchants. APIs for merchants to integrate via Square or direct.
finops:
- has_sources: true
  method: generated
  name: Afterpay Finops
  primary_unit: ''
  service_category: Fintech
  slug: afterpay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/afterpay.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.afterpay.com over HTTP.
  name: Afterpay MCP Server
  slug: afterpay
modified: '2026-05-08'
name: Afterpay
nav: Providers
network: true
overview: Afterpay is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Buy Now Pay Later, Payments, Consumer, and Block.
plans:
- name: Afterpay Plans Pricing
  plan_count: 1
  slug: afterpay-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Afterpay Rate Limits
  slug: afterpay-rate-limits
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 10.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 9.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afterpay/afterpay-2026-06-20T165725.png
security:
- kind: domain-security
  name: Afterpay Domain Security
  slug: afterpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Afterpay Vulnerability Disclosure
  slug: afterpay-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: afterpay
tags:
- Fintech
- Buy Now Pay Later
- Payments
- Consumer
- Block
- Australia
- Consumer Finance
website: https://www.afterpay.com/
---
