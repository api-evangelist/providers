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
- group: company
  title: ''
  type: Website
  url: https://www.displai.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.displai.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.displai.ai/
- group: start
  title: ''
  type: Login
  url: https://dash.displai.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.displai.ai/book-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.displai.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.displai.ai/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/raydiant/security/raydiant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raydiant-domain-security.yml
created: '2026-07-17'
description: Raydiant is a digital signage and in-location experience management platform for brick-and-mortar businesses, now operating under the Displai brand (raydiant.com redirects to displai.ai). The platform lets restaurants, retail stores, hospitality venues, commercial buildings, and schools manage branded content across networks of screens and kiosks from a central cloud dashboard. Core products include Displai Signage (multi-location content management), Displai Engage (employee engagement and gamification), Displai InSight (AI foot traffic and visitor analytics), and self-service ordering kiosks integrated with point-of-sale systems. Customers include Chick-fil-A, Macy's, Toyota, T-Mobile, and Red Bull. It runs a production cloud API at api.raydiant.com / api.displai.ai, but that surface is not publicly documented — there is no public developer portal, OpenAPI specification, SDK, or API reference. Originally added to the API Evangelist network as a Bloomberg Beta portfolio lead.
image: https://srcdisplai.wpenginepowered.com/wp-content/uploads/2025/04/homepage-hero.webp
layout: provider
modified: '2026-07-20'
name: Raydiant
nav: Providers
network: true
overview: 'Raydiant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Signage, In-Location Experience, Retail Technology, and Restaurant Technology.


  Raydiant''s developer surface includes engineering blog, support, signup flow, and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/raydiant/raydiant-2026-09-02T152926.png
security:
- kind: domain-security
  name: Raydiant Domain Security
  slug: raydiant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raydiant
tags:
- Company
- Digital Signage
- In-Location Experience
- Retail Technology
- Restaurant Technology
- Kiosk
- Content Management
- Employee Engagement
- Location Analytics
website: https://www.displai.ai/
---
