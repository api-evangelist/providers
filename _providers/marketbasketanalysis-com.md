---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/marketbasketanalysis-com/plans/marketbasketanalysis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketbasketanalysis-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/marketbasketanalysis-com/authentication/marketbasketanalysis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketbasketanalysis-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/marketbasketanalysis-com/llms/marketbasketanalysis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketbasketanalysis-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/marketbasketanalysis-com/well-known/marketbasketanalysis-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marketbasketanalysis-com-security.txt
- group: auth
  href: https://artifacts.apis.io/marketbasketanalysis-com/well-known/marketbasketanalysis-com-marketbasketanalysis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marketbasketanalysis-com-marketbasketanalysis-security.txt
- group: agent
  href: https://artifacts.apis.io/marketbasketanalysis-com/well-known/marketbasketanalysis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketbasketanalysis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketbasketanalysis-com/hosts/marketbasketanalysis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketbasketanalysis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketbasketanalysis-com/vendors/marketbasketanalysis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketbasketanalysis-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.marketbasketanalysis.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.marketbasketanalysis.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.marketbasketanalysis.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.marketbasketanalysis.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/marketbasketanalysis-com/security/marketbasketanalysis-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marketbasketanalysis-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketbasketanalysis-com/security/marketbasketanalysis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketbasketanalysis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketbasketanalysis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.marketbasketanalysis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.marketbasketanalysis.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.marketbasketanalysis.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marketbasketanalysis.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marketbasketanalysis.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marketbasketanalysis.com/privacy
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite public API reference pages.
  evidence:
  - status: 200
    url: https://www.marketbasketanalysis.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: MarketBasketAnalysis provides a SaaS solution that analyzes e‑commerce order data to identify product bundles that generate the highest profit. It ranks frequently bought together items, creates real bundle SKUs, and displays the profit earned, helping merchants increase average order value. The platform integrates with Shopify, BigCommerce, WooCommerce, and Magento, offering both a free tier and a Plus plan starting at $29 per month.
image: https://www.marketbasketanalysis.com/opengraph-image?baf77028f9e52f59
layout: provider
modified: '2026-11-17'
name: MarketBasketAnalysis
nav: Providers
network: true
overview: 'MarketBasketAnalysis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Upsell, Shopify, BigCommerce, WooCommerce, and Magento.


  MarketBasketAnalysis'' developer surface includes authentication, changelog, getting-started guide, documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: MarketBasketAnalysis Plans Pricing
  plan_count: 4
  slug: marketbasketanalysis-com-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 29.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marketbasketanalysis-com/marketbasketanalysis-com-2026-12-08T230138.png
security:
- kind: authentication
  name: MarketBasketAnalysis Authentication
  slug: marketbasketanalysis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MarketBasketAnalysis Domain Security
  slug: marketbasketanalysis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MarketBasketAnalysis Vulnerability Disclosure
  slug: marketbasketanalysis-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: marketbasketanalysis-com
tags:
- Upsell
- Shopify
- BigCommerce
- WooCommerce
- Magento
website: https://marketbasketanalysis.com/
---
