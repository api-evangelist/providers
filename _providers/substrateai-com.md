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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Substrate AI Agentic Access
  operation_count: 13
  slug: substrateai-com-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- description: 'Free public remote MCP server (Streamable HTTP, no account or API key) over Substrate''s directory of US healthcare payers: payer search and lookup, payer IDs and transaction capabilities, provider pho'
  name: Substrate Payer Directory MCP
  slug: payer-directory-mcp
- description: Authenticated remote MCP server (Streamable HTTP, OAuth 2.1 authorization code with PKCE) that submits or resumes an idempotent US healthcare claim-status inquiry, elicits payer-specific inputs, and r
  name: Substrate Claim Status MCP
  slug: claim-status-mcp
- baseURL: https://api.substrateai.com
  baseurl_source: declared
  description: The Eligibility Checks API from Substrate AI, for eligibility checks.
  name: Substrate AI Eligibility Checks API
  slug: substrateai-com-eligibility-checks-api
- baseURL: https://api.substrateai.com
  baseurl_source: declared
  description: The Encounters API from Substrate AI, for encounters.
  name: Substrate AI Encounters API
  slug: substrateai-com-encounters-api
- baseURL: https://api.substrateai.com
  baseurl_source: declared
  description: 'Predict, before the visit, whether the planned services will be covered. Post the scheduled order with whatever you know about it, then poll the prescreen until it is `completed`; there is no webhook '
  name: Substrate AI Prescreens API
  slug: substrateai-com-prescreens-api
- baseURL: https://api.substrateai.com
  baseurl_source: declared
  description: 'Configure where Substrate POSTs webhook events. Each event body is a `WebhookEvent` (see schemas). Events: `encounter.created`, `encounter.processing_started`, `encounter.processing_completed`, `encou'
  name: Substrate AI Webhook Settings API
  slug: substrateai-com-webhook-settings-api
artifact_total: 26
common:
- group: build
  href: https://artifacts.apis.io/substrateai-com/packages/substrateai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/substrateai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/substrateai-com/packages/substrateai-com-packages.yml
  title: ''
  type: Packages
  url: packages/substrateai-com-packages.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/errors/substrateai-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/substrateai-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/substrateai-com/agentic-access/substrateai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/substrateai-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/substrateai-com/rate-limits/substrateai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/substrateai-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/substrateai-com/plans/substrateai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/substrateai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/rules/substrateai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/substrateai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/json-ld/substrateai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/substrateai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/substrateai-com/vocabulary/substrateai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/substrateai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/substrateai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/data-model/substrateai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/substrateai-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/substrateai-com/changelog/substrateai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/substrateai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/conventions/substrateai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/substrateai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/conventions/substrateai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/substrateai-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.substrateai.com/
- group: auth
  href: https://artifacts.apis.io/substrateai-com/security/substrateai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/substrateai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/substrateai-com/security/substrateai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/substrateai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/substrateai-com/security/substrateai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/substrateai-com-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/substrateai-com/lifecycle/substrateai-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/substrateai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/lifecycle/substrateai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/substrateai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/errors/substrateai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/substrateai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/substrateai-com/conformance/substrateai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/substrateai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/substrateai-com/llms/substrateai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/substrateai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/substrateai-com/a2a/substrateai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/substrateai-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/substrateai-com/mcp/substrateai-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/substrateai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/substrateai-com/mcp/substrateai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/substrateai-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/substrateai-com/well-known/substrateai-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/substrateai-com-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/substrateai-com/well-known/substrateai-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/substrateai-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/substrateai-com/well-known/substrateai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/substrateai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/substrateai-com/well-known/substrateai-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/substrateai-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/substrateai-com/well-known/substrateai-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/substrateai-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/substrateai-com/well-known/substrateai-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/substrateai-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/substrateai-com/well-known/substrateai-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/substrateai-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/substrateai-com/well-known/substrateai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/substrateai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/substrateai-com/hosts/substrateai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/substrateai-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/substrateai-com/integrations/substrateai-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/substrateai-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/substrateai-com/vendors/substrateai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/substrateai-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.substrateai.com/team/ayo-omojola
- group: auth
  href: https://artifacts.apis.io/substrateai-com/scopes/substrateai-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/substrateai-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/substrateai-com/authentication/substrateai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/substrateai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/substrateai-com/security/substrateai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/substrateai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.substrateai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.substrateai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.substrateai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.substrateai.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.substrateai.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.substrateai.com/get-started
