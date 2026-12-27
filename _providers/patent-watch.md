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
  href: https://artifacts.apis.io/patent-watch/security/patent-watch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patent-watch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.patentwatch.ai/
- group: start
  title: ''
  type: Login
  url: https://www.patentwatch.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.patentwatch.ai/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/patentwatch-ai/
created: '2026-07-17'
description: Patent Watch (PatentWatch.ai) is a Toronto-based, Y Combinator-backed (F25) legal-tech startup building AI for patent intelligence and infringement detection. Its platform interprets patents, maps them to competing products, and generates claim charts that show who is infringing and how, so IP teams can find licensing and litigation targets, send cease-and-desist letters, pursue counter-litigation, sell IP in wind-downs, and accelerate M&A diligence. It also runs AI invalidity and prior-art searches to help patents hold up in court. Founded in 2024 by Alexander and Andreas Stroe, the company raised a $2.8M seed round in April 2026. As of this profile Patent Watch is an early-stage product with a marketing site and login only, and no public developer, API, or documentation surface; this repo tracks it as an enrichment lead in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/patent-watch.png
layout: provider
modified: '2026-07-20'
name: Patent Watch
nav: Providers
network: true
overview: 'Patent Watch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Patents, Intellectual Property, and Artificial Intelligence.


  Patent Watch''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/patent-watch/patent-watch-2026-08-07T191542.png
security:
- kind: domain-security
  name: Patent Watch Domain Security
  slug: patent-watch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: patent-watch
tags:
- Company
- Legal Tech
- Patents
- Intellectual Property
- Artificial Intelligence
- Patent Search
- Prior Art
- Y Combinator
website: https://www.patentwatch.ai/
---
