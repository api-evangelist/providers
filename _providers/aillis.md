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
  href: https://artifacts.apis.io/aillis/security/aillis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aillis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aillis.jp/
- group: company
  title: ''
  type: Blog
  url: https://aillis.jp/en/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aillis.jp/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://aillis.jp/en/contact
- group: other
  title: ''
  type: Solutions
  url: https://nodoca.aillis.jp/
- group: company
  title: ''
  type: About
  url: https://aillis.jp/about
- group: company
  title: ''
  type: Careers
  url: https://aillis.jp/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aillis-inc/
- group: other
  href: https://artifacts.apis.io/aillis/privacy/aillis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aillis-privacy-policy.yml
coverage:
  checked: '2026-09-14'
  detail: Aillis ships nodoca as a finished AI medical device to Japanese clinics, not as a platform — its entire web presence is a STUDIO-built marketing site whose sitemap lists only about, technology, news, careers, privacy, presskit and contact, with no developer, API or docs path anywhere, and contract discovery against aillis.jp, www.aillis.jp and nodoca.aillis.jp found no OpenAPI, GraphQL, MCP, agent card, llms.txt or .well-known document.
  evidence:
  - status: 200
    url: https://aillis.jp/sitemap-static.xml
  - status: 200
    url: https://aillis.jp/openapi.json
  - status: 404
    url: https://nodoca.aillis.jp/openapi.json
  - status: 404
    url: https://nodoca.aillis.jp/.well-known/agent-card.json
  - status: 200
    url: https://aillis.jp/bogus-does-not-exist-xyz
  reason: no-developer-program
  state: none
created: '2026-09-14'
description: 'Aillis, Inc. (アイリス株式会社) is a Tokyo-based medical technology company founded in 2017 that applies machine learning to the diagnosis of infectious disease. Its flagship product, nodoca, is an AI-equipped pharyngeal camera cleared in Japan as an AI-based new medical device for influenza screening: it photographs the posterior pharyngeal wall, detects influenza follicles in the image, and combines those findings with body temperature and reported symptoms to support a physician''s diagnosis. nodoca is sold to clinics and hospitals as a finished end-user medical device; Aillis publishes no public developer portal, API reference, SDK or machine-readable contract of any kind, and its corporate site is a marketing site built on the STUDIO no-code platform.'
image: https://storage.googleapis.com/production-os-assets/assets/b6fd5289-9033-4b4c-8983-676f44998135
layout: provider
modified: '2026-09-14'
name: Aillis
nav: Providers
network: true
overview: 'Aillis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Artificial Intelligence, and Machine Learning.


  Aillis'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aillis/aillis-2026-10-11T093315.png
security:
- kind: domain-security
  name: Aillis Domain Security
  slug: aillis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aillis
tags:
- Company
- Healthcare
- Medical Devices
- Artificial Intelligence
- Machine Learning
- Diagnostics
- Medical Imaging
- Japan
website: https://aillis.jp/
---
