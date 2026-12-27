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
  url: https://www.adasky.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adasky.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adasky.com/privacy-policy/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.adasky.com/contact-us/
- group: company
  title: ''
  type: Newsroom
  url: https://www.adasky.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.adasky.com/join-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adasky
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCiOhA19ovGGIP7_GKBce-pA
- group: auth
  href: https://artifacts.apis.io/adasky/security/adasky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adasky-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/adasky/llms/adasky-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adasky-llms.txt
- group: commercial
  href: https://artifacts.apis.io/adasky/terms/adasky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adasky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adasky/privacy/adasky-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adasky-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adasky/eligibility/adasky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adasky-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adasky/ai-preferences/adasky-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adasky-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adasky/data-license/adasky-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adasky-data-license.yml
coverage:
  checked: '2026-09-07'
  detail: ADASKY sells an LWIR thermal camera whose perception software ships embedded in the hardware under OEM engagement, and its entire web presence is a 17-page WordPress marketing site with no /developers, /docs, /api or /graphql path, no api./docs./developer. subdomain (nine developer-shaped labels all NXDOMAIN), an empty GitHub organization (github.com/ADASKY, 0 public repositories since 2016), zero packages on npm, PyPI or crates.io, and all seven RFC 8615 well-known paths 404 on both www.adasky.com and adasky.com — the only machine-readable endpoint on the domain is WordPress core's own /wp-json/, which is the CMS and not an Adasky product API.
  evidence:
  - status: 404
    url: https://www.adasky.com/developers
  - status: 404
    url: https://www.adasky.com/openapi.json
  - status: 404
    url: https://www.adasky.com/graphql
  - status: 404
    url: https://www.adasky.com/llms.txt
  - status: 404
    url: https://www.adasky.com/.well-known/api-catalog
  - status: 404
    url: https://www.adasky.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/ADASKY/repos
  - status: 200
    url: https://www.adasky.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-09-07'
description: ADASKY (Adasky Ltd.) is an Israeli automotive sensor company founded in January 2016 and headquartered in Yokneam, Israel, that develops and manufactures automotive-grade long-wave infrared (LWIR) thermal imaging cameras and the perception software that runs on them. Its flagship product, Viper, is a compact solid-state shutterless thermal camera with 50mK sensitivity, object detection to about 300 metres and living-being classification beyond 200 metres, sold into ADAS and autonomous-vehicle programs for pedestrian, cyclist and wildlife detection, free-space detection and automatic emergency braking in darkness, glare and fog. A second line, SharpVision, serves intelligent transportation, V2X and smart-city infrastructure. ADASKY publishes no developer program, API reference, SDK or machine-readable specification; its software ships embedded in the camera under commercial OEM engagement.
image: https://www.adasky.com/wp-content/themes/adasky-v3/images/logo-header.png
layout: provider
modified: '2026-09-07'
name: Adasky
nav: Providers
network: true
overview: 'Adasky is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Thermal Imaging, Sensors, and ADAS.


  Adasky''s developer surface includes YouTube channel and 14 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.47
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adasky/adasky-2026-10-11T092746.png
security:
- kind: domain-security
  name: Adasky Domain Security
  slug: adasky-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adasky
tags:
- Company
- Automotive
- Thermal Imaging
- Sensors
- ADAS
- Autonomous Vehicles
- Computer Vision
- Smart Cities
- Hardware
- Israel
website: https://www.adasky.com/
---
