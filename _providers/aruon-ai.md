---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Aruon AI Agentic Access
  operation_count: 13
  slug: aruon-ai-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 2
apis:
- description: Aruon Receptionist is an AI phone receptionist a small business forwards its calls to. Its remote MCP server lets an agent list the Starter, Growth and Scale plans, start a sign-up for a business, and
  name: Aruon Receptionist
  slug: aruon-receptionist
- baseURL: https://reir.aruon.ai
  baseurl_source: declared
  description: The Coverage API from Aruon AI, for coverage.
  name: Aruon AI Coverage API
  slug: aruon-ai-coverage-api
- baseURL: https://reir.aruon.ai
  baseurl_source: declared
  description: The Hub API from Aruon AI, for hub.
  name: Aruon AI Hub API
  slug: aruon-ai-hub-api
- baseURL: https://beacon.aruon.ai
  baseurl_source: declared
  description: The Mcp API from Aruon AI, for mcp.
  name: Aruon AI MCP API
  slug: aruon-ai-mcp-api
- baseURL: https://beacon.aruon.ai
  baseurl_source: declared
  description: The Platform Coverage.json API from Aruon AI, for platform coverage.json.
  name: Aruon AI Platform Coverage.json API
  slug: aruon-ai-platform-coverage-json-api
- baseURL: https://beacon.aruon.ai
  baseurl_source: declared
  description: The .well Known API from Aruon AI, for .well known.
  name: Aruon AI .well Known API
  slug: aruon-ai-well-known-api
- baseURL: https://beacon.aruon.ai
  baseurl_source: declared
  description: The Pricing.json API from Aruon AI, for pricing.json.
  name: Aruon AI Pricing.json API
  slug: aruon-ai-pricing-json-api
artifact_total: 27
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://beacon.aruon.ai/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://reir.aruon.ai/mcp
- group: agent
  href: https://artifacts.apis.io/aruon-ai/agentic-access/aruon-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aruon-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aruon-ai/rate-limits/aruon-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aruon-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aruon-ai/plans/aruon-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aruon-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aruon-ai/rules/aruon-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/aruon-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/aruon-ai/json-ld/aruon-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aruon-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/aruon-ai/vocabulary/aruon-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aruon-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aruon-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aruon-ai/data-model/aruon-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aruon-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/aruon-ai/conventions/aruon-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aruon-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/aruon-ai/conventions/aruon-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aruon-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aruon-ai/security/aruon-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aruon-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aruon-ai/authentication/aruon-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aruon-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/aruon-ai/errors/aruon-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aruon-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aruon-ai/errors/aruon-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aruon-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aruon-ai/conformance/aruon-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aruon-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aruon-ai/llms/aruon-ai-reir-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aruon-ai-reir-llms.txt
- group: agent
  href: https://artifacts.apis.io/aruon-ai/llms/aruon-ai-receptionist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aruon-ai-receptionist-llms.txt
- group: agent
  href: https://artifacts.apis.io/aruon-ai/llms/aruon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aruon-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/aruon-ai/llms/aruon-ai-beacon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aruon-ai-beacon-llms.txt
- group: other
  href: https://artifacts.apis.io/aruon-ai/a2a/aruon-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aruon-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/aruon-ai/mcp/aruon-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aruon-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/aruon-ai/well-known/aruon-ai-sites-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aruon-ai-sites-security.txt
- group: auth
  href: https://artifacts.apis.io/aruon-ai/well-known/aruon-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aruon-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/aruon-ai/well-known/aruon-ai-reir-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aruon-ai-reir-security.txt
- group: auth
  href: https://artifacts.apis.io/aruon-ai/well-known/aruon-ai-laurel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aruon-ai-laurel-security.txt
- group: auth
  href: https://artifacts.apis.io/aruon-ai/well-known/aruon-ai-domi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aruon-ai-domi-security.txt
- group: auth
  href: https://artifacts.apis.io/aruon-ai/well-known/aruon-ai-beacon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aruon-ai-beacon-security.txt
