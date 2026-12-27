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
  href: https://artifacts.apis.io/nanolumens/security/nanolumens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanolumens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nanolumens.com/
- group: company
  title: ''
  type: About
  url: https://www.nanolumens.com/about/
- group: other
  title: ''
  type: Products
  url: https://www.nanolumens.com/products/
- group: operate
  title: ''
  type: Support
  url: https://www.nanolumens.com/support/
- group: operate
  title: ''
  type: FAQ
  url: https://www.nanolumens.com/faqs/
- group: company
  title: ''
  type: Blog
  url: https://www.nanolumens.com/blog/
- group: other
  title: ''
  type: Resources
  url: https://www.nanolumens.com/resources/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nanolumens.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nanolumens.com/privacy-policy
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://www.nanolumens.com/service-level-agreement
- group: company
  title: ''
  type: Partners
  url: https://www.nanolumens.com/channel-partners
- group: company
  title: ''
  type: Careers
  url: https://www.nanolumens.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.nanolumens.com/connect-with-us
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/nanolumens_stock/
- group: agent
  href: https://artifacts.apis.io/nanolumens/llms/nanolumens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanolumens-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nanolumens/terms/nanolumens-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nanolumens-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nanolumens/privacy/nanolumens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nanolumens-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nanolumens/eligibility/nanolumens-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nanolumens-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nanolumens/data-license/nanolumens-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nanolumens-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: NanoLumens markets a "JSON REST API" on the NanoSuite product page, and its AWARE production API gateway resolves at api.nanolumens.com (a WSO2 ELB in us-west-2), but there is no public developer portal or reference anywhere on nanolumens.com and the gateway refused every connection on 80/443/8243/9443 — the contract is only available to display owners with an authenticated NanoSuite tenant.
  evidence:
  - status: 200
    url: https://www.nanolumens.com/nanosuite/
  - status: 404
    url: https://www.nanolumens.com/openapi.json
  - status: 404
    url: https://www.nanolumens.com/swagger.json
  - status: 404
    url: https://www.nanolumens.com/llms.txt
  - status: 404
    url: https://www.nanolumens.com/.well-known/agent-card.json
  - status: 0
    url: https://api.nanolumens.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-04'
description: NanoLumens is an American designer and manufacturer of direct-view LED (dvLED) displays and video walls, headquartered in Atlanta, Georgia and founded in 2006 by Rick Cope. It builds fixed and flexible indoor and outdoor displays in custom sizes, shapes and curvatures across the Engage Pro, Engage, NXT, Nixel, NanoPanel 55, Captivate, Performance, CLRVision, CLRVU and NanoBanner product lines, together with Aurora video processing and the NanoSuite display-management software. Its displays are deployed in retail, casinos, higher education, sports and arenas, control rooms, hospitality, themed entertainment, government, corporate and transportation environments. The software side of the business — the AWARE platform and NanoSuite, powered by the ISAAC ecosystem — markets a JSON REST API and webhook-based alerting for remote diagnostics, content scheduling and display-fleet monitoring, but that API is delivered to display owners through an authenticated tenant and has no public
  developer portal, API reference or machine-readable specification.
image: https://www.nanolumens.com/logo.svg
layout: provider
modified: '2026-08-04'
name: NanoLumens
nav: Providers
network: true
overview: 'NanoLumens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Signage, LED Displays, Display Manufacturing, and Audio Visual.


  NanoLumens'' developer surface includes support, FAQ, engineering blog, and 17 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 10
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
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nanolumens/nanolumens-2026-08-07T184621.png
security:
- kind: domain-security
  name: NanoLumens Domain Security
  slug: nanolumens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nanolumens
tags:
- Company
- Digital Signage
- LED Displays
- Display Manufacturing
- Audio Visual
- Digital Out Of Home
- Device Management
- Remote Monitoring
- Hardware
website: https://www.nanolumens.com/
---
