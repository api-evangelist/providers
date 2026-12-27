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
  type: BlogRSS
  url: https://archive.gatik.ai/news/feed/
- group: auth
  href: https://artifacts.apis.io/gatik/security/gatik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gatik.ai/
- group: company
  title: ''
  type: About
  url: https://archive.gatik.ai/about/
- group: company
  title: ''
  type: Blog
  url: https://archive.gatik.ai/news/blog/
- group: company
  title: ''
  type: News
  url: https://archive.gatik.ai/news/
- group: company
  title: ''
  type: Careers
  url: https://archive.gatik.ai/careers/
- group: operate
  title: ''
  type: Contact
  url: https://archive.gatik.ai/deliver-with-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://archive.gatik.ai/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://archive.gatik.ai/cookie-policy/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://archive.gatik.ai/legal-code-of-business-conduct-and-ethical-behavior/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gatik_ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Gatik_AI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@gatik_ai
- group: agent
  href: https://artifacts.apis.io/gatik/llms/gatik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gatik-llms.txt
- group: other
  href: https://artifacts.apis.io/gatik/privacy/gatik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gatik-privacy-policy.yml
created: '2026-08-04'
description: 'Gatik is an autonomous trucking company founded in 2017 by Gautam Narang, Arjun Narang and Apeksha Kumavat, headquartered in Silicon Valley, California. Gatik builds and operates the Gatik Driver, an SAE Level 4 autonomy system purpose-built for the middle mile: short-haul, repeatable freight routes between distribution centers, dark stores and retail endpoints. Gatik runs driverless medium-duty box trucks in commercial service for Fortune 50 retailers and grocers including Walmart, Loblaw, Kroger, Tyson Foods, Pitney Bowes and PepsiCo, across Texas, Arkansas, Arizona, Ontario and other North American markets. The company partners with Isuzu, Ryder, Goodyear and NVIDIA, runs the Gatik Arena simulation platform, and publishes no public developer API, OpenAPI specification, SDK or developer portal — its surface is a corporate marketing site plus a legacy archive site carrying about, safety, news, careers and legal pages.'
image: https://gatik.ai/assets/images/gatik-autonomous-freight-truck-og.jpg
layout: provider
modified: '2026-10-06'
name: Gatik
nav: Providers
network: true
overview: 'Gatik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Autonomous Trucking, Logistics, and Freight.


  Gatik''s developer surface includes engineering blog, product news, YouTube channel, and 13 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gatik/gatik-2026-08-07T165541.png
security:
- kind: domain-security
  name: Gatik Domain Security
  slug: gatik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gatik
tags:
- Company
- Autonomous Vehicles
- Autonomous Trucking
- Logistics
- Freight
- Middle Mile
- Supply Chain
- Transportation
- Robotics
- Artificial Intelligence
website: https://gatik.ai/
---
