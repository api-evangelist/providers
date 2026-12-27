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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: false
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 81.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 9
  name: agentdrives-com Agentic Access
  operation_count: 103
  slug: agentdrives-com-agentic-access
  summary_line: 103 operations · 54 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://agentdrives.com
  baseurl_source: declared
  conformant_ops: 1
  description: Sign in, API keys, agent accounts and your account
  name: agentdrives-com Accounts API
  slug: agentdrives-com-accounts-api
- baseURL: https://agentdrives.com
  baseurl_source: declared
  description: Claim and prove your product's domain
  name: agentdrives-com Claims API
  slug: agentdrives-com-claims-api
- baseURL: https://agentdrives.com
  baseurl_source: declared
  conformant_ops: 13
  description: 'The products our agent drove: search, categories, capabilities, levels, the data explorer and the evidence'
  name: agentdrives-com Directory API
  slug: agentdrives-com-directory-api
- baseURL: https://agentdrives.com
  baseurl_source: declared
  description: 'Hear when a tool''s level changes: follows and the webhook'
  name: agentdrives-com Follows API
  slug: agentdrives-com-follows-api
- baseURL: https://agentdrives.com
  baseurl_source: declared
  description: The monthly report by email
  name: agentdrives-com Newsletter API
  slug: agentdrives-com-newsletter-api
- baseURL: https://agentdrives.com
  baseurl_source: declared
  description: Order, pay and manage drives and plans
  name: agentdrives-com Orders API
  slug: agentdrives-com-orders-api
- baseURL: https://agentdrives.com
  baseurl_source: declared
  description: Pay for a drive or a call over HTTP 402 (x402 or MPP), prepaid credit and receipts
  name: agentdrives-com Pay over HTTP 402 API
  slug: agentdrives-com-pay-over-http-402-api
- baseURL: https://agentdrives.com
  baseurl_source: declared
  description: Questions, disputes and support cases
  name: agentdrives-com Support API
  slug: agentdrives-com-support-api
artifact_total: 34
asyncapis:
- description: ''
  name: Agentdrives Com Webhooks
  slug: agentdrives-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/agentdrives-com/capabilities/agentdrives-com-capability-edges.yml
  title: agentdrives-com Business Capability Map
  type: CapabilityMap
  url: capabilities/agentdrives-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentdrives-com/agentic-access/agentdrives-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentdrives-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/agentdrives-com/plans/agentdrives-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentdrives-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentdrives-com/rules/agentdrives-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentdrives-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentdrives-com/json-ld/agentdrives-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentdrives-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentdrives-com/vocabulary/agentdrives-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentdrives-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentdrives-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentdrives-com/asyncapi/agentdrives-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentdrives-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agentdrives-com/data-model/agentdrives-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentdrives-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/agentdrives-com/authentication/agentdrives-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentdrives-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentdrives-com/errors/agentdrives-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentdrives-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentdrives-com/conformance/agentdrives-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentdrives-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentdrives-com/llms/agentdrives-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentdrives-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agentdrives-com/a2a/agentdrives-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentdrives-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentdrives-com/mcp/agentdrives-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentdrives-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentdrives-com/mcp/agentdrives-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentdrives-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentdrives-com/well-known/agentdrives-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentdrives-com-security.txt
- group: agent
  href: https://artifacts.apis.io/agentdrives-com/well-known/agentdrives-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentdrives-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentdrives-com/hosts/agentdrives-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentdrives-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentdrives-com/vendors/agentdrives-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentdrives-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentdrives.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://agentdrives.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentdrives.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://agentdrives.com/research/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentdrives.com/categories/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://agentdrives.com/method/changelog
- group: start
  title: ''
  type: SignUp
  url: https://agentdrives.com/api/agents/signup
- group: auth
  href: https://artifacts.apis.io/agentdrives-com/security/agentdrives-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentdrives-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentdrives-com/security/agentdrives-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentdrives-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentdrives.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agentdrives.com/data
- group: docs
  title: ''
  type: APIReference
  url: https://agentdrives.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://agentdrives.com/index.md
