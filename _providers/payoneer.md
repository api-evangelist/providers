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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Enables payee registration, account approval, and fund transfers for mass payouts to recipients around the world.
  name: Payoneer Mass Payout API
  slug: payoneer-mass-payout-api
- description: Extended mass payout API including additional payment services such as multicurrency accounts, billing, invoice services, and tax compliance integrations.
  name: Payoneer Mass Payout & Services API
  slug: payoneer-mass-payout-services-api
- description: REST API for building high-converting checkout experiences, enabling merchants to accept and manage payments from customers worldwide.
  name: Payoneer Checkout API
  slug: payoneer-checkout-api
- description: PSD2-compliant banking APIs for European financial services integration, available via the Payoneer PSD2 developer portal with sandbox and live environments.
  name: Payoneer PSD2 API
  slug: payoneer-psd2-api
artifact_total: 9
common:
- group: operate
  title: ''
  type: Community
  url: https://www.payoneer.com/community/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payoneer.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.payoneer.com/about/pricing/
- group: auth
  href: https://artifacts.apis.io/payoneer/security/payoneer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payoneer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.payoneer.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.payoneer.com/developers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.payoneer.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/payoneerdocs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payoneer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/payoneer
- group: other
  title: ''
  type: X
  url: https://x.com/Payoneer_Help
- group: company
  title: ''
  type: Blog
  url: https://www.payoneer.com/newsroom/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payoneer.com/
- group: commercial
  href: https://artifacts.apis.io/payoneer/plans/payoneer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payoneer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/payoneer/rate-limits/payoneer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payoneer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/payoneer/finops/payoneer-finops.yml
  title: ''
  type: FinOps
  url: finops/payoneer-finops.yml
- group: company
  href: https://artifacts.apis.io/payoneer/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/payoneer/json-ld/payoneer-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/payoneer-context.jsonld
- group: other
  href: https://artifacts.apis.io/payoneer/privacy/payoneer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payoneer-privacy-policy.yml
created: 2026-06-12
description: Payoneer is a global payment platform that enables businesses to pay and get paid across borders in multiple currencies. It offers REST APIs for mass payouts, marketplace payment distribution, payment requests, and currency conversion. The Mass Payout API supports payee registration, account approval, and fund transfers at scale, while the Checkout API provides ecommerce platforms with tools to accept and manage global payments. Authentication is handled via OAuth2 bearer tokens using the client credentials flow, with credentials issued after an integration partnership is approved. Payoneer also provides a PSD2-compliant developer portal for European banking integrations, and maintains a Postman workspace with published API collections.
finops:
- has_sources: false
  method: generated
  name: Payoneer Finops
  primary_unit: ''
  service_category: ''
  slug: payoneer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payoneer.png
jsonld:
- class_count: 27
  name: Payoneer Context
  property_count: 1
  slug: payoneer-context
layout: provider
modified: '2026-06-12'
name: Payoneer
nav: Providers
network: true
overview: 'Payoneer is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Mass Payout API, Mass Payout & Services API, and 2 more. Tagged areas include Payments, Payouts, Cross-Border Payments, Currency Conversion, and Marketplace Payments.


  The Payoneer catalog on APIs.io includes 1 JSON-LD context.


  Payoneer''s developer surface includes pricing, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Payoneer Plans Pricing
  plan_count: 2
  slug: payoneer-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Payoneer Rate Limits
  slug: payoneer-rate-limits
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 19.5
      score: 9.7
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 32.6
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 24.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payoneer/payoneer-2026-06-20T191503.png
security:
- kind: domain-security
  name: Payoneer Domain Security
  slug: payoneer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payoneer
tags:
- Payments
- Payouts
- Cross-Border Payments
- Currency Conversion
- Marketplace Payments
- Fintech
- Financial Services
- Mass Payouts
- Checkout
- REST
website: https://www.payoneer.com
---
