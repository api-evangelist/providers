---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Emisoras de Colombia Agentic Access
  operation_count: 5
  slug: emisorasdecolombia-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://emisorasdecolombia.com
  baseurl_source: declared
  description: The Datos API from Emisoras de Colombia — 4 operation(s) for datos.
  name: Emisoras de Colombia Datos API
  slug: emisorasdecolombia-com-datos-api
- baseURL: https://emisorasdecolombia.com
  baseurl_source: declared
  description: The Escuchar API from Emisoras de Colombia — 1 operation(s) for escuchar.
  name: Emisoras de Colombia Escuchar API
  slug: emisorasdecolombia-com-escuchar-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/emisorasdecolombia-com/capabilities/emisorasdecolombia-com-capability-edges.yml
  title: Emisoras de Colombia Business Capability Map
  type: CapabilityMap
  url: capabilities/emisorasdecolombia-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/emisorasdecolombia-com/agentic-access/emisorasdecolombia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emisorasdecolombia-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/emisorasdecolombia-com/rules/emisorasdecolombia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/emisorasdecolombia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/emisorasdecolombia-com/errors/emisorasdecolombia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emisorasdecolombia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emisorasdecolombia-com/conformance/emisorasdecolombia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emisorasdecolombia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emisorasdecolombia-com/llms/emisorasdecolombia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emisorasdecolombia-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/emisorasdecolombia-com/mcp/emisorasdecolombia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emisorasdecolombia-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emisorasdecolombia-com/well-known/emisorasdecolombia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emisorasdecolombia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/emisorasdecolombia-com/hosts/emisorasdecolombia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emisorasdecolombia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emisorasdecolombia-com/vendors/emisorasdecolombia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emisorasdecolombia-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emisorasdecolombia-com/security/emisorasdecolombia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emisorasdecolombia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emisorasdecolombia.com/
- group: docs
  title: ''
  type: APIReference
  url: https://emisorasdecolombia.com/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://emisorasdecolombia.com/llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://emisorasdecolombia.com/.well-known/agent-skills/index.json
created: '2026-11-06'
description: Emisoras de Colombia is a platform that streams over 400 Colombian radio stations live for free, without registration. It offers stations across 20 cities and 11 genres, providing searchable access and a user-friendly web player. The service is operated by AMAW S.A.S., founded in March 2026, and includes detailed station information, live streaming, and no advertisements.
image: https://emisorasdecolombia.com/img/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at emisorasdecolombia.com.
  name: Emisoras de Colombia MCP Server
  slug: emisorasdecolombia-com-mcp-yml
modified: '2026-11-06'
name: Emisoras de Colombia
nav: Providers
network: true
overview: 'Emisoras de Colombia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Datos API and Escuchar API. Tagged areas include Radio, Streaming, Colombia, Media, and Free.


  The Emisoras de Colombia catalog on APIs.io includes 1 Spectral governance ruleset.


  Emisoras de Colombia''s developer surface includes API reference and 14 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Emisoras de Colombia API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: emisorasdecolombia-com-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 25.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 13.3
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Emisoras de Colombia Domain Security
  slug: emisorasdecolombia-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: emisorasdecolombia-com
tags:
- Radio
- Streaming
- Colombia
- Media
- Free
website: https://emisorasdecolombia.com/
---
