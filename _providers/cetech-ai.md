---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Cyan Eclipse Technologies Agentic Access
  operation_count: 14
  slug: cetech-ai-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 2
apis:
- description: 'Remote, read-only, unauthenticated MCP server over the Cyan Eclipse product catalog: list and search products with their published Test Bench status, company facts, and the Eclipse Bazaar registry inc'
  name: Cyan Eclipse Catalog MCP
  slug: catalog-mcp
- baseURL: https://cetech.ai/trust
  baseurl_source: declared
  description: The Agent API from Cyan Eclipse Technologies, for agent.
  name: Cyan Eclipse Technologies Agent API
  slug: cetech-ai-agent-api
- baseURL: https://connect.cetech.ai/gt-api
  baseurl_source: declared
  description: The Health API from Cyan Eclipse Technologies, for health.
  name: Cyan Eclipse Technologies Health API
  slug: cetech-ai-health-api
- baseURL: https://cetech.ai/trust
  baseurl_source: declared
  description: The Status API from Cyan Eclipse Technologies, for status.
  name: Cyan Eclipse Technologies Status API
  slug: cetech-ai-status-api
- baseURL: https://connect.cetech.ai/gt-api
  baseurl_source: declared
  description: The Tools API from Cyan Eclipse Technologies, for tools.
  name: Cyan Eclipse Technologies Tools API
  slug: cetech-ai-tools-api
- baseURL: https://cetech.ai/trust
  baseurl_source: declared
  description: The Validation API from Cyan Eclipse Technologies, for validation.
  name: Cyan Eclipse Technologies Validation API
  slug: cetech-ai-validation-api
- baseURL: https://cetech.ai/trust
  baseurl_source: declared
  description: The Verdict API from Cyan Eclipse Technologies, for verdict.
  name: Cyan Eclipse Technologies Verdict API
  slug: cetech-ai-verdict-api
- baseURL: https://connect.cetech.ai/gt-api
  baseurl_source: declared
  description: The Verify API from Cyan Eclipse Technologies, for verify.
  name: Cyan Eclipse Technologies Verify API
  slug: cetech-ai-verify-api
artifact_total: 28
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://cetech.ai/trust/mcp
- group: agent
  href: https://artifacts.apis.io/cetech-ai/agentic-access/cetech-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cetech-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cetech-ai/rate-limits/cetech-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cetech-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cetech-ai/plans/cetech-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cetech-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cetech-ai/rules/cetech-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cetech-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cetech-ai/json-ld/cetech-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cetech-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cetech-ai/vocabulary/cetech-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cetech-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cetech-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cetech-ai/data-model/cetech-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cetech-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/cetech-ai/conventions/cetech-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cetech-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cetech-ai/security/cetech-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cetech-ai-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cetech.ai/terms-api.html
- group: design
  href: https://artifacts.apis.io/cetech-ai/lifecycle/cetech-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cetech-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cetech-ai/errors/cetech-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cetech-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cetech-ai/conformance/cetech-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cetech-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cetech-ai/llms/cetech-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cetech-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/cetech-ai/well-known/cetech-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cetech-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/cetech-ai/well-known/cetech-ai-eclipsebazaar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cetech-ai-eclipsebazaar-security.txt
- group: agent
  href: https://artifacts.apis.io/cetech-ai/well-known/cetech-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cetech-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cetech-ai/hosts/cetech-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cetech-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cetech-ai/integrations/cetech-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cetech-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/cetech-ai/packages/cetech-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cetech-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cetech-ai/packages/cetech-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cetech-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/cetech-ai/authentication/cetech-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cetech-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cetech.ai/
- group: auth
  href: https://artifacts.apis.io/cetech-ai/security/cetech-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cetech-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cetech-ai/security/cetech-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cetech-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cetech.ai/agents/
- group: docs
  title: ''
  type: Documentation
  url: https://cetech.ai/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://connect.cetech.ai/gt-api/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://connect.cetech.ai/gt-api/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cetech.ai/index.html#pilot
