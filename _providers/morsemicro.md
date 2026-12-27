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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Morse Micro products and services.
  name: Morse Micro API
  slug: morse-micro-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/morsemicro/well-known/morsemicro-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/morsemicro-www-security.txt
- group: agent
  href: https://artifacts.apis.io/morsemicro/llms/morsemicro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morsemicro-llms.txt
- group: agent
  href: https://artifacts.apis.io/morsemicro/mcp/morsemicro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/morsemicro-mcp.yml
- group: auth
  href: https://artifacts.apis.io/morsemicro/well-known/morsemicro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/morsemicro-security.txt
- group: agent
  href: https://artifacts.apis.io/morsemicro/well-known/morsemicro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morsemicro-well-known.yml
- group: other
  href: https://artifacts.apis.io/morsemicro/hosts/morsemicro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morsemicro-hosts.yml
- group: other
  href: https://artifacts.apis.io/morsemicro/vendors/morsemicro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morsemicro-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://morsemicro.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.morsemicro.com/policy/security
- group: company
  title: ''
  type: Newsroom
  url: https://morsemicro.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MorseMicro/
- group: company
  title: ''
  type: Blog
  url: https://morsemicro.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.morsemicro.com/
- group: auth
  href: https://artifacts.apis.io/morsemicro/security/morsemicro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/morsemicro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/morsemicro/security/morsemicro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morsemicro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morsemicro.com
coverage:
  checked: '2026-12-16'
  detail: Documentation exists but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.morsemicro.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Morse Micro designs and manufactures Wi‑Fi HaLow (802.11ah) semiconductor solutions for long‑range, low‑power connectivity across residential, industrial, agricultural, and energy‑management applications. Their product portfolio includes chips, modules, reference designs, and development kits enabling IoT deployments with extended range and battery life.
image: https://cdn.prod.website-files.com/6a4b36612c073faf65ec93f4/6a83e51b51a716596060ea96_Open-Graph-Image_01.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.morsemicro.com.
  name: Morse Micro MCP Server
  slug: morsemicro-mcp-yml
modified: '2026-12-16'
name: Morse Micro
nav: Providers
network: true
overview: 'Morse Micro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wi-Fi, IoT, Semiconductors, and HA Low.


  Morse Micro''s developer surface includes support, engineering blog, documentation, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 15.1
      score: 12.5
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 78.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Morse Micro Domain Security
  slug: morsemicro-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Morse Micro Vulnerability Disclosure
  slug: morsemicro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: morsemicro
tags:
- Company
- Wi-Fi
- IoT
- Semiconductors
- HA Low
website: https://morsemicro.com
---
