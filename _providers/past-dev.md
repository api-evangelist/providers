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
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: past-dev Agentic Access
  operation_count: 34
  slug: past-dev-agentic-access
  summary_line: 34 operations · 17 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.past.dev
  baseurl_source: declared
  description: Create and manage the audiences that scope data points.
  name: past-dev Audiences API
  phrasing_intents:
  - id: listAudiences
    intent: List audiences
    question: Which audiences exist in my project?
  - id: getAudience
    intent: Read an audience
    question: How many identities are in a given audience?
  - id: putAudience
    intent: Create or replace an audience
    question: How do I create a fixed audience of identities?
  - id: deleteAudience
    intent: Delete an audience
    question: How do I delete an audience?
  - id: recomputeAudience
    intent: Recompute an audience's members
    question: How do I refresh an audience's members from its rule?
  phrasing_ops: 5
  slug: past-dev-audiences-api
- baseURL: https://api.past.dev
  baseurl_source: declared
  description: Read what the platform did with what you sent, and what it costs.
  name: past-dev Debugging API
  phrasing_intents:
  - id: estimateIngestion
    intent: Cut and price an import before sending
    question: How do I estimate how much an import will cost before I send it?
  - id: explainIngestion
    intent: Explain why one send failed
    question: Why did one of my sends stop partway through?
  - id: listRequests
    intent: List API calls to this project
    question: Which API calls has my project made recently?
  - id: requestHistogram
    intent: Count calls per time bucket
    question: How many of my calls were accepted versus rejected over a time window?
  - id: getRequest
    intent: Read one API call with its request and response
    question: What did my API call look like and what did it return?
  - id: findTraceRoots
    intent: Find memories and sources matching a search
    question: What memories and sources match a search?
  - id: getTraceNode
    intent: Read one memory or source
    question: When did a memory arrive and when did it become searchable?
  - id: getLineage
    intent: Read what a memory was built from
    question: Which inputs built a given memory?
  phrasing_ops: 10
  slug: past-dev-debugging-api
- baseURL: https://api.past.dev
  baseurl_source: declared
  description: Manage customer-owned identities and traits.
  name: past-dev Identities API
  phrasing_intents:
  - id: upsertIdentity
    intent: Replace an identity's traits
    question: How do I create or overwrite all traits of an identity at once?
  - id: patchIdentity
    intent: Merge traits into an identity
    question: Can I add or change just some traits of an identity?
  - id: getIdentity
    intent: Read one identity
    question: What traits and audiences does a given identity have?
  - id: deleteIdentity
    intent: Delete an identity
    question: How do I remove an identity from audiences?
  - id: bulkUpsertIdentities
    intent: Replace traits for many identities
    question: Can I replace traits for up to 1,000 identities in one batch?
  - id: listIdentities
    intent: List identities
    question: Which identities exist in my project?
  phrasing_ops: 6
  slug: past-dev-identities-api
- baseURL: https://api.past.dev
  baseurl_source: declared
  description: Accept, observe, and forget source data.
  name: past-dev Ingestion API
  phrasing_intents:
  - id: ingest
    intent: Ingest a single timestamped source
    question: How do I send one timestamped source to Past Dev for processing?
  - id: ingestBatch
    intent: Ingest an ordered batch of sources
    question: Can I send up to 1,000 sources in one batch?
  - id: getIngestion
    intent: Check an ingestion's status
    question: Has my ingestion finished processing?
  - id: deleteIngestion
    intent: Forget an ingestion and its sources
    question: Can I erase every source from an ingestion?
  - id: deleteDataPoint
    intent: Delete one source by its id
    question: Can I delete a single source by the id I sent?
  - id: deleteDataPoints
    intent: Delete many sources by id
    question: Can I delete up to 1,000 sources at once by id?
  - id: retryIngestion
    intent: Retry a stopped ingestion
    question: Can I run a stopped ingestion again under the same id?
  phrasing_ops: 7
  slug: past-dev-ingestion-api
