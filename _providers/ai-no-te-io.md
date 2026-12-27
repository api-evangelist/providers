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
    agent_card: flavored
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: AINS Brain Agentic Access
  operation_count: 14
  slug: ai-no-te-io-agentic-access
  summary_line: 14 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-brain.ai-no-te.io
  baseurl_source: declared
  description: Export or delete everything stored for an end user. Never refused for balance.
  name: AINS Brain End users API
  slug: ai-no-te-io-end-users-api
- baseURL: https://api-brain.ai-no-te.io
  baseurl_source: declared
  description: Store, recall, correct and read the history of an end user's facts.
  name: AINS Brain Memory API
  slug: ai-no-te-io-memory-api
- baseURL: https://api-brain.ai-no-te.io
  baseurl_source: declared
  description: Whether the API is answering and can serve memory.
  name: AINS Brain Service API
  slug: ai-no-te-io-service-api
- baseURL: https://api-brain.ai-no-te.io
  baseurl_source: declared
  description: Let one end user use another's memory under a grant, and see every call made under it. Free.
  name: AINS Brain Sharing API
  slug: ai-no-te-io-sharing-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/ai-no-te-io/agentic-access/ai-no-te-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ai-no-te-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ai-no-te-io/rate-limits/ai-no-te-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ai-no-te-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ai-no-te-io/plans/ai-no-te-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-no-te-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/rules/ai-no-te-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ai-no-te-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/json-ld/ai-no-te-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ai-no-te-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/vocabulary/ai-no-te-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ai-no-te-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ai-no-te-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/data-model/ai-no-te-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ai-no-te-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ai-no-te-io/changelog/ai-no-te-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ai-no-te-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/conventions/ai-no-te-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ai-no-te-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/conventions/ai-no-te-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ai-no-te-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/ai-no-te-io/sandbox/ai-no-te-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ai-no-te-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://dev-brain.ai-no-te.io/docs/security
- group: operate
  title: ''
  type: Deprecation
  url: https://dev-brain.ai-no-te.io/docs/terms
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/lifecycle/ai-no-te-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ai-no-te-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/errors/ai-no-te-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ai-no-te-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/errors/ai-no-te-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ai-no-te-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ai-no-te-io/conformance/ai-no-te-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-no-te-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ai-no-te-io/llms/ai-no-te-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-no-te-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ai-no-te-io/a2a/ai-no-te-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ai-no-te-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/ai-no-te-io/mcp/ai-no-te-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ai-no-te-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ai-no-te-io/mcp/ai-no-te-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ai-no-te-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ai-no-te-io/well-known/ai-no-te-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ai-no-te-io-security.txt
- group: auth
  href: https://artifacts.apis.io/ai-no-te-io/well-known/ai-no-te-io-dev-brain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ai-no-te-io-dev-brain-security.txt
- group: auth
  href: https://artifacts.apis.io/ai-no-te-io/well-known/ai-no-te-io-askdesk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ai-no-te-io-askdesk-security.txt
- group: auth
  href: https://artifacts.apis.io/ai-no-te-io/well-known/ai-no-te-io-ai-no-te-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ai-no-te-io-ai-no-te-security.txt
- group: agent
  href: https://artifacts.apis.io/ai-no-te-io/well-known/ai-no-te-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai-no-te-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ai-no-te-io/hosts/ai-no-te-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ai-no-te-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ai-no-te-io/integrations/ai-no-te-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ai-no-te-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ai-no-te-io/vendors/ai-no-te-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ai-no-te-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ai-no-te-io/packages/ai-no-te-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ai-no-te-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ai-no-te-io/packages/ai-no-te-io-packages.yml
  title: ''
  type: Packages
  url: packages/ai-no-te-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ai-no-te-io/authentication/ai-no-te-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ai-no-te-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://brain.ai-no-te.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev-brain.ai-no-te.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dev-brain.ai-no-te.io/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://dev-brain.ai-no-te.io/docs/api/ains-brain-api
