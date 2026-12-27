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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page for Burofácil services.
  name: Burofácil API
  slug: burof-cil-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/burofacil-es/llms/burofacil-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/burofacil-es-llms.txt
- group: agent
  href: https://artifacts.apis.io/burofacil-es/mcp/burofacil-es-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/burofacil-es-mcp.yml
- group: other
  href: https://artifacts.apis.io/burofacil-es/hosts/burofacil-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/burofacil-es-hosts.yml
- group: auth
  href: https://artifacts.apis.io/burofacil-es/security/burofacil-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burofacil-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://burofacil.es/
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing the API host and documentation pages.
  evidence:
  - status: 404
    url: https://burofacil.es/api
  - status: 200
    url: https://burofacil.es/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Burofácil provides an online service for sending certified burofax documents in Spain. Users can create, customize, and dispatch legal notifications such as rent termination, debt claims, or deposit recovery, with proof of delivery via email and physical mail. The platform offers multiple pricing tiers, supports PDF and Word uploads, and complies with Spanish law requirements for electronic certified mail.
image: https://burofacil.es/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at burofacil.es.
  name: Burofácil MCP Server
  slug: burofacil-es-mcp-yml
modified: '2026-11-03'
name: Burofácil
nav: Providers
network: true
overview: Burofácil is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Document Automation, Spain, Certified Mail, and Burofax.
random_paper: 12
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 4.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Burofácil Domain Security
  slug: burofacil-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: burofacil-es
tags:
- Legal Tech
- Document Automation
- Spain
- Certified Mail
- Burofax
website: https://burofacil.es/
---
