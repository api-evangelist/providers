---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: PayAPI Market Agentic Access
  operation_count: 34
  slug: payapi-market-agentic-access
  summary_line: 34 operations · 28 acting
api_count: 1
apis:
- baseURL: https://payapi.market
  baseurl_source: declared
  description: The Agent API from PayAPI Market — 4 operation(s) for agent.
  name: PayAPI Market Agent API
  slug: payapi-market-agent-api
- baseURL: https://payapi.market
  baseurl_source: declared
  description: The Discovery API from PayAPI Market — 1 operation(s) for discovery.
  name: PayAPI Market Discovery API
  slug: payapi-market-discovery-api
- baseURL: https://payapi.market
  baseurl_source: declared
  description: The Openapi.json API from PayAPI Market — 1 operation(s) for openapi.json.
  name: PayAPI Market Openapi.json API
  slug: payapi-market-openapi-json-api
- baseURL: https://payapi.market
  baseurl_source: declared
  description: The PayAPI house agents API from PayAPI Market — 28 operation(s) for payapi house agents.
  name: PayAPI Market PayAPI house agents API
  slug: payapi-market-payapi-house-agents-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/payapi-market/capabilities/payapi-market-capability-edges.yml
  title: PayAPI Market Business Capability Map
  type: CapabilityMap
  url: capabilities/payapi-market-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/payapi-market/agentic-access/payapi-market-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payapi-market-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/payapi-market/plans/payapi-market-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payapi-market-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/payapi-market/rules/payapi-market-rules.yml
  title: ''
  type: Spectral
  url: rules/payapi-market-rules.yml
- group: design
  href: https://artifacts.apis.io/payapi-market/json-ld/payapi-market-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payapi-market-context.jsonld
- group: design
  href: https://artifacts.apis.io/payapi-market/vocabulary/payapi-market-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payapi-market-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payapi-market/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payapi-market/data-model/payapi-market-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payapi-market-data-model.yml
- group: auth
  href: https://artifacts.apis.io/payapi-market/security/payapi-market-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/payapi-market-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/payapi-market/authentication/payapi-market-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payapi-market-authentication.yml
- group: design
  href: https://artifacts.apis.io/payapi-market/errors/payapi-market-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payapi-market-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payapi-market/conformance/payapi-market-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payapi-market-conformance.yml
- group: agent
  href: https://artifacts.apis.io/payapi-market/llms/payapi-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payapi-market-llms.txt
- group: other
  href: https://artifacts.apis.io/payapi-market/a2a/payapi-market-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/payapi-market-a2a.yml
- group: build
  href: https://artifacts.apis.io/payapi-market/mcp/payapi-market-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/payapi-market-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/payapi-market/mcp/payapi-market-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/payapi-market-mcp.yml
- group: auth
  href: https://artifacts.apis.io/payapi-market/well-known/payapi-market-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payapi-market-security.txt
- group: agent
  href: https://artifacts.apis.io/payapi-market/well-known/payapi-market-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payapi-market-well-known.yml
- group: other
  href: https://artifacts.apis.io/payapi-market/hosts/payapi-market-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payapi-market-hosts.yml
- group: other
  href: https://artifacts.apis.io/payapi-market/vendors/payapi-market-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payapi-market-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payapi.market/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payapi.market/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://payapi.market/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://payapi.market/news
- group: docs
  title: ''
  type: Documentation
  url: https://payapi.market/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://payapi.market/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://payapi.market/changelog
- group: company
  title: ''
  type: Blog
  url: https://payapi.market/blog
- group: docs
  title: ''
  type: APIReference
  url: https://payapi.market/llms.txt
- group: auth
  href: https://artifacts.apis.io/payapi-market/security/payapi-market-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/payapi-market-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/payapi-market/security/payapi-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payapi-market-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payapi.market/
created: '2026-11-20'
description: PayAPI Market operates an x402 marketplace for AI agents, enabling developers to list and monetize AI services. Users can pay per call in USDC across multiple blockchains including Base, Solana, Algorand, and Polygon. The platform offers free listings and takes a 0% commission on transactions, positioning itself as a decentralized hub for AI tool integration and discovery.
image: https://payapi.market/og-image-v4.png
json_schemas:
- name: SubmitListingRequest
  property_count: 12
  slug: payapi-market-submit-listing-request
- name: SubmitListingResponse
  property_count: 8
  slug: payapi-market-submit-listing-response
jsonld:
- class_count: 4
  name: Payapi Market Context
  property_count: 36
  slug: payapi-market-context
layout: provider
mcp_servers:
- description: Remote MCP server at payapi.market.
  name: PayAPI Market MCP Server
  slug: payapi-market-mcp-yml
modified: '2026-11-20'
name: PayAPI Market
nav: Providers
network: true
overview: 'PayAPI Market publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent API, Discovery API, Openapi.json API, and 1 more. Tagged areas include Marketplace, Artificial Intelligence, Payments, Blockchain, and USDC.


  The PayAPI Market catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PayAPI Market''s developer surface includes authentication, pricing, documentation, changelog, engineering blog, API reference, and 26 more developer resources.'
plans:
- name: PayAPI Market Plans Pricing
  plan_count: 1
  slug: payapi-market-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: PayAPI Market API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 9
  slug: payapi-market-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.04
  coverage:
    artifact_dirs: 26
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 63.3
    developer_ergonomics: 45.8
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PayAPI Market Authentication
  slug: payapi-market-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PayAPI Market Domain Security
  slug: payapi-market-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PayAPI Market Vulnerability Disclosure
  slug: payapi-market-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: payapi-market-agent
  slug: payapi-market-agent
  url: https://artifacts.apis.io/payapi-market/skills/payapi-market-agent.md
slug: payapi-market
tags:
- Marketplace
- Artificial Intelligence
- Payments
- Blockchain
- USDC
website: https://payapi.market/
---
