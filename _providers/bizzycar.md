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
  url: https://www.bizzycar.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/bizzycar/security/bizzycar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizzycar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bizzycar.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bizzycar.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.bizzycar.com/support
- group: start
  title: ''
  type: Login
  url: https://www.portal.bizzycar.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bizzycar.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bizzycar.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bizzycar
- group: agent
  href: https://artifacts.apis.io/bizzycar/llms/bizzycar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bizzycar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bizzycar/terms/bizzycar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bizzycar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bizzycar/privacy/bizzycar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bizzycar-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bizzycar/data-license/bizzycar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bizzycar-data-license.yml
coverage:
  checked: '2026-08-07'
  detail: api.bizzycar.com is live but is BizzyCar's own application backend, not a product — every contract path (/openapi.json, /swagger.json, /api-docs, /graphql) returns the app's Rails JSON 404 envelope, none of the 238 URLs in the sitemap is a developer, docs or API page, and there is no bizzycar GitHub org or package on any registry; BizzyCar sells the DMS connectors it consumes, not an API it exposes.
  evidence:
  - status: 404
    url: https://api.bizzycar.com/openapi.json
  - status: 404
    url: https://api.bizzycar.com/graphql
  - status: 200
    url: https://www.bizzycar.com/sitemap.xml
  - status: 404
    url: https://api.github.com/orgs/bizzycar
  reason: no-developer-program
  state: none
created: '2026-08-07'
description: 'BizzyCar is a B2B SaaS platform for automotive dealerships that automates service recall management, customer outreach and mobile service. Founded in 2018 and headquartered in Saint Peters, Missouri, the company ingests VIN-level open-recall data from OEM partners, matches it against a dealer''s market area and DMS records, then uses AI-driven outreach (SMS, email, voice) to book service appointments and dispatch mobile service vans. Products include Recall Outreach, Recall Scout, Recall Radar, Service Engine, Mobile Service and Fleet IQ. BizzyCar is primarily an API *consumer* rather than an API producer: it ships pre-built connectors into dealer management systems (Dealertrack, DMS Plus, Open/Mate, Asbury, PBS, Tekion, Fortellis, Reynolds & Reynolds) and service schedulers (Xtime, TCC, DealerFX, Affinitiv, Update Promise), but publishes no public developer program, API reference or machine-readable contract of its own.'
image: https://www.bizzycar.com/hubfs/1.%201200x630.png
layout: provider
modified: '2026-10-06'
name: BizzyCar
nav: Providers
network: true
overview: 'BizzyCar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Recall Management, Dealership, and Mobile Service.


  BizzyCar''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/bizzycar/bizzycar-2026-08-07T162605.png
security:
- kind: domain-security
  name: BizzyCar Domain Security
  slug: bizzycar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bizzycar
tags:
- Company
- Automotive
- Recall Management
- Dealership
- Mobile Service
- Vehicle Service
- Fleet Management
- Scheduling
- Software-as-a-Service
website: https://www.bizzycar.com/
---
