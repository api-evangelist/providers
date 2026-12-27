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
  href: https://artifacts.apis.io/stellapps/security/stellapps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellapps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellapps.com
- group: agent
  href: https://artifacts.apis.io/stellapps/llms/stellapps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellapps-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.stellapps.com/news-events/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.stellapps.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.stellapps.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stellapps.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.smartmoo.com/cas/login
- group: other
  title: ''
  type: Whitepapers
  url: https://www.stellapps.com/whitepapers/
- group: company
  title: ''
  type: Careers
  url: https://www.stellapps.com/career/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/stellapps
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/stellapps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stellapps-technologies-private-limited/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCBUXSFZYjCVJdeR1EjfzNLA
- group: other
  href: https://artifacts.apis.io/stellapps/privacy/stellapps-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stellapps-privacy-policy.yml
created: '2026-07-17'
description: Stellapps is an end-to-end dairy technology company from Bangalore, India (IIT Madras incubated, founded 2011) that digitizes milk production, milk procurement, and cold-chain management through its SmartMoo full-stack IoT platform. Sensors in milking systems, animal wearables, chilling equipment, and procurement peripherals stream data to the SmartMoo Big Data Cloud for analytics and machine learning serving dairy farmers, cooperatives, and processors, with applications including mooON herd management, smartAMCU and smartCC milk procurement, ConTrak cold-chain monitoring, mooFlow ERP, and mooPay financial services. Stellapps publishes no public developer portal, API documentation, or SDKs; the SmartMoo platform is accessed through hosted applications behind CAS single sign-on.
image: https://www.stellapps.com/wp-content/themes/stellapps/images/favicon/apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: Stellapps
nav: Providers
network: true
overview: 'Stellapps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dairy, IoT, Agriculture, and Supply Chain.


  Stellapps'' developer surface includes engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stellapps/stellapps-2026-10-11T130409.png
security:
- kind: domain-security
  name: Stellapps Domain Security
  slug: stellapps-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stellapps
tags:
- Company
- Dairy
- IoT
- Agriculture
- Supply Chain
- Cold Chain
- Herd Management
- Milk Procurement
- Machine Learning
- India
website: https://stellapps.com
---
