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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API providing MCP server metadata and listings.
  name: MCP Navigation API
  slug: mcp-navigation-api
- description: 'MCP Navigation API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MCP Navigation API
  slug: mcpnav-dev-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/mcpnav-dev/rules/mcpnav-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpnav-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpnav-dev/vocabulary/mcpnav-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpnav-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcpnav-dev/conformance/mcpnav-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpnav-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpnav-dev/llms/mcpnav-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpnav-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/mcpnav-dev/hosts/mcpnav-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpnav-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpnav-dev/vendors/mcpnav-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpnav-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mcpnav.dev/category/security/
- group: build
  title: ''
  type: SDKs
  url: https://mcpnav.dev/servers/2s-io/sdk/
- group: operate
  title: ''
  type: Roadmap
  url: https://mcpnav.dev/servers/drbradstanfield/roadmap/
- group: operate
  title: ''
  type: ChangeLog
  url: https://mcpnav.dev/servers/buildinternet/releases/
- group: auth
  href: https://artifacts.apis.io/mcpnav-dev/security/mcpnav-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpnav-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpnav.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://mcpnav.dev/api/
- group: company
  title: ''
  type: About
  url: https://mcpnav.dev/about/
- group: other
  title: ''
  type: DataSources
  url: https://mcpnav.dev/about/
- group: other
  title: ''
  type: Sitemap
  url: https://mcpnav.dev/sitemap.xml
coverage:
  checked: '2026-11-18'
  detail: API reference page https://mcpnav.dev/api/ returns HTML but no OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://mcpnav.dev/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MCP Navigation provides a comprehensive directory of MCP servers for AI agents like Claude and Anthropic. It aggregates publicly available server metadata from the official MCP Registry and community lists, offering searchable listings, categories, and data sources. The site is independent, not affiliated with Anthropic or the MCP project, and aims to help developers discover and connect to suitable MCP servers for their applications.
image: https://mcpnav.dev/og.png
layout: provider
modified: '2026-11-18'
name: MCP Navigation
nav: Providers
network: true
overview: 'MCP Navigation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Open Source, Servers, and MCP.


  The MCP Navigation catalog on APIs.io includes 1 Spectral governance ruleset.


  MCP Navigation''s developer surface includes changelog, API reference, and 14 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: MCP Navigation API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: mcpnav-dev-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 17.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpnav-dev/mcpnav-dev-2026-12-08T230450.png
security:
- kind: domain-security
  name: MCP Navigation Domain Security
  slug: mcpnav-dev-domain-security
  summary_line: TLSv1.3
slug: mcpnav-dev
tags:
- Artificial Intelligence
- Directory
- Open Source
- Servers
- MCP
website: https://mcpnav.dev/
---
