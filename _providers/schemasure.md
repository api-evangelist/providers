---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SchemaSure Agentic Access
  operation_count: 7
  slug: schemasure-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 4
apis:
- baseURL: https://schemasure.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Health API from SchemaSure — 1 operation(s) for health.
  name: SchemaSure Health API
  slug: schemasure-health-api
- baseURL: https://schemasure.com
  baseurl_source: spec
  description: The Image extraction · x402 V2 API from SchemaSure — 1 operation(s) for image extraction · x402 v2.
  name: SchemaSure Image extraction · x402 V2 API
  slug: schemasure-image-extraction-x402-v2-api
- baseURL: https://schemasure.com
  baseurl_source: spec
  description: The Legacy V1 evaluation API API from SchemaSure — 1 operation(s) for legacy v1 evaluation api.
  name: SchemaSure Legacy V1 evaluation API
  slug: schemasure-legacy-v1-evaluation-api-api
- baseURL: https://schemasure.com
  baseurl_source: spec
  description: The Primary x402 V2 API API from SchemaSure — 1 operation(s) for primary x402 v2 api.
  name: SchemaSure Primary x402 V2 API
  slug: schemasure-primary-x402-v2-api-api
- baseURL: https://chrono.schemasure.com
  baseurl_source: declared
  description: The Business Time API from SchemaSure — 1 operation(s) for business time.
  name: SchemaSure Business Time API
  slug: schemasure-business-time-api
- baseURL: https://chainstate.schemasure.com
  baseurl_source: declared
  description: The Chain API from SchemaSure — 1 operation(s) for chain.
  name: SchemaSure Chain API
  slug: schemasure-chain-api
- baseURL: https://allowance.schemasure.com
  baseurl_source: declared
  description: The Guard API from SchemaSure — 1 operation(s) for guard.
  name: SchemaSure Guard API
  slug: schemasure-guard-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/schemasure/capabilities/schemasure-capability-edges.yml
  title: SchemaSure Business Capability Map
  type: CapabilityMap
  url: capabilities/schemasure-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/schemasure/lifecycle/schemasure-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/schemasure-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/schemasure/agentic-access/schemasure-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schemasure-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/schemasure/finops/schemasure-finops.yml
  title: ''
  type: FinOps
  url: finops/schemasure-finops.yml
- group: design
  href: https://artifacts.apis.io/schemasure/rules/schemasure-rules.yml
  title: ''
  type: Spectral
  url: rules/schemasure-rules.yml
- group: design
  href: https://artifacts.apis.io/schemasure/json-ld/schemasure-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schemasure-context.jsonld
- group: design
  href: https://artifacts.apis.io/schemasure/vocabulary/schemasure-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schemasure-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/schemasure/a2a/schemasure-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/schemasure-a2a.yml
- group: other
  href: https://artifacts.apis.io/schemasure/hosts/schemasure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schemasure-hosts.yml
- group: build
  href: https://artifacts.apis.io/schemasure/integrations/schemasure-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/schemasure-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/schemasure/vendors/schemasure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schemasure-vendors.yml
- group: other
  href: https://artifacts.apis.io/schemasure/overlays/schemasure-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/schemasure-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://schemasure.com
- group: auth
  href: https://artifacts.apis.io/schemasure/security/schemasure-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/schemasure-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/schemasure/security/schemasure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schemasure-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/schemasure/well-known/schemasure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schemasure-well-known.yml
- group: auth
  href: https://artifacts.apis.io/schemasure/well-known/schemasure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/schemasure-security.txt
- group: auth
  href: https://artifacts.apis.io/schemasure/security/schemasure-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/schemasure-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/schemasure/packages/schemasure-packages.yml
  title: ''
  type: Packages
  url: packages/schemasure-packages.yml
- group: build
  href: https://artifacts.apis.io/schemasure/packages/schemasure-packages.yml
  title: ''
  type: SDKs
  url: packages/schemasure-packages.yml
- group: agent
  href: https://artifacts.apis.io/schemasure/mcp/schemasure-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/schemasure-mcp.yml
- group: design
  href: https://artifacts.apis.io/schemasure/conformance/schemasure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schemasure-conformance.yml