- group: operate
  title: ''
  type: Support
  url: https://cetech.ai/contact.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CYAN-ECLIPSE-TECHNOLOGIES-LLC
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cetech.ai/terms-api.html
- group: commercial
  title: Website Terms
  type: TermsOfService
  url: https://cetech.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cetech.ai/privacy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cetech.ai/privacy.html
created: '2026-12-24'
description: 'Cyan Eclipse Technologies LLC (cetech.ai) builds trust and provenance infrastructure for the agent economy: the Ground-Truth API answers sanctions, product-recall, tender and legislative-duty lookups from sealed official-source records, every answer carrying a recomputable seal reference; the free Trust API and MCP verify its Test Bench verdicts and on-chain anchored receipts; and it runs Cyan Eclipse Bazaar, a catalog of bench-evaluated MCP servers. It publishes a large family of MCP servers, including Cyan Eclipse Agent Wallet MCP (a sandbox agent wallet with spending caps, allowlists, human approvals and a kill switch), distributed as remote endpoints, PyPI packages and GHCR images.'
image: https://cetech.ai/cetech-logo.png
json_schemas:
- name: DutySearchRequest
  property_count: 6
  slug: cetech-ai-duty-search-request
- name: HealthResponse
  property_count: 4
  slug: cetech-ai-health-response
- name: RecallCheckResponse
  property_count: 9
  slug: cetech-ai-recall-check-response
- name: SanctionsCheckRequest
  property_count: 2
  slug: cetech-ai-sanctions-check-request
- name: SanctionsCheckResponse
  property_count: 9
  slug: cetech-ai-sanctions-check-response
- name: TenderSearchResponse
  property_count: 8
  slug: cetech-ai-tender-search-response
jsonld:
- class_count: 22
  name: Cetech Ai Context
  property_count: 61
  slug: cetech-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Cyan Eclipse Technologies MCP Server
  slug: mcp
- description: Remote MCP server at cetech.ai; 5 tools listed.
  name: Cyan Eclipse Technologies MCP Server
  slug: cetech-catalog
- description: ''
  name: Bazaar MCP (hosted)
  slug: bazaar-mcp-hosted
- description: ''
  name: Verbatim MCP (hosted)
  slug: verbatim-mcp-hosted
modified: '2026-12-24'
name: Cyan Eclipse Technologies
nav: Providers
network: true
overview: 'Cyan Eclipse Technologies publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent API, Health API, Status API, and 5 more. Tagged areas include Company, Provenance, Sanctions Screening, MCP, and Agentic Payments.


  The Cyan Eclipse Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cyan Eclipse Technologies'' developer surface includes authentication, documentation, API reference, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: Cyan Eclipse Technologies Plans Pricing
  plan_count: 11
  slug: cetech-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Cyan Eclipse Technologies Rate Limits
  slug: cetech-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Cyan Eclipse Technologies API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: cetech-ai-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 19.5
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.27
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
    contract_quality: 64.8
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cyan Eclipse Technologies Authentication
  slug: cetech-ai-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Cyan Eclipse Technologies Domain Security
  slug: cetech-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cyan Eclipse Technologies Vulnerability Disclosure
  slug: cetech-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: cetech-ai-sanctions-screen-and-verify
  slug: cetech-ai-sanctions-screen-and-verify
  url: https://artifacts.apis.io/cetech-ai/skills/cetech-ai-sanctions-screen-and-verify.md
- name: cetech-ai-verify-bench-verdict
  slug: cetech-ai-verify-bench-verdict
  url: https://artifacts.apis.io/cetech-ai/skills/cetech-ai-verify-bench-verdict.md
slug: cetech-ai
tags:
- Company
- Provenance
- Sanctions Screening
- MCP
- Agentic Payments
- Data Verification
- Compliance
- Procurement
- Product Recalls
- x402
website: https://cetech.ai/
---
