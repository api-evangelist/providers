---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - scopes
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://artofsport.com
- group: start
  title: ''
  type: Login
  url: https://artofsport.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artofsport.com/policies/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://artofsport.com/blogs/news
- group: agent
  href: https://artifacts.apis.io/artofsport/well-known/artofsport-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artofsport-well-known.yml
- group: other
  href: https://artifacts.apis.io/artofsport/well-known/artofsport-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/artofsport-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/artofsport/scopes/artofsport-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/artofsport-scopes.yml
- group: auth
  href: https://artifacts.apis.io/artofsport/security/artofsport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artofsport-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/artofsport/terms/artofsport-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artofsport-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artofsport/eligibility/artofsport-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artofsport-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/artofsport/ai-preferences/artofsport-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/artofsport-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/artofsport/data-license/artofsport-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/artofsport-data-license.yml
created: '2026-07-17'
description: Art of Sport is a consumer personal-care brand offering a complete line of daily body and skin care products made for athletes, including aluminum-free deodorant, antiperspirant, charcoal shampoo and body wash, bar soap, sunscreen, and hair care. Products are formulated with high-performance skincare science, fresh scents, clean formulas, and natural botanical ingredients. The company sells direct-to-consumer through a Shopify-powered e-commerce storefront at artofsport.com as well as retail distribution. It was surfaced in the API Evangelist network as a portfolio company of Lightspeed Venture Partners. Art of Sport does not publish a first-party developer API; its only machine surface is the Shopify Customer Accounts OpenID Connect / OAuth authorization server exposed at the storefront host.
image: https://artofsport.com/cdn/shop/files/Homepage_Shower.jpg?v=1708036395
layout: provider
modified: '2026-07-18'
name: Artofsport
nav: Providers
network: true
overview: 'Artofsport is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Personal Care, Skincare, and Body Care.


  Artofsport''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 28
scopes:
- name: Artofsport Scopes
  scope_count: 4
  slug: artofsport-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artofsport/artofsport-2026-08-07T161744.png
security:
- kind: domain-security
  name: Artofsport Domain Security
  slug: artofsport-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: artofsport
tags:
- Company
- Consumer Packaged Goods
- Personal Care
- Skincare
- Body Care
- Athletics
- Direct to Consumer
- E-Commerce
- Shopify
website: https://artofsport.com
---
