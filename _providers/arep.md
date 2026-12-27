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
- group: other
  href: https://artifacts.apis.io/arep/hosts/arep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arep-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arep.fr/mentions-legales/
- group: company
  title: ''
  type: Newsroom
  url: https://www.arep.fr/en/news/
- group: auth
  href: https://artifacts.apis.io/arep/security/arep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arep.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.arep.fr/actualites/
- group: operate
  title: ''
  type: Support
  url: https://www.arep.fr/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arep/
coverage:
  checked: '2026-11-24'
  detail: AREP is an architecture and engineering agency; www.arep.fr is a WordPress marketing site with no developer section, and /openapi.json, /llms.txt, /api and /.well-known/agent-card.json all return 404.
  evidence:
  - status: 200
    url: https://www.arep.fr/
  - status: 404
    url: https://www.arep.fr/openapi.json
  - status: 404
    url: https://www.arep.fr/api
  - status: 404
    url: https://www.arep.fr/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-11-24'
description: AREP is a multidisciplinary architecture, urban planning and engineering agency (groupe AREP) working on the ecological transition of construction and mobility, best known for railway station design. Its site (www.arep.fr) describes it as uniting multiple areas of expertise to respond to the ecological emergency in construction and mobility. No public API, developer portal or machine-readable contract was found.
layout: provider
modified: '2026-11-24'
name: AREP
nav: Providers
network: true
overview: 'AREP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Architecture, Urban Planning, Engineering, and Mobility.


  AREP''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arep/arep-2026-12-08T192809.png
security:
- kind: domain-security
  name: AREP Domain Security
  slug: arep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arep
tags:
- Company
- Architecture
- Urban Planning
- Engineering
- Mobility
- Construction
website: https://www.arep.fr/
---
