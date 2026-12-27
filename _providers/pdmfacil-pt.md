---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PDMFacil Agentic Access
  operation_count: 1
  slug: pdmfacil-pt-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://pdmfacil.pt
  baseurl_source: declared
  description: The Agent API from PDMFacil — 1 operation(s) for agent.
  name: PDMFacil Agent API
  slug: pdmfacil-pt-agent-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/pdmfacil-pt/capabilities/pdmfacil-pt-capability-edges.yml
  title: PDMFacil Business Capability Map
  type: CapabilityMap
  url: capabilities/pdmfacil-pt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pdmfacil-pt/agentic-access/pdmfacil-pt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdmfacil-pt-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pdmfacil-pt/rules/pdmfacil-pt-rules.yml
  title: ''
  type: Spectral
  url: rules/pdmfacil-pt-rules.yml
- group: design
  href: https://artifacts.apis.io/pdmfacil-pt/errors/pdmfacil-pt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdmfacil-pt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pdmfacil-pt/conformance/pdmfacil-pt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdmfacil-pt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdmfacil-pt/llms/pdmfacil-pt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdmfacil-pt-llms.txt
- group: agent
  href: https://artifacts.apis.io/pdmfacil-pt/well-known/pdmfacil-pt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdmfacil-pt-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdmfacil-pt/hosts/pdmfacil-pt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdmfacil-pt-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdmfacil-pt/vendors/pdmfacil-pt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdmfacil-pt-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://pdmfacil.pt/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdmfacil.pt/privacidade
- group: docs
  title: ''
  type: APIReference
  url: https://pdmfacil.pt/developers
- group: auth
  href: https://artifacts.apis.io/pdmfacil-pt/authentication/pdmfacil-pt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdmfacil-pt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pdmfacil-pt/security/pdmfacil-pt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdmfacil-pt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdmfacil.pt/
created: '2026-11-20'
description: PDMFacil provides an online tool for consulting Portugal's Municipal Master Plans (Plano Diretor Municipal). It aggregates official municipal and national data, allowing users to query land classification, usage constraints, and related parameters for any location in Portugal, including mainland, Madeira and the Azores. The service offers both a web interface and a paid API/MCP for agents to integrate structured PDM data into their workflows.
image: https://pdmfacil.pt/social/fb-cover-1640x624.png
layout: provider
modified: '2026-11-20'
name: PDMFacil
nav: Providers
network: true
overview: 'PDMFacil publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include GIS, Real Estate, Portugal, Urban Planning, and Data API.


  The PDMFacil catalog on APIs.io includes 1 Spectral governance ruleset.


  PDMFacil''s developer surface includes support, API reference, authentication, and 12 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: PDMFacil API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: pdmfacil-pt-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PDMFacil Authentication
  slug: pdmfacil-pt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PDMFacil Domain Security
  slug: pdmfacil-pt-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pdmfacil-pt
tags:
- GIS
- Real Estate
- Portugal
- Urban Planning
- Data API
website: https://pdmfacil.pt/
---