- baseURL: https://api.past.dev
  baseurl_source: declared
  description: Projects and project keys, with the management key.
  name: past-dev Management API
  phrasing_intents:
  - id: listProjects
    intent: List my organization's projects
    question: Which projects does my organization have, including archived ones?
  - id: createProject
    intent: Create a project
    question: How do I create a new project from a display name?
  - id: createProjectKey
    intent: Mint a key for a project
    question: How do I mint a new API key for a project?
  - id: revokeProjectKey
    intent: Revoke a project key
    question: How do I revoke an API key a project uses?
  phrasing_ops: 4
  slug: past-dev-management-api
- baseURL: https://api.past.dev
  baseurl_source: declared
  description: Retrieve ranked memory documents.
  name: past-dev Recall API
  phrasing_intents:
  - id: recall
    intent: Retrieve ranked memory documents
    question: How do I find the most relevant memory documents about a given query?
  phrasing_ops: 1
  slug: past-dev-recall-api
- baseURL: https://api.past.dev
  baseurl_source: declared
  description: Receive events from another system on a URL the console issues.
  name: past-dev Webhooks API
  phrasing_intents:
  - id: receiveWebhookEvent
    intent: Receive an event on a webhook URL
    question: How do I receive an event from another system on a webhook URL?
  phrasing_ops: 1
  slug: past-dev-webhooks-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/past-dev/capabilities/past-dev-capability-edges.yml
  title: past-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/past-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/past-dev/agentic-access/past-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/past-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/past-dev/plans/past-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/past-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/past-dev/rules/past-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/past-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/past-dev/json-ld/past-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/past-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/past-dev/vocabulary/past-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/past-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/past-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/past-dev/data-model/past-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/past-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/past-dev/changelog/past-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/past-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/past-dev/conventions/past-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/past-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/past-dev/conventions/past-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/past-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://past.dev/security
- group: auth
  href: https://artifacts.apis.io/past-dev/authentication/past-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/past-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/past-dev/errors/past-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/past-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/past-dev/conformance/past-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/past-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/past-dev/llms/past-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/past-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/past-dev/mcp/past-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/past-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/past-dev/well-known/past-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/past-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/past-dev/well-known/past-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/past-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/past-dev/hosts/past-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/past-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/past-dev/vendors/past-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/past-dev-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://past.dev/docs/memory-api/api-reference
- group: auth
  href: https://artifacts.apis.io/past-dev/security/past-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/past-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/past-dev/security/past-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/past-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/past-dev/security/past-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/past-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://past.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://past.dev/docs/memory-api/overview
- group: company
  title: ''
  type: Blog
  url: https://past.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://past.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://past.dev/docs/mcp/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pastdotdev
- group: commercial
  title: ''
  type: Pricing
  url: https://past.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://past.dev/privacy
- group: auth
  title: ''
  type: Security
  url: https://past.dev/security
- group: start
  title: ''
  type: SignUp
  url: https://sso.past.dev/sign-up
- group: operate
  title: ''
  type: StatusPage
  url: https://status.past.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://past.dev/terms
- group: commercial
  href: https://artifacts.apis.io/past-dev/terms/past-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/past-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/past-dev/privacy/past-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/past-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/past-dev/compliance/past-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/past-dev-compliance.yml
- group: other
  href: https://artifacts.apis.io/past-dev/eligibility/past-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/past-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/past-dev/ai-preferences/past-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/past-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/past-dev/data-license/past-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/past-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pastdotdev/claude-code-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pastdotdev/codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pastdotdev/copilot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pastdotdev/cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pastdotdev/devin-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pastdotdev/grok-bot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pastdotdev/lovable
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://past.dev/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Past.dev provides a cutting‑edge memory API for AI agents, enabling them to store, retrieve, and manage both short‑term and long‑term contextual data. The platform offers robust endpoints for creating, updating, and querying memory objects, with built‑in versioning, access controls, and analytics. Designed for developers building intelligent applications, Past.dev integrates seamlessly with popular AI frameworks and supports scalable workloads. Documentation, SDKs, and example integrations are available to accelerate development and deployment.
finops:
- has_sources: true
  method: derived
  name: past-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: past-dev-finops
  template: false
