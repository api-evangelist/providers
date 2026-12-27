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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://abcmob.com/
- group: operate
  title: ''
  type: Support
  url: https://abcmob.com/contact.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abcmob
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/abc_mob
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/abcmobapp
- group: auth
  href: https://artifacts.apis.io/abcmob/security/abcmob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abcmob-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/abcmob/llms/abcmob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abcmob-llms.txt
coverage:
  checked: '2026-09-05'
  detail: abcmob.com is a five-page static brochure site selling finished mobile apps to businesses — every contract-discovery path (/openapi.json, /swagger.json, /api-docs, /graphql, /api, /apis.json, /llms.txt, /sitemap.xml and all seven /.well-known/ paths on both abcmob.com and www.abcmob.com) returns the site's 404 HTML page, there is no developer, docs or pricing page in the navigation, and no abcMob organization exists on GitHub, npm or PyPI.
  evidence:
  - status: 200
    url: https://abcmob.com/
  - status: 404
    url: https://abcmob.com/openapi.json
  - status: 404
    url: https://abcmob.com/api-docs
  - status: 404
    url: https://abcmob.com/.well-known/api-catalog
  - status: 404
    url: https://abcmob.com/developers.html
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: abcMob is a mobile business application company founded in 2010 and headquartered in Westminster, California. It builds and sells ready-made and custom native business applications for banking, airlines, HRIS, insurance, restaurants, hotels, tourism, universities, gyms, music, sport clubs, brokerage, oil and gas, real estate, retail, agriculture, survey, TV and places of worship. Its stated approach is to write one codebase that is translated to native code per platform (Objective-C on iOS, Java on Android, C on Windows and Linux) and compiled into full native applications, with an HTML5 web view of the same service, so the look, feel and update cadence stay consistent across devices. The company sells finished client/server applications and cloud hosting to businesses; it publishes no public developer program, API reference, or machine-readable contract of any kind.
image: https://abcmob.com/images/logo.png
layout: provider
modified: '2026-09-05'
name: abcMob
nav: Providers
network: true
overview: 'abcMob is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Mobile App, Application Development, and Enterprise Software.


  abcMob''s developer surface includes support, YouTube channel, and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.4
      score: 0.9
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abcmob/abcmob-2026-10-11T092404.png
security:
- kind: domain-security
  name: abcMob Domain Security
  slug: abcmob-domain-security
  summary_line: TLSv1.3
slug: abcmob
tags:
- Company
- Mobile
- Mobile App
- Application Development
- Enterprise Software
- Cross-Platform
- Banking
- Hospitality
- United States
website: https://abcmob.com/
---
