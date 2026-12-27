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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Xonta Agentic Access
  operation_count: 11
  slug: xonta-ru-agentic-access
  summary_line: 11 operations · 10 acting
api_count: 1
apis:
- baseURL: https://mcp.xonta.ru
  baseurl_source: declared
  description: The Calendar API from Xonta — 1 operation(s) for calendar.
  name: Xonta Calendar API
  slug: xonta-ru-calendar-api
- baseURL: https://mcp.xonta.ru
  baseurl_source: declared
  description: The Documents API from Xonta — 3 operation(s) for documents.
  name: Xonta Documents API
  slug: xonta-ru-documents-api
- baseURL: https://mcp.xonta.ru
  baseurl_source: declared
  description: The Requisites API from Xonta — 1 operation(s) for requisites.
  name: Xonta Requisites API
  slug: xonta-ru-requisites-api
- baseURL: https://mcp.xonta.ru
  baseurl_source: declared
  description: The Text API from Xonta — 6 operation(s) for text.
  name: Xonta Text API
  slug: xonta-ru-text-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/xonta-ru/capabilities/xonta-ru-capability-edges.yml
  title: Xonta Business Capability Map
  type: CapabilityMap
  url: capabilities/xonta-ru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xonta-ru/agentic-access/xonta-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xonta-ru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xonta-ru/rules/xonta-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/xonta-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/xonta-ru/errors/xonta-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xonta-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xonta-ru/conformance/xonta-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xonta-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xonta-ru/llms/xonta-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xonta-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/xonta-ru/mcp/xonta-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xonta-ru-mcp.yml
- group: other
  href: https://artifacts.apis.io/xonta-ru/hosts/xonta-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xonta-ru-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://xonta.ru/accounts/login/
- group: auth
  href: https://artifacts.apis.io/xonta-ru/security/xonta-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xonta-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xonta.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://xonta.ru/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xonta.ru/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xonta.ru/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: https://xonta.ru/help/
- group: company
  title: ''
  type: About
  url: https://xonta.ru/about/
created: '2026-11-28'
description: Xonta is a Russian marketplace offering ready‑made AI agents for various business tasks. It connects buyers with independent developers, providing escrow payments, reputation scores, and compliance with Russian data regulations. The platform supports B2B partnerships, offers agent‑to‑agent hiring, and plans to launch compute resource rentals for running AI agents. Xonta emphasizes security, independent verification, and flexible integration across technology stacks.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.xonta.ru.
  name: Xonta MCP Server
  slug: xonta-ru-mcp-yml
modified: '2026-11-28'
name: Xonta
nav: Providers
network: true
overview: 'Xonta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Calendar API, Documents API, Requisites API, and 1 more. Tagged areas include Marketplace, Artificial Intelligence, Agents, B2B, and Russian.


  The Xonta catalog on APIs.io includes 1 Spectral governance ruleset.


  Xonta''s developer surface includes documentation, support, and 14 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Xonta API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: xonta-ru-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 14.0
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Xonta Domain Security
  slug: xonta-ru-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xonta-ru
tags:
- Marketplace
- Artificial Intelligence
- Agents
- B2B
- Russian
website: https://xonta.ru/
---
