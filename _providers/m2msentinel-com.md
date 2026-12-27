---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: M2M Sentinel Agentic Access
  operation_count: 27
  slug: m2msentinel-com-agentic-access
  summary_line: 27 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.m2msentinel.com
  baseurl_source: declared
  description: Static contract capability observations. Requires an API key or a settled x402 payment.
  name: M2M Sentinel Capabilities API
  slug: m2msentinel-com-capabilities-api
- baseURL: https://api.m2msentinel.com
  baseurl_source: declared
  description: Live no-wallet analysis of a fixed sample allowlist.
  name: M2M Sentinel Demo API
  slug: m2msentinel-com-demo-api
- baseURL: https://api.m2msentinel.com
  baseurl_source: declared
  description: Key self-service. Requires the key itself.
  name: M2M Sentinel Keys API
  slug: m2msentinel-com-keys-api
- baseURL: https://api.m2msentinel.com
  baseurl_source: declared
  description: Sourced Base market data. Requires an API key or a settled x402 payment.
  name: M2M Sentinel Market API
  slug: m2msentinel-com-market-api
- baseURL: https://api.m2msentinel.com
  baseurl_source: declared
  description: Model Context Protocol (MCP) streamable HTTP and Server-Sent Events transports.
  name: M2M Sentinel MCP API
  slug: m2msentinel-com-mcp-api
- baseURL: https://api.m2msentinel.com
  baseurl_source: declared
  description: Free-tier and paid key provisioning. No credential required.
  name: M2M Sentinel Onboarding API
  slug: m2msentinel-com-onboarding-api
- baseURL: https://api.m2msentinel.com
  baseurl_source: declared
  description: Temporary, explicitly enabled operator bootstrap utilities. These routes are disabled by default.
  name: M2M Sentinel Operator API
  slug: m2msentinel-com-operator-api
- baseURL: https://api.m2msentinel.com
  baseurl_source: declared
  description: Health and capability discovery. No credential required.
  name: M2M Sentinel Status API
  slug: m2msentinel-com-status-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/m2msentinel-com/capabilities/m2msentinel-com-capability-edges.yml
  title: M2M Sentinel Business Capability Map
  type: CapabilityMap
  url: capabilities/m2msentinel-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/m2msentinel-com/agentic-access/m2msentinel-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/m2msentinel-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/m2msentinel-com/plans/m2msentinel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/m2msentinel-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/m2msentinel-com/rules/m2msentinel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/m2msentinel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/m2msentinel-com/json-ld/m2msentinel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/m2msentinel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/m2msentinel-com/vocabulary/m2msentinel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/m2msentinel-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/m2msentinel-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/m2msentinel-com/data-model/m2msentinel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/m2msentinel-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/m2msentinel-com/changelog/m2msentinel-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/m2msentinel-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://m2msentinel.com/security.html
- group: auth
  href: https://artifacts.apis.io/m2msentinel-com/authentication/m2msentinel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/m2msentinel-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/m2msentinel-com/errors/m2msentinel-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/m2msentinel-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/m2msentinel-com/conformance/m2msentinel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/m2msentinel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/m2msentinel-com/llms/m2msentinel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/m2msentinel-com-llms.txt
- group: build
  href: https://artifacts.apis.io/m2msentinel-com/mcp/m2msentinel-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/m2msentinel-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/m2msentinel-com/mcp/m2msentinel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/m2msentinel-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/m2msentinel-com/well-known/m2msentinel-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/m2msentinel-com-security.txt
- group: auth
  href: https://artifacts.apis.io/m2msentinel-com/well-known/m2msentinel-com-m2msentinel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/m2msentinel-com-m2msentinel-security.txt
- group: auth
  href: https://artifacts.apis.io/m2msentinel-com/well-known/m2msentinel-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/m2msentinel-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/m2msentinel-com/well-known/m2msentinel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/m2msentinel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/m2msentinel-com/hosts/m2msentinel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/m2msentinel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/m2msentinel-com/vendors/m2msentinel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/m2msentinel-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/m2msentinel-com/packages/m2msentinel-com-packages.yml
  title: ''
  type: SDKs
  url: packages/m2msentinel-com-packages.yml
- group: build
  href: https://artifacts.apis.io/m2msentinel-com/packages/m2msentinel-com-packages.yml
  title: ''
  type: Packages
  url: packages/m2msentinel-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/m2msentinel-com/security/m2msentinel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/m2msentinel-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/m2msentinel-com/security/m2msentinel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m2msentinel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.m2msentinel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.m2msentinel.com/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.m2msentinel.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.m2msentinel.com/index.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.m2msentinel.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.m2msentinel.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.m2msentinel.com/privacy.html
created: '2026-11-17'
description: M2M Sentinel provides a platform for JavaScript and TypeScript integration fixes, offering a free inquiry service for API, SDK, MCP, or x402 integration issues. It includes paid diagnostic and fix services, a sandbox environment, API documentation, pricing plans, and resources for developers to troubleshoot and improve their blockchain and smart contract integrations.
json_schemas:
- name: AggregateStats
  property_count: 9
  slug: m2msentinel-com-aggregate-stats
- name: AuditResponse
  property_count: 3
  slug: m2msentinel-com-audit-response
- name: PublicProductEvent
  property_count: 0
  slug: m2msentinel-com-public-product-event
- name: Status
  property_count: 12
  slug: m2msentinel-com-status
- name: TransactionPreflightRequest
  property_count: 6
  slug: m2msentinel-com-transaction-preflight-request
- name: TransactionPreflightResponse
  property_count: 24
  slug: m2msentinel-com-transaction-preflight-response
jsonld:
- class_count: 40
  name: M2Msentinel Com Context
  property_count: 188
  slug: m2msentinel-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.m2msentinel.com requiring an API key.
  name: M2M Sentinel MCP Server
  slug: m2msentinel-com-mcp-yml
modified: '2026-11-17'
name: M2M Sentinel
nav: Providers
network: true
overview: 'M2M Sentinel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Capabilities API, Demo API, Keys API, and 5 more. Tagged areas include Company, Integration, JavaScript, TypeScript, and Blockchain.


  The M2M Sentinel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  M2M Sentinel''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 27 more developer resources.'
plans:
- name: M2M Sentinel Plans Pricing
  plan_count: 13
  slug: m2msentinel-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: M2M Sentinel API Rules
  rule_count: 67
  severity_counts:
    error: 55
    hint: 0
    info: 6
    warn: 6
  slug: m2msentinel-com-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.36
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 48.3
    discoverability: 81.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/m2msentinel-com/m2msentinel-com-2026-12-08T225647.png
security:
- kind: authentication
  name: M2M Sentinel Authentication
  slug: m2msentinel-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: M2M Sentinel Domain Security
  slug: m2msentinel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: M2M Sentinel Vulnerability Disclosure
  slug: m2msentinel-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: m2msentinel-com-key-rotation
  slug: m2msentinel-com-key-rotation
  url: https://artifacts.apis.io/m2msentinel-com/skills/m2msentinel-com-key-rotation.md
- name: m2msentinel-com-onboarding
  slug: m2msentinel-com-onboarding
  url: https://artifacts.apis.io/m2msentinel-com/skills/m2msentinel-com-onboarding.md
- name: m2msentinel-com-stream-mcp
  slug: m2msentinel-com-stream-mcp
  url: https://artifacts.apis.io/m2msentinel-com/skills/m2msentinel-com-stream-mcp.md
slug: m2msentinel-com
tags:
- Company
- Integration
- JavaScript
- TypeScript
- Blockchain
website: https://www.m2msentinel.com/
---