- group: start
  title: ''
  type: GettingStarted
  url: https://dev-brain.ai-no-te.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://askdesk.union-mate.com/s/ains-brain
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/union-mate
- group: commercial
  title: ''
  type: Pricing
  url: https://dev-brain.ai-no-te.io/docs/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev-brain.ai-no-te.io/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev-brain.ai-no-te.io/docs/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev-brain.ai-no-te.io/docs/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://dev-brain.ai-no-te.io/docs/status
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/union-mate/ains-brain-sdk
- group: start
  title: ''
  type: SignUp
  url: https://dev-brain.ai-no-te.io/
- group: auth
  href: https://artifacts.apis.io/ai-no-te-io/security/ai-no-te-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ai-no-te-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ai-no-te-io/security/ai-no-te-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-no-te-io-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://dev-brain.ai-no-te.io/docs/legal/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dev-brain.ai-no-te.io/docs/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://dev-brain.ai-no-te.io/docs/legal/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://dev-brain.ai-no-te.io/docs/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://dev-brain.ai-no-te.io/docs/privacy
created: '2026-12-24'
description: AINS Brain is a long-term memory API for the end users of AI apps and agents, built by UNION MATE PTY LTD (Australia) and hosted in Tokyo. Developers send raw end-user text over HTTPS; the service extracts dated facts, recalls them with their verbatim source sentence (now or as of any past time), keeps the history of every change, separates updates from facts that were never true, supports revocable sharing grants between end users, and exports or hard-deletes one end user's data for free. It ships official TypeScript, Python, Go and Rust SDKs, a stdio MCP server (ains-brain-mcp), an Agent Skill and prepaid usage pricing. The same team also runs Project Mate, a shared work-list API for agents.
image: https://brain.ai-no-te.io/img/og-card.png
json_schemas:
- name: CorrectionRequest
  property_count: 4
  slug: ai-no-te-io-correction-request
- name: ExportResponse
  property_count: 3
  slug: ai-no-te-io-export-response
- name: GrantRequest
  property_count: 3
  slug: ai-no-te-io-grant-request
- name: RecallRequest
  property_count: 4
  slug: ai-no-te-io-recall-request
- name: RequestStatusResponse
  property_count: 5
  slug: ai-no-te-io-request-status-response
- name: RetainResponse
  property_count: 5
  slug: ai-no-te-io-retain-response
jsonld:
- class_count: 26
  name: Ai No Te Io Context
  property_count: 51
  slug: ai-no-te-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 8 tools listed.
  name: AINS Brain MCP server
  slug: ains-brain-mcp-server
modified: '2026-12-24'
name: AINS Brain
nav: Providers
network: true
overview: 'AINS Brain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including End users API, Memory API, Service API, and 1 more. Tagged areas include Company, Artificial Intelligence, Agents, Memory, and MCP.


  The AINS Brain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AINS Brain''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 47 more developer resources.'
plans:
- name: AINS Brain Plans Pricing
  plan_count: 4
  slug: ai-no-te-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: AINS Brain Rate Limits
  slug: ai-no-te-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: AINS Brain API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 2
  slug: ai-no-te-io-rules
score:
  band: exemplar
  composite: 70.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.8
      facet: regulatory
      mean: 15.1
      score: 47.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.28
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 69.2
    discoverability: 81.7
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AINS Brain Authentication
  slug: ai-no-te-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AINS Brain Domain Security
  slug: ai-no-te-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AINS Brain Vulnerability Disclosure
  slug: ai-no-te-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: ains-brain-correct-a-fact
  slug: ai-no-te-io-correct-a-fact
  url: https://artifacts.apis.io/ai-no-te-io/skills/ai-no-te-io-correct-a-fact.md
- name: ains-brain-privacy-exit
  slug: ai-no-te-io-privacy-exit
  url: https://artifacts.apis.io/ai-no-te-io/skills/ai-no-te-io-privacy-exit.md
- name: ains-brain-remember-and-recall
  slug: ai-no-te-io-remember-and-recall
  url: https://artifacts.apis.io/ai-no-te-io/skills/ai-no-te-io-remember-and-recall.md
slug: ai-no-te-io
tags:
- Company
- Artificial Intelligence
- Agents
- Memory
- MCP
- Long-Term Memory
- Privacy
- SDK
website: https://brain.ai-no-te.io/
---
