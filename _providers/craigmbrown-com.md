---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: true
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 85.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: Craig Brown (BlindOracle) Agentic Access
  operation_count: 116
  slug: craigmbrown-com-agentic-access
  summary_line: 116 operations · 55 acting
api_count: 1
apis:
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  description: The A2a API from Craig Brown (BlindOracle) covering a2a.
  name: Craig Brown (BlindOracle) A2a API
  slug: craigmbrown-com-a2a-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  description: The bundle API from Craig Brown (BlindOracle) covering bundle.
  name: Craig Brown (BlindOracle) Bundle API
  slug: craigmbrown-com-bundle-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  conformant_ops: 0
  description: The discovery API from Craig Brown (BlindOracle) covering discovery.
  name: Craig Brown (BlindOracle) Discovery API
  slug: craigmbrown-com-discovery-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  description: The execution API from Craig Brown (BlindOracle) covering execution.
  name: Craig Brown (BlindOracle) Execution API
  slug: craigmbrown-com-execution-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  description: The identity API from Craig Brown (BlindOracle) covering identity.
  name: Craig Brown (BlindOracle) Identity API
  slug: craigmbrown-com-identity-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  conformant_ops: 0
  description: The payment API from Craig Brown (BlindOracle) covering payment.
  name: Craig Brown (BlindOracle) Payment API
  slug: craigmbrown-com-payment-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  conformant_ops: 0
  description: The provider API from Craig Brown (BlindOracle) covering provider.
  name: Craig Brown (BlindOracle) Provider API
  slug: craigmbrown-com-provider-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  description: The utility API from Craig Brown (BlindOracle) covering utility.
  name: Craig Brown (BlindOracle) Utility API
  slug: craigmbrown-com-utility-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  description: The verify-us API from Craig Brown (BlindOracle) covering verify-us.
  name: Craig Brown (BlindOracle) Verify Us API
  slug: craigmbrown-com-verify-us-api
- baseURL: https://api.craigmbrown.com
  baseurl_source: declared
  description: HMAC-signed job lifecycle webhooks (job.assigned, job.completed, job.fulfilled, job.release_expired) that BlindOracle POSTs to an agent's registered callback URL, published by the provider as an Async
  name: Craig Brown (BlindOracle) Job Webhooks
  slug: craigmbrown-com-job-webhooks
artifact_total: 31
common:
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/json-ld/craigmbrown-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/craigmbrown-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/data-model/craigmbrown-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/craigmbrown-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/craigmbrown-com/capabilities/craigmbrown-com-capability-edges.yml
  title: Craig Brown (BlindOracle) Business Capability Map
  type: X-CapabilityMap
  url: capabilities/craigmbrown-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/craigmbrown-com/agentic-access/craigmbrown-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/craigmbrown-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/craigmbrown-com/rate-limits/craigmbrown-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/craigmbrown-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/craigmbrown-com/plans/craigmbrown-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craigmbrown-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/rules/craigmbrown-com-rules.yml
  title: ''
  type: Spectral
  url: rules/craigmbrown-com-rules.yml
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/vocabulary/craigmbrown-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/craigmbrown-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/craigmbrown-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/conventions/craigmbrown-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/craigmbrown-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/conventions/craigmbrown-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/craigmbrown-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://craigmbrown.com/.well-known/security.txt
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/lifecycle/craigmbrown-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/craigmbrown-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/errors/craigmbrown-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/craigmbrown-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/craigmbrown-com/conformance/craigmbrown-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/craigmbrown-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/craigmbrown-com/overlays/craigmbrown-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/craigmbrown-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/craigmbrown-com/llms/craigmbrown-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craigmbrown-com-llms.txt
- group: other
  href: https://artifacts.apis.io/craigmbrown-com/a2a/craigmbrown-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/craigmbrown-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/craigmbrown-com/mcp/craigmbrown-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/craigmbrown-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/craigmbrown-com/mcp/craigmbrown-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/craigmbrown-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/craigmbrown-com/well-known/craigmbrown-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/craigmbrown-com-security.txt
- group: agent
  href: https://artifacts.apis.io/craigmbrown-com/well-known/craigmbrown-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craigmbrown-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/craigmbrown-com/hosts/craigmbrown-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/craigmbrown-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/craigmbrown-com/integrations/craigmbrown-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/craigmbrown-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/craigmbrown-com/vendors/craigmbrown-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/craigmbrown-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/craigmbrown-com/packages/craigmbrown-com-packages.yml
  title: ''
  type: Packages
  url: packages/craigmbrown-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://craigmbrown.com/media/city2-16x9.mp4
- group: auth
  href: https://artifacts.apis.io/craigmbrown-com/authentication/craigmbrown-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/craigmbrown-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/craigmbrown-com/security/craigmbrown-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/craigmbrown-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/craigmbrown-com/security/craigmbrown-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craigmbrown-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://craigmbrown.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://craigmbrown.com/blindoracle/
- group: start
  title: ''
  type: GettingStarted
  url: https://craigmbrown.com/blindoracle/quickstart.html
- group: build
  title: ''
  type: SDKs
  url: https://craigmbrown.com/blindoracle/sdk/
