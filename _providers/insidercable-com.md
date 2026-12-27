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
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Insidercable Agentic Access
  operation_count: 20
  slug: insidercable-com-agentic-access
  summary_line: 20 operations · 1 acting
api_count: 1
apis:
- baseURL: https://insidercable.com
  baseurl_source: declared
  description: free / subscription door
  name: Insidercable Feeds API
  slug: insidercable-com-feeds-api
- baseURL: https://insidercable.com
  baseurl_source: declared
  description: The mcp API from Insidercable — 1 operation(s) for mcp.
  name: Insidercable MCP API
  slug: insidercable-com-mcp-api
- baseURL: https://insidercable.com
  baseurl_source: declared
  description: The meta API from Insidercable — 4 operation(s) for meta.
  name: Insidercable Meta API
  slug: insidercable-com-meta-api
- baseURL: https://insidercable.com
  baseurl_source: declared
  description: pay-per-call door (always 402 until paid)
  name: Insidercable X402 API
  slug: insidercable-com-x402-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/insidercable-com/capabilities/insidercable-com-capability-edges.yml
  title: Insidercable Business Capability Map
  type: CapabilityMap
  url: capabilities/insidercable-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/insidercable-com/agentic-access/insidercable-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/insidercable-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/insidercable-com/rules/insidercable-com-rules.yml
  title: ''
  type: Spectral
  url: rules/insidercable-com-rules.yml
- group: design
  href: https://artifacts.apis.io/insidercable-com/json-ld/insidercable-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insidercable-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/insidercable-com/vocabulary/insidercable-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insidercable-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/insidercable-com/data-model/insidercable-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insidercable-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/insidercable-com/errors/insidercable-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insidercable-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insidercable-com/conformance/insidercable-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insidercable-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insidercable-com/llms/insidercable-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insidercable-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/insidercable-com/mcp/insidercable-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/insidercable-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/insidercable-com/hosts/insidercable-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insidercable-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/insidercable-com/vendors/insidercable-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insidercable-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/insidercable-com/security/insidercable-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insidercable-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insidercable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://insidercable.com/openapi.json
created: '2026-11-12'
description: Insidercable provides point-in-time financial data feeds for AI agents, offering both free delayed access and subscription-based real-time streams. Its API delivers diverse datasets such as US Congress stock trades, ETF flows, insider buying and selling activity, and token launch information, with detailed filtering options and pay-per-call pricing on blockchain networks.
json_schemas:
- name: Anchor
  property_count: 5
  slug: insidercable-com-anchor
- name: FeedEnvelope
  property_count: 11
  slug: insidercable-com-feed-envelope
jsonld:
- class_count: 4
  name: Insidercable Com Context
  property_count: 27
  slug: insidercable-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at insidercable.com.
  name: Insidercable MCP Server
  slug: insidercable-com-mcp-yml
modified: '2026-11-12'
name: Insidercable
nav: Providers
network: true
overview: 'Insidercable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Feeds API, MCP API, Meta API, and 1 more. Tagged areas include Company, Finance, Data Feed, Artificial Intelligence, and Blockchain.


  The Insidercable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Insidercable''s developer surface includes documentation and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Insidercable API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 7
  slug: insidercable-com-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 9.3
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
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
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/insidercable-com/insidercable-com-2026-12-08T220718.png
security:
- kind: domain-security
  name: Insidercable Domain Security
  slug: insidercable-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insidercable-com
tags:
- Company
- Finance
- Data Feed
- Artificial Intelligence
- Blockchain
website: https://insidercable.com/
---
