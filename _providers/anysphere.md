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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Anysphere Agentic Access
  operation_count: 18
  slug: anysphere-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: The Agents API from Anysphere — 11 operation(s) for agents.
  name: Anysphere Agents API
  phrasing_intents:
  - id: createAgent
    intent: Create a Cloud Agent and run it
    question: How do I create a Cloud Agent that starts by running a prompt?
  - id: listAgents
    intent: List my Cloud Agents
    question: Which Cloud Agents have I created?
  - id: getAgent
    intent: Get a Cloud Agent's metadata
    question: What are the durable settings of one of my Cloud Agents?
  - id: deleteAgent
    intent: Permanently delete a Cloud Agent
    question: How do I permanently delete a Cloud Agent?
  - id: createRun
    intent: Send a follow-up prompt to a Cloud Agent
    question: How do I ask a Cloud Agent to keep working on a pull request?
  - id: listRuns
    intent: List the runs of a Cloud Agent
    question: What runs has a Cloud Agent completed?
  - id: getRun
    intent: Get a Cloud Agent run's status
    question: Has a particular run on my Cloud Agent finished?
  - id: streamRun
    intent: Stream events from a Cloud Agent run
    question: Can I stream the events of a Cloud Agent run in real time?
  phrasing_ops: 14
  slug: anysphere-agents-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: The Me API from Anysphere — 1 operation(s) for me.
  name: Anysphere Me API
  phrasing_intents:
  - id: getApiKeyInfo
    intent: Get information about my API key
    question: Which user account does my current API key belong to?
  phrasing_ops: 1
  slug: anysphere-me-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: The Models API from Anysphere — 1 operation(s) for models.
  name: Anysphere Models API
  phrasing_intents:
  - id: listModels
    intent: List model IDs for agents
    question: Which model IDs can I pass to an agent?
  phrasing_ops: 1
  slug: anysphere-models-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: The Repositories API from Anysphere — 1 operation(s) for repositories.
  name: Anysphere Repositories API
  phrasing_intents:
  - id: listRepositories
    intent: List GitHub repositories
    question: Which GitHub repositories can my Cursor agent access?
  phrasing_ops: 1
  slug: anysphere-repositories-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: The Sub Tokens API from Anysphere — 1 operation(s) for sub tokens.
  name: Anysphere Sub Tokens API
  phrasing_intents:
  - id: createSubToken
    intent: Create a one-hour worker token for a My Machines agent
    question: How do I get a temporary token for a My Machines worker to act as a team member?
  phrasing_ops: 1
  slug: anysphere-sub-tokens-api
artifact_total: 40
asyncapis:
- description: ''
  name: Anysphere Webhooks
  slug: anysphere-webhooks
collections:
- collection_type: postman
  name: Cursor Cloud Agents API
  slug: postman-anysphere-agents-api
- collection_type: postman
  name: Cursor Cloud Agents Me API
  slug: postman-anysphere-me-api
- collection_type: postman
  name: Cursor Cloud Agents Models API
  slug: postman-anysphere-models-api
- collection_type: postman
  name: Cursor Cloud Agents Repositories API
  slug: postman-anysphere-repositories-api
- collection_type: postman
  name: Cursor Cloud Agents Sub Tokens API
  slug: postman-anysphere-sub-tokens-api
- collection_type: open
  name: Cursor Cloud Agents API
  slug: open-anysphere-agents-api
- collection_type: open
  name: Cursor Cloud Agents Me API
  slug: open-anysphere-me-api
- collection_type: open
  name: Cursor Cloud Agents Models API
  slug: open-anysphere-models-api
- collection_type: open
  name: Cursor Cloud Agents Repositories API
  slug: open-anysphere-repositories-api
- collection_type: open
  name: Cursor Cloud Agents Sub Tokens API
  slug: open-anysphere-sub-tokens-api