image: https://past.dev/og.png?v=ca17a274cec2
json_schemas:
- name: AudienceList
  property_count: 1
  slug: past-dev-audience-list
- name: Audience
  property_count: 10
  slug: past-dev-audience
- name: BulkIdentityRequest
  property_count: 0
  slug: past-dev-bulk-identity-request
- name: BulkIdentityResponse
  property_count: 1
  slug: past-dev-bulk-identity-response
- name: CreateKeyRequest
  property_count: 1
  slug: past-dev-create-key-request
- name: CreateProjectRequest
  property_count: 1
  slug: past-dev-create-project-request
- name: CreatedKey
  property_count: 6
  slug: past-dev-created-key
- name: IdentityList
  property_count: 3
  slug: past-dev-identity-list
- name: Identity
  property_count: 7
  slug: past-dev-identity
- name: IngestEstimate
  property_count: 12
  slug: past-dev-ingest-estimate
- name: IngestRequest
  property_count: 8
  slug: past-dev-ingest-request
- name: IngestionDiagnosis
  property_count: 12
  slug: past-dev-ingestion-diagnosis
- name: PatchIdentityRequest
  property_count: 1
  slug: past-dev-patch-identity-request
- name: ProjectList
  property_count: 1
  slug: past-dev-project-list
- name: Project
  property_count: 10
  slug: past-dev-project
- name: PutAudienceRequest
  property_count: 4
  slug: past-dev-put-audience-request
- name: RecallRequest
  property_count: 9
  slug: past-dev-recall-request
- name: TraceNode
  property_count: 19
  slug: past-dev-trace-node
- name: UpsertIdentityRequest
  property_count: 1
  slug: past-dev-upsert-identity-request
- name: WebhookReceipt
  property_count: 7
  slug: past-dev-webhook-receipt
jsonld:
- class_count: 69
  name: Past Dev Context
  property_count: 173
  slug: past-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at past.dev.
  name: past-dev MCP Server
  slug: past-dev-mcp-yml
modified: '2026-10-30'
name: past-dev
nav: Providers
network: true
overview: 'past-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Audiences API, Debugging API, Identities API, and 4 more. Tagged areas include Artificial Intelligence, Memory, Platform, and Developers.


  The past-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  past-dev''s developer surface includes changelog, authentication, API reference, documentation, engineering blog, getting-started guide, pricing, and 44 more developer resources.'
plans:
- name: past-dev Plans Pricing
  plan_count: 3
  slug: past-dev-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: past-dev API Rules
  rule_count: 18
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 2
  slug: past-dev-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.3
  coverage:
    artifact_dirs: 38
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 43.6
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/past-dev/past-dev-2026-11-03T141151.png
security:
- kind: authentication
  name: past-dev Authentication
  slug: past-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: past-dev Domain Security
  slug: past-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: past-dev Vulnerability Disclosure
  slug: past-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: past-dev Trust Center
  slug: past-dev-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: past-dev-ingest-single-data-point
  slug: past-dev-ingest-single-data-point
  url: https://artifacts.apis.io/past-dev/skills/past-dev-ingest-single-data-point.md
- name: past-dev-management-create-project-with-key
  slug: past-dev-management-create-project-with-key
  url: https://artifacts.apis.io/past-dev/skills/past-dev-management-create-project-with-key.md
- name: past-dev-upsert-and-get-identity
  slug: past-dev-upsert-and-get-identity
  url: https://artifacts.apis.io/past-dev/skills/past-dev-upsert-and-get-identity.md
slug: past-dev
tags:
- Artificial Intelligence
- Memory
- Platform
- Developers
website: https://past.dev/
---
