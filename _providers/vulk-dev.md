---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: vulk-dev Agentic Access
  operation_count: 11
  slug: vulk-dev-agentic-access
  summary_line: 11 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.vulk.dev/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The models your account may generate with, as the editor's picker shows them.
  name: vulk-dev Models API
  phrasing_intents:
  - id: listModels
    intent: List the models my account may use
    question: Which models can my account use for generation?
  phrasing_ops: 1
  slug: vulk-dev-models-api
- baseURL: https://app.vulk.dev/api/v1
  baseurl_source: declared
  description: Follow or stop one build or one instruction by its requestId. Reading is free and safe to repeat.
  name: vulk-dev Operations API
  phrasing_intents:
  - id: getOperation
    intent: Read a build or instruction's state
    question: What status is my build or instruction in right now?
  - id: stopOperation
    intent: Stop a build or instruction
    question: How do I cancel a build or instruction that is still running?
  phrasing_ops: 2
  slug: vulk-dev-operations-api
- baseURL: https://app.vulk.dev/api/v1
  baseurl_source: declared
  description: 'Endpoints of the previous VULK, kept for keys created there (hex body, pay-as-you-go credits). Not part of the plans'' API: a key created in Settings › API keys is refused here.'
  name: vulk-dev Pay-as-you-go (previous VULK) API
  phrasing_intents:
  - id: getLegacyCreditBalance
    intent: Check the previous VULK pay-as-you-go balance
    question: How much pay-as-you-go credit does my previous VULK account have?
  phrasing_ops: 1
  slug: vulk-dev-pay-as-you-go-previous-vulk-api
- baseURL: https://app.vulk.dev/api/v1
  baseurl_source: declared
  description: Start, continue, list, read and delete projects; read their delivered files.
  name: vulk-dev Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my projects
    question: What projects have I started?
  - id: createProject
    intent: Start a new project from a brief
    question: How do I start a new project by describing what I want?
  - id: getProject
    intent: Read a project
    question: What is the status of a project I started?
  - id: deleteProject
    intent: Delete a project
    question: Can I delete a project I no longer need?
  - id: getProjectFiles
    intent: Read a project's delivered files
    question: Where are the files my project delivered?
  - id: sendInstruction
    intent: Send the next instruction to a project
    question: How do I give the next instruction to a project I'm working on?
  phrasing_ops: 6
  slug: vulk-dev-projects-api
- baseURL: https://app.vulk.dev/api/v1
  baseurl_source: declared
  description: Plan, credit balance and the last 30 days.
  name: vulk-dev Usage API
  phrasing_intents:
  - id: getUsage
    intent: Check plan and credits
    question: How many credits does my account have left?
  phrasing_ops: 1
  slug: vulk-dev-usage-api
artifact_total: 25
asyncapis:
- description: ''
  name: Vulk Dev Webhooks
  slug: vulk-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/vulk-dev/mcp/vulk-dev-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/vulk-dev-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vulk-dev/agentic-access/vulk-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vulk-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vulk-dev/plans/vulk-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vulk-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vulk-dev/rules/vulk-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/vulk-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/vulk-dev/json-ld/vulk-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vulk-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/vulk-dev/vocabulary/vulk-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vulk-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vulk-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vulk-dev/asyncapi/vulk-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vulk-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vulk-dev/data-model/vulk-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vulk-dev-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vulk.dev/security
- group: auth
  href: https://artifacts.apis.io/vulk-dev/authentication/vulk-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vulk-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/vulk-dev/errors/vulk-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vulk-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vulk-dev/conformance/vulk-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vulk-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vulk-dev/llms/vulk-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vulk-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/vulk-dev/well-known/vulk-dev-v2-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vulk-dev-v2-security.txt
- group: auth
  href: https://artifacts.apis.io/vulk-dev/well-known/vulk-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vulk-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/vulk-dev/well-known/vulk-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vulk-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/vulk-dev/hosts/vulk-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vulk-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/vulk-dev/vendors/vulk-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vulk-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://vulk.dev/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VULK-dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://vulk.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://vulk.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://support.vulk.dev/docs/getting-started/what-is-vulk
- group: docs
  title: ''
  type: APIReference
  url: https://support.vulk.dev/docs/api
