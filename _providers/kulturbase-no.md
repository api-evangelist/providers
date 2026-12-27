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
  band: agent-aware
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kulturbase-no/llms/kulturbase-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kulturbase-no-llms.txt
- group: agent
  href: https://artifacts.apis.io/kulturbase-no/mcp/kulturbase-no-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kulturbase-no-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kulturbase-no/well-known/kulturbase-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kulturbase-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/kulturbase-no/hosts/kulturbase-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kulturbase-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/kulturbase-no/vendors/kulturbase-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kulturbase-no-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://kulturbase.no/register
- group: auth
  href: https://artifacts.apis.io/kulturbase-no/security/kulturbase-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kulturbase-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kulturbase.no/
coverage:
  checked: '2026-11-14'
  detail: Kulturbase.no provides public cultural data without a developer program or public API.
  evidence:
  - status: 200
    url: https://kulturbase.no/
  reason: no-developer-program
  state: none
created: '2026-11-14'
description: Kulturbase.no is a non‑commercial, independent catalog aggregating publicly available Nordic cultural content from sources such as NRK and the National Library of Norway. It provides searchable programs, recordings, works, and people across theatre, film, music, literature and cultural history, linking to original sources without hosting the media itself. All content is freely accessible without login.
layout: provider
mcp_servers:
- description: Remote MCP server at kulturbase.no.
  name: Kulturbase MCP Server
  slug: kulturbase-no-mcp-yml
modified: '2026-11-14'
name: Kulturbase
nav: Providers
network: true
overview: 'Kulturbase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Culture, Nordic, Catalog, and Open Data.


  Kulturbase''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 7.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kulturbase-no/kulturbase-no-2026-12-08T223557.png
security:
- kind: domain-security
  name: Kulturbase Domain Security
  slug: kulturbase-no-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kulturbase-no
tags:
- Company
- Culture
- Nordic
- Catalog
- Open Data
website: https://kulturbase.no/
---
