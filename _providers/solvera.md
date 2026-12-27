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
- group: other
  href: https://artifacts.apis.io/solvera/hosts/solvera-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solvera-hosts.yml
- group: other
  href: https://artifacts.apis.io/solvera/vendors/solvera-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solvera-vendors.yml
- group: auth
  href: https://artifacts.apis.io/solvera/security/solvera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solvera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solvera.ai
- group: company
  title: ''
  type: Newsroom
  url: https://www.solvera.ai/nyheter?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solvera.ai/personvern?lang=en
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.solvera.ai/personvern?lang=en
coverage:
  checked: '2026-12-23'
  detail: Solvera sells an AI-assisted MEP engineering service built on its internal SolveraOS; solvera.ai has no docs, developer, pricing or llms.txt page (all 404), its sitemap lists only home, careers, manifesto, news and privacy pages, and api.solvera.ai does not resolve.
  evidence:
  - status: 200
    url: https://www.solvera.ai/?lang=en
  - status: 200
    url: https://www.solvera.ai/sitemap.xml
  - status: 404
    url: https://www.solvera.ai/docs
  - status: 404
    url: https://www.solvera.ai/developers
  - status: 404
    url: https://www.solvera.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Solvera (Solvera AS, Oslo, Norway) is an AI-native MEP engineering firm that designs building services — HVAC, plumbing, fire protection and electrical — for construction projects. Its licensed building engineers deliver the work using SolveraOS, an internal AI system whose agents size airflows, route ducts, update circuits and simulate energy and loads across design options. Solvera sells an engineering service rather than a software product and publishes no public developer API. Backed by Seedcamp.
image: https://www.solvera.ai/share-card.jpg
layout: provider
modified: '2026-12-23'
name: Solvera
nav: Providers
network: true
overview: Solvera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Engineering, Construction, and MEP Engineering.
random_paper: 4
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.62
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solvera Domain Security
  slug: solvera-domain-security
  summary_line: TLSv1.3
slug: solvera
tags:
- Company
- Artificial Intelligence
- Engineering
- Construction
- MEP Engineering
- Building Design
- Norway
website: https://solvera.ai
---
