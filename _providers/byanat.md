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
  url: https://www.byanat.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.byanat.ai/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/byanat/security/byanat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byanat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://byanat.ai
- group: company
  title: ''
  type: Blog
  url: https://byanat.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://byanat.ai/company/contact-us
- group: agent
  href: https://artifacts.apis.io/byanat/llms/byanat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/byanat-llms.txt
created: '2026-07-17'
description: Byanat is an Oman-based, award-winning AI company offering a unified platform for optimizing digital infrastructure across telecommunications networks and data centers. The platform pairs system-wide visibility with custom-tailored automation to scale operations, ensure compliance, and promote sustainability, an approach the company frames as "Infrastructure 4.0." Its product families span mobile network solutions (site management, degradation detection, auto-discovery, performance analytics), data centre solutions (predictive analytics, capacity forecasting, energy management, infrastructure monitoring), and an API and integration layer for cross-platform connectivity and AI-powered workflow automation. Byanat is a portfolio company of 500 Global and was added to the API Evangelist network for enrichment. The company does not currently publish a public developer portal, OpenAPI specification, or API reference; its API and integration capability is delivered as a managed product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/byanat.png
layout: provider
modified: '2026-10-06'
name: Byanat
nav: Providers
network: true
overview: 'Byanat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Telecommunications, Data Center, and Infrastructure.


  Byanat''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.15
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - oman
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/byanat/byanat-2026-08-07T162850.png
security:
- kind: domain-security
  name: Byanat Domain Security
  slug: byanat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: byanat
tags:
- Company
- Artificial Intelligence
- Telecommunications
- Data Center
- Infrastructure
- Network Management
- Automation
- Sustainability
website: https://byanat.ai
---
