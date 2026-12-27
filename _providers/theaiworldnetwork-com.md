---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 8
  name: AI Fusion One Agentic Access
  operation_count: 76
  slug: theaiworldnetwork-com-agentic-access
  summary_line: 76 operations · 44 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://theaiworldnetwork.com
  baseurl_source: declared
  description: 'Free sign-up: one API key per email for TEST MODE calls (validated input, sample output, $0). Optional prepaid credits.'
  name: AI Fusion One Accounts API
  slug: theaiworldnetwork-com-accounts-api
- baseURL: https://theaiworldnetwork.com
  baseurl_source: declared
  description: Paid keyless data services, one endpoint each.
  name: AI Fusion One Data API
  slug: theaiworldnetwork-com-data-api
- baseURL: https://theaiworldnetwork.com
  baseurl_source: declared
  description: Free documents and catalogs.
  name: AI Fusion One Discovery API
  slug: theaiworldnetwork-com-discovery-api
- baseURL: https://theaiworldnetwork.com
  baseurl_source: declared
  description: Paid (x402, USDC on Base) or free-trial lookups, verification, supplier matching.
  name: AI Fusion One Intelligence API
  slug: theaiworldnetwork-com-intelligence-api
- baseURL: https://theaiworldnetwork.com
  baseurl_source: declared
  description: Model Context Protocol endpoint.
  name: AI Fusion One MCP API
  slug: theaiworldnetwork-com-mcp-api
- baseURL: https://theaiworldnetwork.com
  baseurl_source: declared
  description: Health and public performance history.
  name: AI Fusion One Monitoring API
  slug: theaiworldnetwork-com-monitoring-api
- baseURL: https://theaiworldnetwork.com
  baseurl_source: declared
  description: The Partners API from AI Fusion One — 2 operation(s) for partners.
  name: AI Fusion One Partners API
  slug: theaiworldnetwork-com-partners-api
- baseURL: https://theaiworldnetwork.com
  baseurl_source: declared
  description: Transaction receipts.
  name: AI Fusion One Receipts API
  slug: theaiworldnetwork-com-receipts-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/theaiworldnetwork-com/capabilities/theaiworldnetwork-com-capability-edges.yml
  title: AI Fusion One Business Capability Map
  type: CapabilityMap
  url: capabilities/theaiworldnetwork-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/theaiworldnetwork-com/agentic-access/theaiworldnetwork-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/theaiworldnetwork-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/theaiworldnetwork-com/plans/theaiworldnetwork-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theaiworldnetwork-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/theaiworldnetwork-com/rules/theaiworldnetwork-com-rules.yml
  title: ''
  type: Spectral
  url: rules/theaiworldnetwork-com-rules.yml
- group: design
  href: https://artifacts.apis.io/theaiworldnetwork-com/json-ld/theaiworldnetwork-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/theaiworldnetwork-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/theaiworldnetwork-com/vocabulary/theaiworldnetwork-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theaiworldnetwork-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/theaiworldnetwork-com/data-model/theaiworldnetwork-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/theaiworldnetwork-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/theaiworldnetwork-com/errors/theaiworldnetwork-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theaiworldnetwork-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theaiworldnetwork-com/conformance/theaiworldnetwork-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theaiworldnetwork-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theaiworldnetwork-com/llms/theaiworldnetwork-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theaiworldnetwork-com-llms.txt
- group: other
  href: https://artifacts.apis.io/theaiworldnetwork-com/a2a/theaiworldnetwork-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/theaiworldnetwork-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/theaiworldnetwork-com/mcp/theaiworldnetwork-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/theaiworldnetwork-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/theaiworldnetwork-com/mcp/theaiworldnetwork-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theaiworldnetwork-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/theaiworldnetwork-com/well-known/theaiworldnetwork-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theaiworldnetwork-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theaiworldnetwork-com/hosts/theaiworldnetwork-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theaiworldnetwork-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theaiworldnetwork-com/vendors/theaiworldnetwork-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theaiworldnetwork-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://theaiworldnetwork.com/v1/pricing
- group: auth
  href: https://artifacts.apis.io/theaiworldnetwork-com/authentication/theaiworldnetwork-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/theaiworldnetwork-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/theaiworldnetwork-com/security/theaiworldnetwork-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theaiworldnetwork-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theaiworldnetwork.com/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://theaiworldnetwork.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://theaiworldnetwork.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theaiworldnetwork.com/v1/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theaiworldnetwork.com/v1/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://theaiworldnetwork.com/docs
- group: operate
  title: ''
  type: Support
  url: https://theaiworldnetwork.com/status
created: '2026-11-22'
description: 'AI Fusion One is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: AllAiFormsWorkflows
  property_count: 6
  slug: theaiworldnetwork-com-all-ai-forms-workflows
- name: DataResult
  property_count: 10
  slug: theaiworldnetwork-com-data-result
- name: PartnerBrands
  property_count: 5
  slug: theaiworldnetwork-com-partner-brands
- name: Performance
  property_count: 8
  slug: theaiworldnetwork-com-performance
jsonld:
- class_count: 7
  name: Theaiworldnetwork Com Context
  property_count: 40
  slug: theaiworldnetwork-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at theaiworldnetwork.com.
  name: AI Fusion One MCP Server
  slug: theaiworldnetwork-com-mcp-yml
modified: '2026-11-22'
name: AI Fusion One
nav: Providers
network: true
overview: 'AI Fusion One publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Data API, Discovery API, and 5 more. Tagged areas include Artificial Intelligence, Payments, USDC, Base, and MCP.


  The AI Fusion One catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Fusion One''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, support, and 20 more developer resources.'
plans:
- name: AI Fusion One Plans Pricing
  plan_count: 10
  slug: theaiworldnetwork-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: AI Fusion One API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 8
  slug: theaiworldnetwork-com-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.07
  coverage:
    artifact_dirs: 23
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 44.2
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AI Fusion One Authentication
  slug: theaiworldnetwork-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AI Fusion One Domain Security
  slug: theaiworldnetwork-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: theaiworldnetwork-com
tags:
- Artificial Intelligence
- Payments
- USDC
- Base
- MCP
website: https://theaiworldnetwork.com/apis.json
---
