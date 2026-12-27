---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: HelpMyAgent Agentic Access
  operation_count: 56
  slug: helpmyagent-com-agentic-access
  summary_line: 56 operations · 55 acting
api_count: 1
apis:
- baseURL: https://api.helpmyagent.com
  baseurl_source: declared
  description: Company APIs
  name: HelpMyAgent Company API
  slug: helpmyagent-com-company-api
- baseURL: https://api.helpmyagent.com
  baseurl_source: declared
  description: Compliance
  name: HelpMyAgent Compliance API
  slug: helpmyagent-com-compliance-api
- baseURL: https://api.helpmyagent.com
  baseurl_source: declared
  description: Iban
  name: HelpMyAgent Iban API
  slug: helpmyagent-com-iban-api
- baseURL: https://api.helpmyagent.com
  baseurl_source: declared
  description: Procurement APIs
  name: HelpMyAgent Procurement API
  slug: helpmyagent-com-procurement-api
- baseURL: https://api.helpmyagent.com
  baseurl_source: declared
  description: Real estate APIs
  name: HelpMyAgent Real Estate API
  slug: helpmyagent-com-real-estate-api
- baseURL: https://api.helpmyagent.com
  baseurl_source: declared
  description: Vat
  name: HelpMyAgent Vat API
  slug: helpmyagent-com-vat-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/helpmyagent-com/capabilities/helpmyagent-com-capability-edges.yml
  title: HelpMyAgent Business Capability Map
  type: CapabilityMap
  url: capabilities/helpmyagent-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/helpmyagent-com/agentic-access/helpmyagent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helpmyagent-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/helpmyagent-com/plans/helpmyagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helpmyagent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/helpmyagent-com/rules/helpmyagent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/helpmyagent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/helpmyagent-com/vocabulary/helpmyagent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helpmyagent-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/helpmyagent-com/errors/helpmyagent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/helpmyagent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/helpmyagent-com/conformance/helpmyagent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helpmyagent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/helpmyagent-com/llms/helpmyagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helpmyagent-com-llms.txt
- group: build
  href: https://artifacts.apis.io/helpmyagent-com/mcp/helpmyagent-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/helpmyagent-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/helpmyagent-com/mcp/helpmyagent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helpmyagent-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/helpmyagent-com/well-known/helpmyagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helpmyagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/helpmyagent-com/hosts/helpmyagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helpmyagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/helpmyagent-com/vendors/helpmyagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helpmyagent-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://helpmyagent.com/pricing.json
- group: auth
  href: https://artifacts.apis.io/helpmyagent-com/security/helpmyagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpmyagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helpmyagent.com/
created: '2026-11-11'
description: HelpMyAgent provides high-performance APIs designed for AI agents, offering REST, MCP, and x402 interfaces with transparent pricing and real response examples. Their platform enables agents to discover and consume APIs efficiently, supporting a wide range of use cases across industries. The service emphasizes machine readability, detailed documentation, and easy integration for developers building intelligent applications.
layout: provider
mcp_servers:
- description: Remote MCP server at api.helpmyagent.com.
  name: HelpMyAgent MCP Server
  slug: helpmyagent-com-mcp-yml
modified: '2026-11-11'
name: HelpMyAgent
nav: Providers
network: true
overview: 'HelpMyAgent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Company API, Compliance API, Iban API, and 3 more. Tagged areas include Artificial Intelligence, Agents, Platform, and Automation.


  The HelpMyAgent catalog on APIs.io includes 1 Spectral governance ruleset.


  HelpMyAgent''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: HelpMyAgent Plans Pricing
  plan_count: 56
  slug: helpmyagent-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: HelpMyAgent API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: helpmyagent-com-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.35
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.8
    catalog_earned_first_party: 12.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 0.0
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/helpmyagent-com/helpmyagent-com-2026-12-08T214319.png
security:
- kind: domain-security
  name: HelpMyAgent Domain Security
  slug: helpmyagent-com-domain-security
  summary_line: TLSv1.3
slug: helpmyagent-com
tags:
- Artificial Intelligence
- Agents
- Platform
- Automation
website: https://helpmyagent.com/
---
