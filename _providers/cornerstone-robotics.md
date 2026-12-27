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
  type: Blog
  url: https://www.csrbtx.com/news
- group: auth
  href: https://artifacts.apis.io/cornerstone-robotics/security/cornerstone-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cornerstone-robotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cornerstone-robotics/llms/cornerstone-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cornerstone-robotics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.csrbtx.com/
- group: company
  title: English site
  type: Website
  url: https://en.csrbtx.com/
- group: company
  title: ''
  type: About
  url: https://en.csrbtx.com/about-us
- group: other
  title: Sentire Endoscopic Surgical System
  type: Product
  url: https://en.csrbtx.com/sentire
- group: operate
  title: ''
  type: Support
  url: https://en.csrbtx.com/contact-us
- group: company
  title: ''
  type: News
  url: https://en.csrbtx.com/news
- group: operate
  title: ''
  type: PressRelease
  url: https://en.csrbtx.com/press-release
- group: other
  title: ''
  type: Events
  url: https://en.csrbtx.com/events
- group: company
  title: ''
  type: Careers
  url: https://en.csrbtx.com/join-us
- group: learn
  title: Professional Education
  type: Training
  url: https://en.csrbtx.com/professional-education
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CornerstoneRobotics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cornerstone-robotics-limited/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://en.csrbtx.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.csrbtx.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://en.csrbtx.com/cookies-policy
- group: other
  title: ''
  type: WhistleblowingPolicy
  url: https://en.csrbtx.com/whistleblowing-policy
- group: other
  title: ''
  type: SiteMap
  url: https://en.csrbtx.com/sitemap
coverage:
  checked: '2026-08-11'
  detail: Cornerstone Robotics sells the Sentire endoscopic surgical robot as a regulated physical medical device — the whole 41-page csrbtx.com sitemap is product, clinical, news, careers and policy pages with no developer section, and api/developer/docs/portal subdomains do not resolve at all.
  evidence:
  - status: 200
    url: https://en.csrbtx.com/sitemap.xml
  - status: 500
    url: https://en.csrbtx.com/openapi.json
  - status: 404
    url: https://en.csrbtx.com/api-docs
  - status: 404
    url: https://en.csrbtx.com/graphql
  - status: 500
    url: https://en.csrbtx.com/.well-known/agent-card.json
  - status: 404
    url: https://en.csrbtx.com/.well-known/api-catalog
  - status: 200
    url: https://api.github.com/orgs/CornerstoneRobotics
  reason: no-developer-program
  state: none
created: '2026-08-11'
description: 'Cornerstone Robotics (CSR) is a Hong Kong-headquartered surgical robotics manufacturer founded in 2019 at Hong Kong Science Park, building the Sentire Endoscopic Surgical System (C1000) — a multi-specialty, minimally invasive robot-assisted surgery platform developed entirely in-house and indicated for general surgery, gynecology, thoracic and urology. The Sentire system has received regulatory clearance in China (NMPA), the European Union and Singapore, and has completed multicenter clinical trials in China and the United Kingdom. The company operates three global R&D hubs, six business centers and a 30,000 square meter manufacturing facility, and sells a regulated physical medical device rather than software: it publishes no developer portal, no public API, no SDKs and no machine-readable specifications.'
image: https://en.csrbtx.com/static/home/svg/LOGO.svg
layout: provider
modified: '2026-10-06'
name: Cornerstone Robotics
nav: Providers
network: true
overview: 'Cornerstone Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Surgical Robotics, Medical Devices, and Healthcare.


  Cornerstone Robotics'' developer surface includes engineering blog, support, product news, training material, and 16 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cornerstone-robotics/cornerstone-robotics-2026-09-02T145157.png
security:
- kind: domain-security
  name: Cornerstone Robotics Domain Security
  slug: cornerstone-robotics-domain-security
  summary_line: TLSv1.3
slug: cornerstone-robotics
tags:
- Company
- Robotics
- Surgical Robotics
- Medical Devices
- Healthcare
- Health
- Medical Technology
- Minimally Invasive Surgery
- Hong Kong
- Manufacturing
website: https://www.csrbtx.com/
---
