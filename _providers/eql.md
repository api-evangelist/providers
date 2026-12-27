---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/eql/security/eql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eql.com/
- group: start
  title: ''
  type: Portal
  url: https://portal.eql.com/
- group: start
  title: ''
  type: Login
  url: https://portal.eql.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eql.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.eql.com/news
- group: operate
  title: ''
  type: Support
  url: https://support.eql.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vault.pactsafe.io/s/762ea5a7-e5e0-43bd-a023-6de504198d51/sjgeaocwel.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eql.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.eql.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://eql.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://www.eql.com/legal/responsible-disclosure-policy
- group: other
  title: ''
  type: ShopifyApp
  url: https://apps.shopify.com/eql-launches
- group: agent
  href: https://artifacts.apis.io/eql/llms/eql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eql-llms.txt
- group: design
  href: https://artifacts.apis.io/eql/conformance/eql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eql-conformance.yml
- group: auth
  href: https://artifacts.apis.io/eql/security/eql-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eql-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/eql/terms/eql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eql-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eql/eligibility/eql-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eql-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eql/ai-preferences/eql-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eql-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eql/data-license/eql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eql-data-license.yml
created: '2026-07-17'
description: EQL is the infrastructure behind fair launches for high-demand, limited-supply products — sneakers, collectibles, art, coins, alcohol, trading cards, and brand collaborations. Every EQL launch is certified Run Fair®, combining bot mitigation, resilient infrastructure, and fair allocation to put products in the hands of genuine fans instead of bots and resellers. The platform serves brands and retailers who run launches (including a native Shopify app) and the fans who enter for a shot at products, providing queue-free entry, real-time launch data, payment capture, audience/allocation controls, and secondary-sale opportunities. Brands running launches on EQL include Nike, Crocs, Funko, Foot Locker, Undefeated, and Stanley. EQL is based in Melbourne, Australia.
image: https://cdn.prod.website-files.com/6899a9ebdcf39f5ff0aa276d/68e67286cfc4d1e0d8c16aa7_app-icon.png
layout: provider
modified: '2026-07-19'
name: EQL
nav: Providers
network: true
overview: 'EQL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Product Launches, and Bot Mitigation.


  EQL''s developer surface includes developer portal, pricing, engineering blog, support, and 16 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 22.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 24.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eql/eql-2026-07-25T213535.png
security:
- kind: domain-security
  name: EQL Domain Security
  slug: eql-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EQL Vulnerability Disclosure
  slug: eql-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: EQL Trust Center
  slug: eql-trust-center
  summary_line: SOC 2 Type 2, PCI DSS, ISO 27001
slug: eql
tags:
- Company
- Commerce
- E-Commerce
- Product Launches
- Bot Mitigation
- Fraud Prevention
- Retail
- Shopify
- Queue Management
- Fair Allocation
website: https://www.eql.com/
---
