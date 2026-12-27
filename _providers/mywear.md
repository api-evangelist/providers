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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mywear/security/mywear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mywear-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.vpersonalize.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.vpersonalize.com
- group: agent
  href: https://artifacts.apis.io/mywear/llms/mywear-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mywear-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://vpersonalize.wordpress.com
- group: operate
  title: ''
  type: Support
  url: https://www.vpersonalize.com/contact-us.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vpersonalize.com/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vpersonalize.com/privacy-policy.html
- group: commercial
  href: https://artifacts.apis.io/mywear/terms/mywear-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mywear-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/mywear/ai-preferences/mywear-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mywear-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mywear/data-license/mywear-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mywear-data-license.yml
created: '2026-07-17'
description: 'MyWear (operating as vPersonalize Inc.) is a Houston, Texas based, Accel-backed software company founded in 2014 that provides a cloud platform for on-demand apparel manufacturing and mass customization. Its integrated toolset spans the full production lifecycle: a 3D product customizer and 3D uniform builder for real-time design, an online pattern-making CAD with automated size grading, web-to-print and print-layout automation with color management (PANTONE, CMYK, custom SPOT), an automated catalog builder, e-commerce storefront integration, and order and factory management across multiple suppliers. The company holds six US patents covering its automation and pattern-generation technology and targets apparel brands, sportswear makers, and print-on-demand operators. The public surface is a marketing and product site (vpersonalize.com); no public developer portal, API reference, or OpenAPI definition is published as of this enrichment pass.'
image: https://www.vpersonalize.com/images/logo.png
layout: provider
modified: '2026-10-06'
name: MyWear
nav: Providers
network: true
overview: 'MyWear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Apparel, Manufacturing, and Customization.


  MyWear''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mywear/mywear-2026-08-07T184551.png
security:
- kind: domain-security
  name: MyWear Domain Security
  slug: mywear-domain-security
  summary_line: TLSv1.2 · DMARC
slug: mywear
tags:
- Company
- Consumer
- Apparel
- Manufacturing
- Customization
- Print on Demand
- E-Commerce
- Fashion
website: https://www.vpersonalize.com
---
