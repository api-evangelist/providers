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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/irishopendata-ie/llms/irishopendata-ie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/irishopendata-ie-llms.txt
- group: agent
  href: https://artifacts.apis.io/irishopendata-ie/well-known/irishopendata-ie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/irishopendata-ie-well-known.yml
- group: other
  href: https://artifacts.apis.io/irishopendata-ie/hosts/irishopendata-ie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/irishopendata-ie-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/c-mongan/ireland-mcp/blob/main/PRIVACY.md
- group: company
  title: ''
  type: Newsroom
  url: https://irishopendata.ie/media/rent-demo.mp4
- group: auth
  href: https://artifacts.apis.io/irishopendata-ie/security/irishopendata-ie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irishopendata-ie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://irishopendata.ie/
- group: docs
  title: ''
  type: Documentation
  url: https://irishopendata.ie/AGENTS.md
created: '2026-11-12'
description: Ireland MCP provides an AI-powered interface to query official Irish public data sources. It aggregates data from agencies such as CSO, integrates with large language models like ChatGPT, Claude, and Copilot, and returns answers with cited sources. The service is open source, free, and requires no sign‑up or API key, offering a read‑only, privacy‑focused experience for developers and citizens alike.
image: https://irishopendata.ie/social-card.png
layout: provider
modified: '2026-11-12'
name: Ireland MCP
nav: Providers
network: true
overview: 'Ireland MCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Public Data, Ireland, and Open Source.


  Ireland MCP''s developer surface includes documentation and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 13.3
      score: 4.5
      weight: 0.15
    base: 9.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irishopendata-ie/irishopendata-ie-2026-12-08T221302.png
security:
- kind: domain-security
  name: Ireland MCP Domain Security
  slug: irishopendata-ie-domain-security
  summary_line: TLSv1.3 · HSTS
slug: irishopendata-ie
tags:
- Company
- Artificial Intelligence
- Public Data
- Ireland
- Open Source
website: https://irishopendata.ie/
---
