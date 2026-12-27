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
- group: agent
  href: https://artifacts.apis.io/golrangventures/llms/golrangventures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golrangventures-llms.txt
- group: other
  href: https://artifacts.apis.io/golrangventures/hosts/golrangventures-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golrangventures-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://golrangventures.com/trust/
- group: company
  title: ''
  type: Newsroom
  url: https://golrangventures.com/news/
- group: company
  title: ''
  type: Blog
  url: https://golrangventures.com/blog/
- group: auth
  href: https://artifacts.apis.io/golrangventures/security/golrangventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golrangventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://golrangventures.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://golrangventures.com
  - status: 403
    url: https://equityzen.com/company/golrangventures
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Golrang Ventures is an Iranian venture capital and innovation ecosystem group that invests in and accelerates startups across various sectors, including technology, AI, gaming, and agritech. It operates multiple programs such as Golrang CVC, Golrang Accelerator, and Golrang Crowd, providing funding, mentorship, and resources to foster entrepreneurial growth and drive innovation within Iran and internationally.
image: https://golrangventures.com/wp-content/uploads/2025/09/fa_arrow-left.png
layout: provider
modified: '2026-12-02'
name: Golrang Ventures
nav: Providers
network: true
overview: 'Golrang Ventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Venture Capital, Innovation, Accelerator, Iran, and Technology.


  Golrang Ventures'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 7.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - iran
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/golrangventures/golrangventures-2026-12-08T212827.png
security:
- kind: domain-security
  name: Golrang Ventures Domain Security
  slug: golrangventures-domain-security
  summary_line: TLSv1.2 · DMARC
slug: golrangventures
tags:
- Venture Capital
- Innovation
- Accelerator
- Iran
- Technology
website: https://golrangventures.com
---
