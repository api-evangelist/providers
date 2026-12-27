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
  href: https://artifacts.apis.io/universitat-aut-noma-de-barcelona-creaf/hosts/universitat-aut-noma-de-barcelona-creaf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/universitat-aut-noma-de-barcelona-creaf-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.creaf.cat/en/news-and-agenda/news
- group: auth
  href: https://artifacts.apis.io/universitat-aut-noma-de-barcelona-creaf/security/universitat-aut-noma-de-barcelona-creaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/universitat-aut-noma-de-barcelona-creaf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.creaf.cat/en/research/research-directory/gis-miramon
coverage:
  checked: '2026-10-28'
  detail: Documentation pages are HTML without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.creaf.cat/en/about-us/documentation-and-resources
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: The Centre for Ecological Research and Forestry (CREAF) is a research centre affiliated with the Universitat Autònoma de Barcelona, focusing on ecological and environmental science. It conducts interdisciplinary studies, provides data and tools for biodiversity, climate change, and forest management, and collaborates with academic, governmental, and industry partners across Europe and globally.
layout: provider
modified: '2026-10-28'
name: Universitat Autònoma de Barcelona (CREAF)
nav: Providers
network: true
overview: Universitat Autònoma de Barcelona (CREAF) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Ecology, Environment, and Data.
random_paper: 5
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/universitat-aut-noma-de-barcelona-creaf/universitat-aut-noma-de-barcelona-creaf-2026-11-03T145436.png
security:
- kind: domain-security
  name: Universitat Autònoma de Barcelona (CREAF) Domain Security
  slug: universitat-aut-noma-de-barcelona-creaf-domain-security
  summary_line: TLSv1.3 · DMARC
slug: universitat-aut-noma-de-barcelona-creaf
tags:
- Company
- Research
- Ecology
- Environment
- Data
website: https://www.creaf.cat/en/research/research-directory/gis-miramon
---
