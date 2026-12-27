---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://hosta.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.elaraspatial.ai/ — a different registrable domain (hosta.ai -> elaraspatial.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://hosta.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hosta-api.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hosta-api.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://hosta.ai/configurable-apis/
- group: commercial
  title: ''
  type: Pricing
  url: https://hosta.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://hosta.ai/support/
- group: company
  title: ''
  type: Blog
  url: https://hosta.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://hosta.ai/blog/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hosta.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hosta.ai/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://hosta.ai/request-demo/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hosta-ai/
- group: agent
  href: https://artifacts.apis.io/hosta-ai/llms/hosta-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hosta-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/hosta-ai/security/hosta-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hosta-ai-domain-security.yml
created: '2026-07-17'
description: Hosta a.i. is an AI-powered remote property assessment platform that turns ordinary photographs from any camera into precise measurements, detailed floor plans, material classifications, condition assessments, and bills of materials. Using patented AI spatial and material analytics, Hosta automates onsite property analysis without specialized equipment or site visits, and exposes these capabilities through configurable APIs so insurers, appraisers, inspectors, contractors, property managers, home-improvement platforms, and furniture retailers can embed remote assessment into their existing workflows and systems. Founded in 2020 and headquartered in Cambridge, Massachusetts, Hosta is a Techstars- and Eclipse-backed company operating on a secure AWS cloud platform with PII filtering protections.
image: https://hosta.ai/wp-content/uploads/2023/09/Automation-Edition-Icon.png
layout: provider
modified: '2026-07-19'
name: Hosta a.i.
nav: Providers
network: true
overview: 'Hosta a.i. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Artificial Intelligence, Computer Vision, and Property Assessment.


  Hosta a.i.''s developer surface includes documentation, API reference, pricing, support, engineering blog, signup flow, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 16.6
      score: 8.1
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hosta-ai/hosta-ai-2026-07-25T221440.png
security:
- kind: domain-security
  name: Hosta a.i. Domain Security
  slug: hosta-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hosta-ai
tags:
- Company
- PropTech
- Artificial Intelligence
- Computer Vision
- Property Assessment
- Insurance
- Construction
- Real Estate
- Spatial Analytics
website: https://hosta.ai/
---