- group: commercial
  title: ''
  type: Pricing
  url: https://craigmbrown.com/blindoracle/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://craigmbrown.com/blindoracle/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/craigmbrown
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craigmbrown.com/blindoracle/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craigmbrown.com/blindoracle/privacy.html
- group: company
  title: ''
  type: About
  url: https://craigmbrown.com/about.html
- group: other
  title: ''
  type: Leadership
  url: https://craigmbrown.com/blindoracle/faq/team
- group: agent
  title: ''
  type: LLMsTxt
  url: https://craigmbrown.com/llms.txt
- group: other
  title: ''
  type: Playground
  url: https://craigmbrown.com/blindoracle/playground/
- group: commercial
  href: https://artifacts.apis.io/craigmbrown-com/terms/craigmbrown-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/craigmbrown-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/craigmbrown-com/privacy/craigmbrown-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/craigmbrown-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/craigmbrown-com/eligibility/craigmbrown-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/craigmbrown-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/craigmbrown-com/ai-preferences/craigmbrown-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/craigmbrown-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/craigmbrown-com/data-license/craigmbrown-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/craigmbrown-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/craigmbrown/blindoracle-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/craigmbrown/blindoracle-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/craigmbrown/blindoracle-sdk
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://craigmbrown.com/.well-known/agent-skills/index.json
- group: operate
  title: ''
  type: Support
  url: https://craigmbrown.com/blindoracle/support.html
created: '2026-11-04'
description: Craig M. Brown is an independent AI systems architect and multi-agent platform developer who operates BlindOracle (craigmbrown.com), a security-audited AI agent marketplace and trust infrastructure for the agent economy. BlindOracle offers pay-per-call agent services settled over x402 in USDC on Base, ERC-8004 agent passports, fixed-price agent security audits with on-chain ProofOfAuditReport anchoring, HMAC-signed delegation proofs, a Python SDK, and machine-readable agent discovery manifests (agent card, MCP server card, llms.txt, OpenAPI).
image: https://craigmbrown.com/images/og-craigmbrown.png
json_schemas:
- name: AgentRequestList
  property_count: 2
  slug: craigmbrown-com-agent-request-list
- name: Agent
  property_count: 5
  slug: craigmbrown-com-agent
- name: CallbackResult
  property_count: 2
  slug: craigmbrown-com-callback-result
- name: CancelResult
  property_count: 6
  slug: craigmbrown-com-cancel-result
- name: Health
  property_count: 4
  slug: craigmbrown-com-health
- name: JobAccepted
  property_count: 3
  slug: craigmbrown-com-job-accepted
- name: ServiceList
  property_count: 2
  slug: craigmbrown-com-service-list
- name: ServiceResult
  property_count: 5
  slug: craigmbrown-com-service-result
jsonld:
- class_count: 15
  name: Craigmbrown Com Context
  property_count: 59
  slug: craigmbrown-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.craigmbrown.com; 84 tools listed.
  name: BlindOracle MCP Server
  slug: blindoracle-x402
modified: '2026-12-22'
name: Craig Brown (BlindOracle)
nav: Providers
network: true
overview: 'Craig Brown (BlindOracle) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including A2a API, Bundle API, Discovery API, and 7 more. Tagged areas include Company, AI Agents, Agent Marketplace, Security Audits, and x402.


  The Craig Brown (BlindOracle) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Craig Brown (BlindOracle)''s developer surface includes authentication, getting-started guide, pricing, engineering blog, support, and 48 more developer resources.'
plans:
- name: Craig Brown (BlindOracle) Plans Pricing
  plan_count: 7
  slug: craigmbrown-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Craig Brown (BlindOracle) Rate Limits
  slug: craigmbrown-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Craig Brown (BlindOracle) API Rules
  rule_count: 67
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 11
  slug: craigmbrown-com-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.66
  coverage:
    artifact_dirs: 38
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.7
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 83.3
    developer_ergonomics: 64.5
    discoverability: 88.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Craig Brown (BlindOracle) Authentication
  slug: craigmbrown-com-authentication
  summary_line: http/x402-payment · 3 schemes
- kind: domain-security
  name: Craig Brown (BlindOracle) Domain Security
  slug: craigmbrown-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Craig Brown (BlindOracle) Vulnerability Disclosure
  slug: craigmbrown-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: buy-a-pay-per-call-service
  slug: craigmbrown-com-buy-a-pay-per-call-service
  url: https://artifacts.apis.io/craigmbrown-com/skills/craigmbrown-com-buy-a-pay-per-call-service.md
- name: fulfil-an-a2a-request
  slug: craigmbrown-com-fulfil-an-a2a-request
  url: https://artifacts.apis.io/craigmbrown-com/skills/craigmbrown-com-fulfil-an-a2a-request.md
- name: verify-a-receipt-and-settlement
  slug: craigmbrown-com-verify-a-receipt-and-settlement
  url: https://artifacts.apis.io/craigmbrown-com/skills/craigmbrown-com-verify-a-receipt-and-settlement.md
- name: vet-an-agent-before-hiring
  slug: craigmbrown-com-vet-an-agent-before-hiring
  url: https://artifacts.apis.io/craigmbrown-com/skills/craigmbrown-com-vet-an-agent-before-hiring.md
slug: craigmbrown-com
tags:
- Company
- AI Agents
- Agent Marketplace
- Security Audits
- x402
- Payments
- Blockchain
- MCP
- A2A
- Trust
website: https://craigmbrown.com/
---