- group: company
  title: ''
  type: Website
  url: https://vulk.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://support.vulk.dev/docs/api/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.vulk.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://vulk.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vulk.dev/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vulk.dev/privacy-policy
- group: auth
  href: https://artifacts.apis.io/vulk-dev/security/vulk-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vulk-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vulk-dev/security/vulk-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vulk-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vulk-dev/security/vulk-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vulk-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vulk.dev/
- group: commercial
  href: https://artifacts.apis.io/vulk-dev/terms/vulk-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vulk-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vulk-dev/privacy/vulk-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vulk-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vulk-dev/compliance/vulk-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vulk-dev-compliance.yml
- group: other
  href: https://artifacts.apis.io/vulk-dev/eligibility/vulk-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vulk-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vulk-dev/data-license/vulk-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vulk-dev-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://vulk.dev/openapi.json
  - status: 401
    url: https://vulk.dev/api/mcp
  - status: 401
    url: https://app.vulk.dev/mcp
  - status: 200
    url: https://vulk.dev/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: VULK is an AI-powered app builder platform that enables creators to design full‑stack applications, 3D websites, and Flutter apps without extensive coding. The service offers a visual interface, AI‑assisted design tools, and a marketplace of templates, supporting over 19,000 creators worldwide. VULK provides features such as AI‑generated code, 3D rendering, multi‑platform deployment, and integration with popular app stores, aiming to accelerate product development and reduce time‑to‑market.
finops:
- has_sources: true
  method: derived
  name: vulk-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: vulk-dev-finops
  template: false
image: https://vulk.dev/api/og?title=VULK+%E2%80%94+AI+App+Builder%3A+Full-Stack+Apps%2C+3D+Websites+%26+Flutter+Apps&subtitle=Build+web%2C+iOS+and+Android+apps%2C+3D+websites+and+GLB+models+with+VULK.+Generate+images+and+video%2C+connect+a+backend%2C+export+code+and%E2%80%A6
json_schemas:
- name: AdmissionReceipt
  property_count: 6
  slug: vulk-dev-admission-receipt
- name: FileList
  property_count: 6
  slug: vulk-dev-file-list
- name: Instruction
  property_count: 3
  slug: vulk-dev-instruction
- name: LegacyCreditBalance
  property_count: 3
  slug: vulk-dev-legacy-credit-balance
- name: ModelList
  property_count: 2
  slug: vulk-dev-model-list
- name: Operation
  property_count: 13
  slug: vulk-dev-operation
- name: Project
  property_count: 13
  slug: vulk-dev-project
- name: Usage
  property_count: 10
  slug: vulk-dev-usage
jsonld:
- class_count: 14
  name: Vulk Dev Context
  property_count: 67
  slug: vulk-dev-context
layout: provider
modified: '2026-10-30'
name: vulk-dev
nav: Providers
network: true
overview: 'vulk-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Models API, Operations API, Pay-as-you-go (previous VULK) API, and 2 more. Tagged areas include Company, Artificial Intelligence, App Builder, No-Code, and 3D.


  The vulk-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  vulk-dev''s developer surface includes authentication, changelog, engineering blog, getting-started guide, API reference, documentation, pricing, and 33 more developer resources.'
plans:
- name: vulk-dev Plans Pricing
  plan_count: 3
  slug: vulk-dev-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: vulk-dev API Rules
  rule_count: 18
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 0
  slug: vulk-dev-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.38
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.0
    catalog_earned_first_party: 12.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 33.3
    contract_quality: 76.3
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vulk-dev/vulk-dev-2026-11-03T145940.png
security:
- kind: authentication
  name: vulk-dev Authentication
  slug: vulk-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: vulk-dev Domain Security
  slug: vulk-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: vulk-dev Vulnerability Disclosure
  slug: vulk-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: vulk-dev Trust Center
  slug: vulk-dev-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: vulk-dev-create-project-and-retrieve-files
  slug: vulk-dev-create-project-and-retrieve-files
  url: https://artifacts.apis.io/vulk-dev/skills/vulk-dev-create-project-and-retrieve-files.md
- name: vulk-dev-stop-operation
  slug: vulk-dev-stop-operation
  url: https://artifacts.apis.io/vulk-dev/skills/vulk-dev-stop-operation.md
slug: vulk-dev
tags:
- Company
- Artificial Intelligence
- App Builder
- No-Code
- 3D
website: https://vulk.dev/
---
