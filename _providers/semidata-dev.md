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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: semidata-dev Agentic Access
  operation_count: 7
  slug: semidata-dev-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://semidata.dev
  baseurl_source: declared
  description: The Agent Integration API from semidata-dev — 1 operation(s) for agent integration.
  name: semidata-dev Agent Integration API
  slug: semidata-dev-agent-integration-api
- baseURL: https://semidata.dev
  baseurl_source: declared
  description: The Supply Chain Intelligence API from semidata-dev — 6 operation(s) for supply chain intelligence.
  name: semidata-dev Supply Chain Intelligence API
  slug: semidata-dev-supply-chain-intelligence-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/semidata-dev/capabilities/semidata-dev-capability-edges.yml
  title: semidata-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/semidata-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/semidata-dev/agentic-access/semidata-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/semidata-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/semidata-dev/rules/semidata-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/semidata-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/semidata-dev/vocabulary/semidata-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/semidata-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/semidata-dev/errors/semidata-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/semidata-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/semidata-dev/conformance/semidata-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/semidata-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/semidata-dev/llms/semidata-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semidata-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/semidata-dev/mcp/semidata-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/semidata-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/semidata-dev/mcp/semidata-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/semidata-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/semidata-dev/well-known/semidata-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/semidata-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/semidata-dev/hosts/semidata-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/semidata-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/semidata-dev/vendors/semidata-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/semidata-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/semidata-dev/authentication/semidata-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/semidata-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/semidata-dev/security/semidata-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semidata-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semidata.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://semidata.dev/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://semidata.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://semidata.dev/
created: '2026-10-31'
description: SemiData provides semiconductor and quantum supply-chain intelligence through an API that aggregates US‑government filings, regulatory signals, entity lists, mineral deposits, SEC disclosures, trade flows and quantum funding data. The service offers searchable, structured data to help companies track export controls, trade restrictions and emerging quantum technology investments, refreshed weekly across thousands of records.
layout: provider
mcp_servers:
- description: Remote MCP server at semidata.dev.
  name: semidata-dev MCP Server
  slug: semidata-dev-mcp-yml
modified: '2026-10-31'
name: semidata-dev
nav: Providers
network: true
overview: 'semidata-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent Integration API and Supply Chain Intelligence API. Tagged areas include Company, Semiconductors, Quantum, Supply Chain, and Data API.


  The semidata-dev catalog on APIs.io includes 1 Spectral governance ruleset.


  semidata-dev''s developer surface includes authentication, API reference, support, pricing, and 14 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: semidata-dev API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 1
  slug: semidata-dev-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.23
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 56.7
    developer_ergonomics: 23.3
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/semidata-dev/semidata-dev-2026-11-03T143009.png
security:
- kind: authentication
  name: semidata-dev Authentication
  slug: semidata-dev-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: semidata-dev Domain Security
  slug: semidata-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: semidata-dev
tags:
- Company
- Semiconductors
- Quantum
- Supply Chain
- Data API
- Intelligence
website: https://semidata.dev/
---