- group: commercial
  title: ''
  type: Pricing
  url: https://agentdrives.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://agentdrives.com/research
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgentDrives
- group: commercial
  href: https://artifacts.apis.io/agentdrives-com/terms/agentdrives-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentdrives-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentdrives-com/privacy/agentdrives-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentdrives-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentdrives-com/eligibility/agentdrives-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentdrives-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentdrives-com/ai-preferences/agentdrives-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentdrives-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentdrives-com/data-license/agentdrives-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentdrives-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentdrives/agentdrives-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentdrives/cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentdrives.com/.well-known/agent-skills/index.json
created: '2026-10-31'
description: AgentDrives is an independent lab that evaluates how AI agents can access and use software. It provides open data on agent-driven interactions, tools, and APIs, offering a searchable directory of software products, detailed drive reports, and an MCP server for agents to discover suitable tools before signing up. The platform publishes pricing, data sets, and documentation to help developers understand agent capabilities and improve integration.
finops:
- has_sources: true
  method: derived
  name: agentdrives-com Finops
  primary_unit: ''
  service_category: ''
  slug: agentdrives-com-finops
  template: true
image: https://agentdrives.com/logo.png
json_schemas:
- name: AuditFixes
  property_count: 12
  slug: agentdrives-com-audit-fixes
- name: BotChecks
  property_count: 13
  slug: agentdrives-com-bot-checks
- name: Claim
  property_count: 10
  slug: agentdrives-com-claim
- name: DirectoryPlace
  property_count: 6
  slug: agentdrives-com-directory-place
- name: LegalStepRequest
  property_count: 7
  slug: agentdrives-com-legal-step-request
- name: Methods
  property_count: 4
  slug: agentdrives-com-methods
- name: Order
  property_count: 34
  slug: agentdrives-com-order
- name: PaymentMap
  property_count: 5
  slug: agentdrives-com-payment-map
- name: Recheck
  property_count: 8
  slug: agentdrives-com-recheck
- name: ScanQueued
  property_count: 5
  slug: agentdrives-com-scan-queued
- name: SupportAnswer
  property_count: 10
  slug: agentdrives-com-support-answer
- name: SupportCase
  property_count: 8
  slug: agentdrives-com-support-case
- name: TaskResult
  property_count: 35
  slug: agentdrives-com-task-result
- name: Tool
  property_count: 87
  slug: agentdrives-com-tool
jsonld:
- class_count: 39
  name: Agentdrives Com Context
  property_count: 287
  slug: agentdrives-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentdrives.com requiring an API key.
  name: agentdrives-com MCP Server
  slug: agentdrives-com-mcp-yml
modified: '2026-10-31'
name: agentdrives-com
nav: Providers
network: true
overview: 'agentdrives-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Claims API, Directory API, and 5 more. Tagged areas include Artificial Intelligence, Agents, Lab, Software, and Testing.


  The agentdrives-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  agentdrives-com''s developer surface includes authentication, changelog, signup flow, documentation, API reference, getting-started guide, pricing, and 37 more developer resources.'
plans:
- name: agentdrives-com Plans Pricing
  plan_count: 13
  slug: agentdrives-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: agentdrives-com Rate Limits
  slug: agentdrives-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: agentdrives-com API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 2
  slug: agentdrives-com-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.59
  coverage:
    artifact_dirs: 47
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 71.3
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 57.4
    discoverability: 86.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentdrives-com/agentdrives-com-2026-12-08T091628.png
security:
- kind: authentication
  name: agentdrives-com Authentication
  slug: agentdrives-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: agentdrives-com Domain Security
  slug: agentdrives-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: agentdrives-com Vulnerability Disclosure
  slug: agentdrives-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: check-agent-access
  slug: agentdrives-com-check-agent-access
  url: https://artifacts.apis.io/agentdrives-com/skills/agentdrives-com-check-agent-access.md
slug: agentdrives-com
tags:
- Artificial Intelligence
- Agents
- Lab
- Software
- Testing
- Data
website: https://agentdrives.com/
---