- group: start
  title: ''
  type: Login
  url: https://substrateai.com/login
- group: start
  title: ''
  type: SignUp
  url: https://api.substrateai.com/users/sign_up
- group: company
  title: ''
  type: Newsroom
  url: https://www.substrateai.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.substrateai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.substrateai.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.substrateai.com
- group: operate
  title: ''
  type: Support
  url: https://www.substrateai.com/help
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.substrateai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.substrateai.com/products/claim-status
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.substrateai.com/privacy
created: '2026-12-23'
description: 'Substrate AI (Substrate AI Inc.) builds autonomous agents for healthcare revenue-cycle work: claim status, eligibility, appeals, payment posting, credit balance, payer policy and pre-visit coverage prescreens (Substrate ARC). Its developer API lets healthcare systems submit encounters, launch claim-status workflows, read eligibility checks, run prescreens and receive signed lifecycle webhooks. It also runs a free, authless public Payer Directory MCP server over US payer IDs, phone lines, policies, BCBS prefixes and claim-status routes, an OAuth-protected Claim Status MCP server, and an A2A agent answering its public FAQ.'
image: https://cdn.prod.website-files.com/6943a12c7ff63aee4ba25b8b/698e176a4603133f9ff29193_97e3257b99ce02fc09b7c9f44f840874_og.png
json_schemas:
- name: EligibilityCheckPageResponse
  property_count: 2
  slug: substrateai-com-eligibility-check-page-response
- name: EncounterListResponse
  property_count: 2
  slug: substrateai-com-encounter-list-response
- name: EncounterPageResponse
  property_count: 2
  slug: substrateai-com-encounter-page-response
- name: Encounter
  property_count: 21
  slug: substrateai-com-encounter
- name: PrescreenRequest
  property_count: 9
  slug: substrateai-com-prescreen-request
- name: WebhookSettings
  property_count: 6
  slug: substrateai-com-webhook-settings
jsonld:
- class_count: 63
  name: Substrateai Com Context
  property_count: 283
  slug: substrateai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.substrateai.com; 16 tools listed.
  name: Substrate AI MCP Server
  slug: substrateai-com-mcp-yml
modified: '2026-12-24'
name: Substrate AI
nav: Providers
network: true
overview: 'Substrate AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Eligibility Checks API, Encounters API, Prescreens API, and 3 more. Tagged areas include Healthcare, Revenue Cycle Management, Claims, Eligibility, and Payers.


  The Substrate AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Substrate AI''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, getting-started guide, signup flow, and 50 more developer resources.'
plans:
- name: Substrate AI Plans Pricing
  plan_count: 2
  slug: substrateai-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Substrate AI Rate Limits
  slug: substrateai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Substrate AI API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: substrateai-com-rules
scopes:
- name: Substrate AI Scopes
  scope_count: 7
  slug: substrateai-com-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 12.1
      score: 40.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.41
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 55.2
    discoverability: 88.3
    operational_transparency: 73.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Substrate AI Authentication
  slug: substrateai-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Substrate AI Domain Security
  slug: substrateai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Substrate AI Vulnerability Disclosure
  slug: substrateai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Substrate AI Trust Center
  slug: substrateai-com-trust-center
  summary_line: SOC 2 Type 2
skill_count: 3
skills:
- name: substrateai-com-configure-webhook-settings
  slug: substrateai-com-configure-webhook-settings
  url: https://artifacts.apis.io/substrateai-com/skills/substrateai-com-configure-webhook-settings.md
- name: substrateai-com-predict-prescreen-coverage
  slug: substrateai-com-predict-prescreen-coverage
  url: https://artifacts.apis.io/substrateai-com/skills/substrateai-com-predict-prescreen-coverage.md
- name: substrateai-com-process-encounter
  slug: substrateai-com-process-encounter
  url: https://artifacts.apis.io/substrateai-com/skills/substrateai-com-process-encounter.md
slug: substrateai-com
tags:
- Healthcare
- Revenue Cycle Management
- Claims
- Eligibility
- Payers
- MCP
- A2A
- Agent-Native
- AI Agents
- Webhook
website: https://www.substrateai.com/
---
