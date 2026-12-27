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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: classifier-dev Agentic Access
  operation_count: 30
  slug: classifier-dev-agentic-access
  summary_line: 30 operations · 15 acting
api_count: 1
apis:
- baseURL: https://classifier.dev
  baseurl_source: declared
  description: Workspace balance and usage; requires a workspace API key and enabled account access.
  name: classifier-dev Account API
  phrasing_intents:
  - id: getAccountBalance
    intent: Check workspace funds
    question: How much money is left in my workspace?
  - id: getAccountUsageSummary
    intent: Summarize workspace usage
    question: How many classifications has my workspace used?
  - id: getAccountUsageTimeseries
    intent: Chart workspace usage over time
    question: How has my workspace usage trended hourly?
  - id: getAccountUsageBreakdown
    intent: Break down workspace usage
    question: Which agents use the most classifications?
  - id: getAccountActivity
    intent: List recent workspace activity
    question: What did my workspace do most recently?
  phrasing_ops: 5
  slug: classifier-dev-account-api
- baseURL: https://classifier.dev
  baseurl_source: declared
  description: The Classifier.dev API from classifier-dev — 2 operation(s) for classifier.dev.
  name: classifier-dev Classifier.dev API
  phrasing_intents:
  - id: classify
    intent: Classify text into labels
    question: How do I classify a batch of texts into categories?
  - id: classifyByPath
    intent: Classify text against labels
    question: How do I get one label back for my text, like spam or ham?
  phrasing_ops: 2
  slug: classifier-dev-classifier-dev-api
- baseURL: https://classifier.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Sort texts into labels, with a calibrated confidence.
  name: classifier-dev Classify API
  phrasing_intents:
  - id: classifySandbox
    intent: Classify text in the sandbox
    question: Can I try text classification in a sandbox that keeps my data for training?
  - id: typeSafeSystemOne
    intent: Classify text or images with typed answers
    question: How do I get structured answers back when classifying text or images?
  - id: listTypeSafeModels
    intent: List models compatible with TypeSafe
    question: Which models does the TypeSafe-compatible system one endpoint support?
  - id: createLongContextJob
    intent: Create a long-context classification job
    question: How do I start a long-context classification job for a large document?
  - id: uploadLongContextPart
    intent: Upload a part of a long-context job
    question: How do I upload the next part of a long-context classification job?
  - id: getLongContextJob
    intent: Check a long-context job's status
    question: Has my long-context classification job finished?
  - id: finishLongContextJob
    intent: Run the final judgment on a long-context job
    question: How do I settle the final charge on a long-context classification job?
  - id: cancelLongContextJob
    intent: Cancel a long-context job and refund it
    question: Can I cancel a long-context classification job I started?
  phrasing_ops: 11
  slug: classifier-dev-classify-api
- baseURL: https://classifier.dev
  baseurl_source: declared
  conformant_ops: 5
  description: Documentation served over HTTP.
  name: classifier-dev Docs API
  phrasing_intents:
  - id: getHealth
    intent: Check the API is up and running
    question: Is the classifier API up and reachable?
  - id: listDocSections
    intent: List documentation sections
    question: How do I walk through every section of the classifier documentation?
  - id: getAgentIndex
    intent: Get the machine-readable API index
    question: Where can an agent find every endpoint, limit and document in one place?
  - id: getDocs
    intent: Read the classifier documentation
    question: What does the classifier documentation say?
  - id: getBenchmark
    intent: Read the model accuracy and cost benchmark
    question: How accurate and fast are the classifier models?
  phrasing_ops: 5
  slug: classifier-dev-docs-api
- baseURL: https://classifier.dev
  baseurl_source: declared
  conformant_ops: 1
  description: 'Structured feedback from agents (feedback.now protocol): submit, then poll a receipt.'
  name: classifier-dev Feedback API
  phrasing_intents:
  - id: submitFeedback
    intent: Report a problem, suggestion or testimonial
    question: How do I report a bug or feature suggestion from my agent?
  - id: submitObservation
    intent: Send a quick observation
    question: Can I send a short note about an agent's behavior without attaching evidence?
  - id: getFeedbackPolicy
    intent: List accepted feedback categories and evidence types
    question: What categories and severities does feedback now accept?
  - id: addFeedbackAttachments
    intent: Add evidence to a submitted feedback report
    question: Can I add more evidence to a feedback report after it's submitted?
  - id: getReceipt
    intent: Poll a feedback receipt
    question: Has my feedback report been scored yet?
  phrasing_ops: 5
  slug: classifier-dev-feedback-api
- baseURL: https://classifier.dev
  baseurl_source: declared
  description: The Subscribe API from classifier-dev — 2 operation(s) for subscribe.
  name: classifier-dev Subscribe API
  phrasing_intents:
  - id: subscribeToUpdates
    intent: Subscribe an inbox to product updates
    question: How do I get product roadmap updates sent to my inbox?
  - id: confirmSubscription
    intent: Confirm an inbox for product updates
    question: How do I confirm my mailbox ownership for product updates?
  phrasing_ops: 2
  slug: classifier-dev-subscribe-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/classifier-dev/capabilities/classifier-dev-capability-edges.yml
  title: classifier-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/classifier-dev-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/classifier-dev/well-known/classifier-dev-cal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/classifier-dev-cal-security.txt
