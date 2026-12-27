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
    consent_identity: signal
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
  score: 10.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UNITEMFG Agentic Access
  operation_count: 2
  slug: unitemfg-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Read-only access to filtered published manufacturer records, live directory statistics, and UNITEMFG editorial content.
  name: UNITEMFG Public API
  slug: unitemfg-public-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/unitemfg-com/agentic-access/unitemfg-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unitemfg-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unitemfg-com/rules/unitemfg-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unitemfg-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unitemfg-com/conformance/unitemfg-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unitemfg-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/unitemfg-com/mcp/unitemfg-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/unitemfg-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/unitemfg-com/mcp/unitemfg-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unitemfg-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unitemfg-com/well-known/unitemfg-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unitemfg-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unitemfg-com/hosts/unitemfg-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unitemfg-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unitemfg-com/vendors/unitemfg-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unitemfg-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unitemfg-com/security/unitemfg-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitemfg-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unitemfg.com/
- group: company
  title: ''
  type: Blog
  url: https://unitemfg.com/manufacturing-blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unitemfg.com/privacy
- group: company
  title: ''
  type: About
  url: https://unitemfg.com/about-unitemfg
created: '2026-11-27'
description: UNITEMFG is a free national directory connecting U.S. manufacturers directly, eliminating middlemen and fees. Powered by Aiurion Inc., the platform aims to strengthen America’s supply chain by providing a searchable, transparent directory of manufacturer records across all 50 states and multiple industrial categories. It offers direct B2B connections, clear record status, and tools to accelerate sourcing and visibility for buyers and suppliers.
image: https://unitemfg.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at unitemfg.com.
  name: UNITEMFG MCP Server
  slug: unitemfg-com-mcp-yml
modified: '2026-11-27'
name: UNITEMFG
nav: Providers
network: true
overview: 'UNITEMFG is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Directory, B2B, and Supply Chain.


  The UNITEMFG catalog on APIs.io includes 1 Spectral governance ruleset.


  UNITEMFG''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: UNITEMFG API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: unitemfg-com-rules
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 70.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UNITEMFG Domain Security
  slug: unitemfg-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: unitemfg-com
tags:
- Manufacturing
- Directory
- B2B
- Supply Chain
website: https://unitemfg.com/
---