common:
- group: agent
  href: https://artifacts.apis.io/anysphere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/anysphere/finops/anysphere-finops.yml
  title: ''
  type: FinOps
  url: finops/anysphere-finops.yml
- group: design
  href: https://artifacts.apis.io/anysphere/rules/anysphere-rules.yml
  title: ''
  type: Spectral
  url: rules/anysphere-rules.yml
- group: design
  href: https://artifacts.apis.io/anysphere/json-ld/anysphere-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anysphere-context.jsonld
- group: design
  href: https://artifacts.apis.io/anysphere/vocabulary/anysphere-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anysphere-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/anysphere/asyncapi/anysphere-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/anysphere-webhooks.yml
- group: design
  href: https://artifacts.apis.io/anysphere/errors/anysphere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anysphere-problem-types.yml
- group: other
  href: https://artifacts.apis.io/anysphere/hosts/anysphere-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anysphere-hosts.yml
- group: other
  href: https://artifacts.apis.io/anysphere/vendors/anysphere-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anysphere-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://anysphere.inc
- group: commercial
  href: https://artifacts.apis.io/anysphere/plans/anysphere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anysphere-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/anysphere/overview
- group: auth
  href: https://artifacts.apis.io/anysphere/security/anysphere-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anysphere-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://cursor.com/security
- group: auth
  href: https://artifacts.apis.io/anysphere/security/anysphere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anysphere-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anysphere/security/anysphere-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anysphere-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cursor.com/security
- group: agent
  href: https://artifacts.apis.io/anysphere/agentic-access/anysphere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anysphere-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anysphere/authentication/anysphere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anysphere-authentication.yml
- group: design
  href: https://artifacts.apis.io/anysphere/conventions/anysphere-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anysphere-conventions.yml
- group: design
  href: https://artifacts.apis.io/anysphere/errors/anysphere-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/anysphere-error-codes.yml
- group: design
  href: https://artifacts.apis.io/anysphere/conformance/anysphere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anysphere-conformance.yml
- group: design
  href: https://artifacts.apis.io/anysphere/data-model/anysphere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anysphere-data-model.yml
- group: operate
  href: https://artifacts.apis.io/anysphere/rate-limits/anysphere-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anysphere-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/anysphere/lifecycle/anysphere-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anysphere-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cursor.com
- group: operate
  href: https://artifacts.apis.io/anysphere/changelog/anysphere-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anysphere-changelog.yml
- group: agent
  href: https://artifacts.apis.io/anysphere/well-known/anysphere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anysphere-well-known.yml
- group: auth
  href: https://artifacts.apis.io/anysphere/well-known/anysphere-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anysphere-security.txt
- group: build
  href: https://artifacts.apis.io/anysphere/cli/anysphere-cli.yml
  title: ''
  type: CLI
  url: cli/anysphere-cli.yml
- group: agent
  href: https://artifacts.apis.io/anysphere/mcp/anysphere-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/anysphere-mcp.yml
- group: other
  href: https://artifacts.apis.io/anysphere/overlays/anysphere-cloud-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anysphere-cloud-agents-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cursor.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://cursor.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cursor.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cursor.com/docs/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://forum.cursor.com
- group: company
  title: ''
  type: Blog
  url: https://cursor.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cursor
- group: commercial
  title: ''
  type: Pricing
  url: https://cursor.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cursor.com/dashboard/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cursor.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cursor.com/privacy
- group: commercial
  href: https://artifacts.apis.io/anysphere/terms/anysphere-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anysphere-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anysphere/privacy/anysphere-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anysphere-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anysphere/compliance/anysphere-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anysphere-compliance.yml
- group: other
  href: https://artifacts.apis.io/anysphere/eligibility/anysphere-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anysphere-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anysphere/ai-preferences/anysphere-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anysphere-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anysphere/data-license/anysphere-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anysphere-data-license.yml