- group: design
  href: https://artifacts.apis.io/schemasure/lifecycle/schemasure-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/schemasure-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/schemasure/authentication/schemasure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schemasure-authentication.yml
- group: start
  href: https://artifacts.apis.io/schemasure/sandbox/schemasure-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/schemasure-sandbox.yml
- group: design
  href: https://artifacts.apis.io/schemasure/conventions/schemasure-conventions.yml
  title: ''
  type: Conventions
  url: conventions/schemasure-conventions.yml
- group: design
  href: https://artifacts.apis.io/schemasure/data-model/schemasure-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schemasure-data-model.yml
- group: agent
  href: https://artifacts.apis.io/schemasure/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/schemasure/plans/schemasure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schemasure-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/schemasure/rate-limits/schemasure-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/schemasure-rate-limits.yml
- group: other
  title: ''
  type: APIsJson
  url: https://schemasure.com/apis.json
- group: commercial
  title: ''
  type: Pricing
  url: https://schemasure.com/.well-known/pricing.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://schemasure.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schemasure.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@schemasure.com
- group: commercial
  href: https://artifacts.apis.io/schemasure/terms/schemasure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/schemasure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/schemasure/privacy/schemasure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/schemasure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/schemasure/eligibility/schemasure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/schemasure-eligibility.yml
created: '2026-07-19'
description: Structured data extraction API that converts unstructured text or HTML into JSON guaranteed to validate against a caller-supplied JSON Schema, or returns a typed error at no charge. Access is gated by x402 pay-per-call micropayments (USDC on Base), with no accounts or API keys.
finops:
- has_sources: true
  method: derived
  name: SchemaSure Finops
  primary_unit: successful extraction
  service_category: ''
  slug: schemasure-finops
  template: false
image: https://schemasure.com/icon.svg
json_schemas:
- name: ExtractRequest
  property_count: 4
  slug: schemasure-extract-request
- name: ExtractSuccess
  property_count: 2
  slug: schemasure-extract-success
- name: ImageExtractRequest
  property_count: 3
  slug: schemasure-image-extract-request
jsonld:
- class_count: 4
  name: Schemasure Context
  property_count: 7
  slug: schemasure-context
layout: provider
mcp_servers:
- description: First-party MCP client, local-stdio only (npx -y @noamjose/schemasure); no hosted endpoint — /mcp probed 404 on 2026-09-03.
  name: SchemaSure MCP Server
  slug: schemasure-mcp-yml
modified: '2026-09-03'
name: SchemaSure
nav: Providers
network: true
overview: 'SchemaSure publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Health API, Image extraction · x402 V2 API, Legacy V1 evaluation API, and 4 more. Tagged areas include Structured Data Extraction, text-to-JSON, JSON Schema, Document Parsing, and Data Cleaning.


  The SchemaSure catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SchemaSure''s developer surface includes authentication, sandbox, pricing, support, and 34 more developer resources.'
plans:
- name: SchemaSure Plans Pricing
  plan_count: 2
  slug: schemasure-plans-pricing
- name: SchemaSure Price Estimates
  plan_count: 0
  slug: schemasure-price-estimates
random_paper: 32
rate_limits:
- limit_count: 0
  name: SchemaSure Rate Limits
  slug: schemasure-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: SchemaSure API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 1
  slug: schemasure-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.93
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/schemasure/schemasure-2026-09-02T154524.png
security:
- kind: authentication
  name: SchemaSure Authentication
  slug: schemasure-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SchemaSure Domain Security
  slug: schemasure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SchemaSure Vulnerability Disclosure
  slug: schemasure-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: schemasure-extract-image-to-schema
  slug: schemasure-extract-image-to-schema
  url: https://artifacts.apis.io/schemasure/skills/schemasure-extract-image-to-schema.md
- name: schemasure-extract-text-to-schema
  slug: schemasure-extract-text-to-schema
  url: https://artifacts.apis.io/schemasure/skills/schemasure-extract-text-to-schema.md
slug: schemasure
tags:
- Structured Data Extraction
- text-to-JSON
- JSON Schema
- Document Parsing
- Data Cleaning
- LLM Tooling
- AI Agents
- x402 Micropayments
- Agent-Native
- A2A
- MCP
website: https://schemasure.com
---