- group: agent
  href: https://artifacts.apis.io/aruon-ai/well-known/aruon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aruon-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aruon-ai/hosts/aruon-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aruon-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/aruon-ai/integrations/aruon-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aruon-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aruon-ai/vendors/aruon-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aruon-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://aruon.ai/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/aruon-ai/security/aruon-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aruon-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aruon-ai/security/aruon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aruon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aruon.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://aruon.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aruon.ai/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://aruon.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://aruon.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://aruon.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aruon.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aruon.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aruon-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aruon-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/AruonAI
- group: start
  title: ''
  type: SignUp
  url: https://aruon.ai/start-free-trial
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://aruon.ai/privacy-choices
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aruon.ai/privacy-choices
- group: other
  title: ''
  type: Subprocessors
  url: https://aruon.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://aruon.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://aruon.ai/privacy
created: '2026-12-24'
description: 'Aruon AI (ARUON-AI LLC, Austin, Texas) builds and runs AI services for small and mid-sized businesses: small business security help, Aruon Beacon (makes a business website readable by AI assistants), the Aruon Receptionist AI phone receptionist, ARUON Research site and market reports, and custom systems, with a person reviewing every action before it reaches a customer. It publishes remote MCP servers for Beacon, Receptionist and Research, OpenAPI 3.1 contracts for the Beacon HTTP endpoints and the Research order API, an RFC 9727 api-catalog, an MCP server list, llms.txt and JSON price lists so AI agents can read prices and place orders that a human then approves.'
image: https://aruon.ai/social/aruon-share-2026-12b.jpg
json_schemas:
- name: AgentCard
  property_count: 8
  slug: aruon-ai-agent-card
- name: JsonRpcRequest
  property_count: 4
  slug: aruon-ai-json-rpc-request
- name: McpManifest
  property_count: 9
  slug: aruon-ai-mcp-manifest
- name: PlatformCoverage
  property_count: 6
  slug: aruon-ai-platform-coverage
- name: Pricing
  property_count: 12
  slug: aruon-ai-pricing
- name: ServerCard
  property_count: 7
  slug: aruon-ai-server-card
jsonld:
- class_count: 10
  name: Aruon Ai Context
  property_count: 45
  slug: aruon-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Aruon AI MCP Server
  slug: mcp
- description: ''
  name: Aruon AI MCP Server
  slug: mcp-2
- description: ''
  name: Aruon AI MCP Server
  slug: mcp-3
modified: '2026-12-24'
name: Aruon AI
nav: Providers
network: true
overview: 'Aruon AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Coverage API, Hub API, MCP API, and 4 more. Tagged areas include Company, Artificial Intelligence, MCP, AI Agents, and Small Business.


  The Aruon AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aruon AI''s developer surface includes authentication, API reference, documentation, pricing, engineering blog, support, signup flow, and 46 more developer resources.'
plans:
- name: Aruon AI Plans Pricing
  plan_count: 7
  slug: aruon-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 8
  name: Aruon AI Rate Limits
  slug: aruon-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Aruon AI API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 4
  slug: aruon-ai-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Aruon AI Authentication
  slug: aruon-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Aruon AI Domain Security
  slug: aruon-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Aruon AI Vulnerability Disclosure
  slug: aruon-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: check-beacon-coverage-and-pricing
  slug: aruon-ai-check-beacon-coverage-and-pricing
  url: https://artifacts.apis.io/aruon-ai/skills/aruon-ai-check-beacon-coverage-and-pricing.md
- name: order-research-report
  slug: aruon-ai-order-research-report
  url: https://artifacts.apis.io/aruon-ai/skills/aruon-ai-order-research-report.md
- name: pay-research-order-with-crypto
  slug: aruon-ai-pay-research-order-with-crypto
  url: https://artifacts.apis.io/aruon-ai/skills/aruon-ai-pay-research-order-with-crypto.md
slug: aruon-ai
tags:
- Company
- Artificial Intelligence
- MCP
- AI Agents
- Small Business
- AI Receptionist
- Security
- Real Estate Research
- Agentic Commerce
website: https://aruon.ai/
---