coverage:
  checked: '2026-12-13'
  detail: Cursor documentation at https://cursor.com/docs returns a JavaScript‑rendered page with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://cursor.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Anysphere is the applied-research company behind Cursor, the AI-native code editor and agent platform. Beyond the desktop app, Cursor ships a public Cloud Agents REST API (https://api.cursor.com) that lets developers programmatically create autonomous coding agents, submit prompt runs, stream run events over SSE, and retrieve produced artifacts, plus an Admin API for team member/usage/spend management and a first-party terminal CLI (the `agent` binary). Authentication is a dashboard-issued API key over HTTP Basic/Bearer. This profile was surfaced as a Thrive Capital portfolio company and enriched from Cursor's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Anysphere Finops
  primary_unit: user
  service_category: ''
  slug: anysphere-finops
  template: false
image: https://cursor.com/apple-touch-icon.png
json_schemas:
- name: Agent
  property_count: 13
  slug: anysphere-agent
- name: AgentUsageResponse
  property_count: 2
  slug: anysphere-agent-usage-response
- name: ApiKeyInfo
  property_count: 6
  slug: anysphere-api-key-info
- name: CreateAgentRequest
  property_count: 13
  slug: anysphere-create-agent-request
- name: CreateRunRequest
  property_count: 3
  slug: anysphere-create-run-request
- name: CreateSubTokenRequest
  property_count: 2
  slug: anysphere-create-sub-token-request
- name: CreateSubTokenResponse
  property_count: 4
  slug: anysphere-create-sub-token-response
- name: ListAgentsResponse
  property_count: 2
  slug: anysphere-list-agents-response
- name: ListModelsResponse
  property_count: 1
  slug: anysphere-list-models-response
- name: ListRepositoriesResponse
  property_count: 1
  slug: anysphere-list-repositories-response
- name: Run
  property_count: 8
  slug: anysphere-run
jsonld:
- class_count: 38
  name: Anysphere Context
  property_count: 75
  slug: anysphere-context
layout: provider
modified: '2026-07-17'
name: Anysphere
nav: Providers
network: true
overview: 'Anysphere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Me API, Models API, and 2 more. Tagged areas include Company, Developer Tools, Artificial Intelligence, Code Editor, and Coding Agents.


  The Anysphere catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Anysphere''s developer surface includes authentication, changelog, CLI, documentation, API reference, getting-started guide, support, and 42 more developer resources.'
plans:
- name: Anysphere Plans Pricing
  plan_count: 4
  slug: anysphere-plans-pricing
- name: Anysphere Price Estimates
  plan_count: 0
  slug: anysphere-price-estimates
random_paper: 15
rate_limits:
- limit_count: 7
  name: Anysphere Rate Limits
  slug: anysphere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Anysphere API Rules
  rule_count: 65
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 5
  slug: anysphere-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.05
  coverage:
    artifact_dirs: 48
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 74.1
    developer_ergonomics: 44.7
    discoverability: 73.2
    operational_transparency: 71.4
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anysphere/anysphere-2026-07-25T200524.png
security:
- kind: authentication
  name: Anysphere Authentication
  slug: anysphere-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Anysphere Domain Security
  slug: anysphere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anysphere Vulnerability Disclosure
  slug: anysphere-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Anysphere Trust Center
  slug: anysphere-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: create-and-monitor-a-cursor-cloud-agent
  slug: anysphere-create-cloud-agent
  url: https://artifacts.apis.io/anysphere/skills/anysphere-create-cloud-agent.md
- name: send-a-follow-up-prompt-and-reconcile-agent-usage
  slug: anysphere-follow-up-run
  url: https://artifacts.apis.io/anysphere/skills/anysphere-follow-up-run.md
slug: anysphere
tags:
- Company
- Developer Tools
- Artificial Intelligence
- Code Editor
- Coding Agents
- Cloud Agents
- Developer Productivity
- IDE
website: https://anysphere.inc
---
