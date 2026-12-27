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
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.nuorder.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.nuorder.com
- group: company
  title: ''
  type: Blog
  url: https://blog.nuorder.com/
- group: operate
  title: ''
  type: Support
  url: https://learning-support.nuorder.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpdesk.nuorder.com/hc/en-us/
- group: start
  title: ''
  type: Login
  url: https://app.nuorder.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nuorder.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lightspeedhq.com/legal/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/nuorder/security/nuorder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuorder-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nuorder/well-known/nuorder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuorder-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nuorder/llms/nuorder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuorder-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nuorder/terms/nuorder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nuorder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nuorder/eligibility/nuorder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nuorder-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nuorder/data-license/nuorder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nuorder-data-license.yml
created: '2026-07-17'
description: NuORDER by Lightspeed is a global B2B commerce platform for wholesale buying and selling between brands and retailers. It combines a fully-branded wholesale eCommerce storefront with account-specific pricing and discounts, an Assortments planning tool for data-driven buying and reduced markdowns, and a Marketplace that connects buyers to 3,000+ brands across fashion, footwear, and apparel. NuORDER exposes a partner-gated REST API at api.nuorder.com for syncing products, orders, catalogs, and customer data with ERP, PIM, and other commerce systems. Acquired by Lightspeed in 2021, it is used by brands including Arc'teryx, Kendra Scott, TOMS, Barbour, and Canada Goose.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuorder.png
layout: provider
modified: '2026-10-06'
name: NuORDER
nav: Providers
network: true
overview: 'NuORDER is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, B2B Commerce, Wholesale, and E-Commerce.


  NuORDER''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nuorder/nuorder-2026-08-07T185743.png
security:
- kind: domain-security
  name: NuORDER Domain Security
  slug: nuorder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuorder
tags:
- Company
- Enterprise
- B2B Commerce
- Wholesale
- E-Commerce
- Retail
- Fashion
- Order Management
- Marketplace
website: https://www.nuorder.com
---
