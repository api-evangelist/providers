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
  url: https://xocean.com/
- group: company
  title: ''
  type: About
  url: https://xocean.com/company/
- group: other
  title: ''
  type: Features
  url: https://xocean.com/technology/
- group: other
  title: ''
  type: Services
  url: https://xocean.com/data-as-a-service/
- group: other
  title: ''
  type: Solutions
  url: https://xocean.com/industries/
- group: company
  title: ''
  type: Careers
  url: https://xocean.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://xocean.com/contact/
- group: operate
  title: ''
  type: Support
  url: https://xocean.com/contact/
- group: operate
  title: ''
  type: ContactUs
  url: https://xocean.com/imprint/
- group: company
  title: ''
  type: BlogFeed
  url: https://xocean.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xocean.com/terms-and-conditions/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://xocean.com/disclaimer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xocean.com/privacy-statement-eu-2/
- group: commercial
  title: ''
  type: Privacy
  url: https://xocean.com/cookie-policy-eu-2/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://xocean.com/supplier-code-of-conduct/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xocean/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/xoceansocial
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/xoceansocial/
- group: auth
  href: https://artifacts.apis.io/xocean/security/xocean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xocean-domain-security.yml
- group: build
  href: https://artifacts.apis.io/xocean/packages/xocean-packages.yml
  title: ''
  type: Packages
  url: packages/xocean-packages.yml
- group: agent
  href: https://artifacts.apis.io/xocean/llms/xocean-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xocean-llms.txt
- group: commercial
  href: https://artifacts.apis.io/xocean/terms/xocean-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xocean-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xocean/privacy/xocean-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xocean-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xocean/eligibility/xocean-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xocean-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xocean/ai-preferences/xocean-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xocean-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xocean/data-license/xocean-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xocean-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: XOCEAN sells ocean survey data as contracted project deliverables rather than as a programmable product — xocean.com is a 22-page WordPress marketing site with no /developers, /api or /docs section, api./docs./developer.xocean.com do not exist in DNS, there is no xocean GitHub organization, and the only machine-readable surface on the domain is the CMS's own stock /wp-json/ REST root; the CyberDeck cloud platform named on the technology page is the internal console XOCEAN's own pilots use to fly the USVs, not a customer-facing API.
  evidence:
  - status: 404
    url: https://xocean.com/openapi.json
  - status: 404
    url: https://xocean.com/llms.txt
  - status: 404
    url: https://xocean.com/.well-known/agent-card.json
  - status: 404
    url: https://xocean.com/.well-known/api-catalog
  - status: 404
    url: https://api.github.com/orgs/xocean
  - status: 200
    url: https://xocean.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-09-04'
description: XOCEAN is an Irish ocean-data company, founded in 2017 and headquartered at the Rathcor Technical Centre in Co. Louth, Ireland, with offices in the UK, US, Canada, Norway and Australia and over 240 staff. It collects turnkey marine data using a fleet of low-carbon Uncrewed Surface Vessels (USVs) piloted over satellite from onshore operations centres, carrying multibeam echosounder, sub-bottom profiler, side-scan sonar, magnetometer and USBL payloads for seabed mapping, geophysical survey and environmental monitoring. Its customers are offshore wind developers, subsea cable operators, national hydrographic offices, oil and gas operators and carbon capture and storage projects, and its proprietary CyberDeck cloud environment monitors and controls the fleet in real time. XOCEAN sells survey data as a service — project deliverables, not a programmable product — and publishes no public API, developer portal, SDK or machine-readable contract of any kind.
image: https://xocean.com/wp-content/uploads/2023/01/icon.png
layout: provider
modified: '2026-09-04'
name: XOCEAN
nav: Providers
network: true
overview: 'XOCEAN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ocean Data, Marine Survey, Hydrography, and Uncrewed Surface Vessels.


  XOCEAN''s developer surface includes support, privacy policy, and 24 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/xocean/xocean-2026-10-11T195811.png
security:
- kind: domain-security
  name: XOCEAN Domain Security
  slug: xocean-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xocean
tags:
- Company
- Ocean Data
- Marine Survey
- Hydrography
- Uncrewed Surface Vessels
- Marine Robotics
- Offshore Wind
- Seabed Mapping
- Bathymetry
- Geospatial
- Environmental Monitoring
- Subsea Cables
- Carbon Capture and Storage
- Blue Economy
- Ireland
website: https://xocean.com/
---