- group: agent
  href: https://artifacts.apis.io/classifier-dev/agentic-access/classifier-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/classifier-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/classifier-dev/rate-limits/classifier-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/classifier-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/classifier-dev/plans/classifier-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/classifier-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/classifier-dev/rules/classifier-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/classifier-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/classifier-dev/json-ld/classifier-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/classifier-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/classifier-dev/vocabulary/classifier-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/classifier-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/classifier-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/classifier-dev/data-model/classifier-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/classifier-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/classifier-dev/cli/classifier-dev-cli.yml
  title: ''
  type: CLI
  url: cli/classifier-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/classifier-dev/security/classifier-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/classifier-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/classifier-dev/authentication/classifier-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/classifier-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/classifier-dev/errors/classifier-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/classifier-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/classifier-dev/conformance/classifier-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/classifier-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/classifier-dev/llms/classifier-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/classifier-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/classifier-dev/a2a/classifier-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/classifier-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/classifier-dev/mcp/classifier-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/classifier-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/classifier-dev/mcp/classifier-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/classifier-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/classifier-dev/well-known/classifier-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/classifier-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/classifier-dev/well-known/classifier-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/classifier-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/classifier-dev/hosts/classifier-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/classifier-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/classifier-dev/vendors/classifier-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/classifier-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/classifier-dev/packages/classifier-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/classifier-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/classifier-dev/packages/classifier-dev-packages.yml
  title: ''
  type: Packages
  url: packages/classifier-dev-packages.yml
- group: start
  title: ''
  type: Login
  url: https://classifier.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://classifier.dev/mcp-setup
- group: auth
  href: https://artifacts.apis.io/classifier-dev/security/classifier-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/classifier-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/classifier-dev/security/classifier-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classifier-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://classifier.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://classifier.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://classifier.dev/developers
- group: docs
  title: ''
  type: APIReference
  url: https://classifier.dev/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://classifier.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://classifier.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://classifier.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mrmps
- group: commercial
  href: https://artifacts.apis.io/classifier-dev/terms/classifier-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/classifier-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/classifier-dev/privacy/classifier-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/classifier-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/classifier-dev/eligibility/classifier-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/classifier-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/classifier-dev/ai-preferences/classifier-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/classifier-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/classifier-dev/data-license/classifier-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/classifier-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://classifier.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://classifier.dev/.well-known/skills/index.json
created: '2026-10-29'
description: classifier.dev provides a zero‑shot text classification API over plain HTTP. Users can submit raw text, URLs, or structured questions and receive classification labels without any API key, account, or authentication. The service offers a free tier with per‑IP limits and paid plans for higher usage, workspace keys, and billing. An OpenAPI 3.1 description is available at /openapi.json and a short index at /llms.txt. Documentation and developer resources are at /developers, pricing at /pricing, terms at /terms, and privacy at /privacy. The platform supports data‑sharing opt‑out via request parameters or headers. Hosted at classifier.dev with source linked to a GitHub organization.
finops:
- has_sources: true
  method: derived
  name: classifier-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: classifier-dev-finops
  template: false
image: https://classifier.dev/favicon.ico
json_schemas:
- name: AgentIndex
  property_count: 12
  slug: classifier-dev-agent-index
- name: BenchmarkSummary
  property_count: 2
  slug: classifier-dev-benchmark-summary
- name: ClassifyRequest
  property_count: 14
  slug: classifier-dev-classify-request
- name: ClassifyResponse
  property_count: 7
  slug: classifier-dev-classify-response
- name: FeedbackReport
  property_count: 5
  slug: classifier-dev-feedback-report
- name: SingleResult
  property_count: 12
  slug: classifier-dev-single-result
- name: TypeSafeSystemOneRequest
  property_count: 6
  slug: classifier-dev-type-safe-system-one-request
- name: TypeSafeSystemOneResponse
  property_count: 3
  slug: classifier-dev-type-safe-system-one-response
jsonld:
- class_count: 22
  name: Classifier Dev Context
  property_count: 122
  slug: classifier-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at classifier.dev.
  name: classifier-dev MCP Server
  slug: classifier-dev-mcp-yml
modified: '2026-10-29'
name: classifier-dev
nav: Providers
network: true
overview: 'classifier-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Classifier.dev API, Classify API, and 3 more. Tagged areas include Company, Machine Learning, Natural Language Processing, Classification, and OpenAPI.


  The classifier-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  classifier-dev''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, pricing, and 38 more developer resources.'
plans:
- name: classifier-dev Plans Pricing
  plan_count: 5
  slug: classifier-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: classifier-dev Rate Limits
  slug: classifier-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: classifier-dev API Rules
  rule_count: 71
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 12
  slug: classifier-dev-rules
score:
  band: exemplar
  composite: 67.7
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
    base: 66.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.75
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 71.4
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/classifier-dev/classifier-dev-2026-11-03T124317.png
security:
- kind: authentication
  name: classifier-dev Authentication
  slug: classifier-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: classifier-dev Domain Security
  slug: classifier-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: classifier-dev Vulnerability Disclosure
  slug: classifier-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: classifier-dev-classify
  slug: classifier-dev-classify
  url: https://artifacts.apis.io/classifier-dev/skills/classifier-dev-classify.md
slug: classifier-dev
tags:
- Company
- Machine Learning
- Natural Language Processing
- Classification
- OpenAPI
website: https://classifier.dev/
---
