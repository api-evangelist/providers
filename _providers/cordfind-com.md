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
  - authentication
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, keyless Model Context Protocol server (Streamable HTTP, serverInfo cordfind-generator-compatibility 1.0.0) exposing three generator research tools -- search_generator_guides, get_connector_com
  name: CordFind Generator Compatibility MCP Server
  slug: cordfind-generator-compatibility-mcp
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/cordfind-com/conventions/cordfind-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cordfind-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/cordfind-com/llms/cordfind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cordfind-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cordfind-com/hosts/cordfind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cordfind-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cordfind-com/vendors/cordfind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cordfind-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://cordfind.com/towable-generator
- group: auth
  href: https://artifacts.apis.io/cordfind-com/security/cordfind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cordfind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cordfind.com/
- group: company
  title: ''
  type: About
  url: https://cordfind.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://cordfind.com/guides
- group: agent
  title: ''
  type: MCPServer
  url: https://cordfind.com/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cordfind.com/llms.txt
- group: other
  title: ''
  type: RSSFeed
  url: https://cordfind.com/feed.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cordfind.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/cordfind-com/privacy/cordfind-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cordfind-com-privacy-policy.yml
created: '2026-11-04'
description: 'CordFind (cordfind.com) is an independent United States reference for matching portable-generator outlets with compatible cords, plugs, adapters, power inlets and transfer equipment. It publishes connector-first decision guides (NEMA L6-30, NEMA 5-20, CS6364/CS6365), a guided cord finder, generator sizing and cord-size (AWG / voltage-drop) calculators, troubleshooting guides, an llms.txt article catalogue, and a public, keyless Model Context Protocol server (Streamable HTTP at https://cordfind.com/api/mcp) documenting three tools: search_generator_guides, get_connector_compatibility and calculate_generator_cord_size. Its guidance is planning information, not electrical installation approval.'
examples:
- key_count: 3
  name: CordFind Mcp Tools List Response
  slug: cordfind-com-mcp-tools-list-response
image: https://cordfind.com/og.png
json_schemas:
- name: Calculate Generator Cord Size
  property_count: 4
  slug: cordfind-com-calculate-generator-cord-size-input
- name: Check Generator Connector Compatibility
  property_count: 3
  slug: cordfind-com-get-connector-compatibility-input
- name: Search CordFind Generator Guides
  property_count: 2
  slug: cordfind-com-search-generator-guides-input
layout: provider
mcp_servers:
- description: ''
  name: CordFind MCP Server
  slug: mcp
- description: Public, keyless Model Context Protocol server from CordFind exposing three read-only generator research tools. The provider page says responses are planning guidance, not approval for an electrical in
  name: CordFind Generator Compatibility MCP Server
  slug: cordfind-generator-compatibility
modified: '2026-11-04'
name: CordFind
nav: Providers
network: true
overview: 'CordFind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Generators, Electrical Connectors, Calculators, and MCP.


  CordFind''s developer surface includes getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: CordFind Plans Pricing
  plan_count: 0
  slug: cordfind-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: CordFind Rate Limits
  slug: cordfind-com-rate-limits
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 19.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CordFind Authentication
  slug: cordfind-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CordFind Domain Security
  slug: cordfind-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cordfind-com
tags:
- Company
- Generators
- Electrical Connectors
- Calculators
- MCP
- Home Energy
- Reference
website: https://cordfind.com/
---
