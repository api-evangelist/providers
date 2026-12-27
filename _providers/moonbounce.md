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
  dimensions:
    agent_card: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Moonbounce Agentic Access
  operation_count: 8
  slug: moonbounce-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- baseURL: https://gateway.app.clavata.ai:8443
  baseurl_source: declared
  description: The Batch Processing API from Moonbounce — 2 operation(s) for batch processing.
  name: Moonbounce Batch Processing API
  phrasing_intents:
  - id: GatewayService_GetBatchJobs
    intent: List batch jobs
    question: Which batch jobs have I created?
  - id: GatewayService_CreateBatchJob
    intent: Create a batch job
    question: How do I process many content items in one batch?
  - id: GatewayService_CancelBatchJob
    intent: Cancel a batch job
    question: Can I stop a batch job that is still processing?
  phrasing_ops: 3
  slug: moonbounce-batch-processing-api
- baseURL: https://gateway.app.clavata.ai:8443
  baseurl_source: declared
  description: The Create Jobs API from Moonbounce — 2 operation(s) for create jobs.
  name: Moonbounce Create Jobs API
  phrasing_intents:
  - id: GatewayService_CreateJob
    intent: Submit a job for content evaluation
    question: How do I send a piece of content to be evaluated against a policy?
  - id: GatewayService_Evaluate
    intent: Stream real-time results for content evaluation
    question: Can I see content evaluation results as they come back, not after the job finishes?
  phrasing_ops: 2
  slug: moonbounce-create-jobs-api
- baseURL: https://gateway.app.clavata.ai:8443
  baseurl_source: declared
  description: The Get Jobs API from Moonbounce — 2 operation(s) for get jobs.
  name: Moonbounce Get Jobs API
  phrasing_intents:
  - id: GatewayService_ListJobs
    intent: List policy evaluation jobs
    question: Which policy evaluation jobs were created in a given time range?
  - id: GatewayService_GetJob
    intent: Get a policy evaluation job
    question: What did the evaluation results say for a completed job?
  phrasing_ops: 2
  slug: moonbounce-get-jobs-api
- baseURL: https://gateway.app.clavata.ai:8443
  baseurl_source: declared
  description: The Labels API from Moonbounce — 1 operation(s) for labels.
  name: Moonbounce Labels API
  phrasing_intents:
  - id: LabelsService_EvaluateLabels
    intent: Evaluate content against published labels
    question: How do I check whether a piece of content passes my published label versions?
  phrasing_ops: 1
  slug: moonbounce-labels-api
artifact_total: 18
asyncapis:
- description: ''
  name: Moonbounce Webhooks
  slug: moonbounce-webhooks
collections:
- collection_type: open
  name: Clavata Public API v1 Batch Processing API
  slug: open-moonbounce-batch-processing-api
- collection_type: open
  name: Clavata Public API v1 Batch Processing Create Jobs API
  slug: open-moonbounce-create-jobs-api
- collection_type: open
  name: Clavata Public API v1 Batch Processing Get Jobs API
  slug: open-moonbounce-get-jobs-api
- collection_type: open
  name: Clavata Public API v1 Batch Processing Labels API
  slug: open-moonbounce-labels-api
common:
- group: commercial
  href: https://artifacts.apis.io/moonbounce/plans/moonbounce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moonbounce-plans-pricing.yml
- group: docs
  href: https://artifacts.apis.io/moonbounce/openapi/_original/moonbounce-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/moonbounce-openapi-original.json
- group: other
  href: https://artifacts.apis.io/moonbounce/overlays/moonbounce-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moonbounce-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/moonbounce/authentication/moonbounce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moonbounce-authentication.yml
- group: agent
  href: https://artifacts.apis.io/moonbounce/agentic-access/moonbounce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moonbounce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moonbounce/security/moonbounce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonbounce-domain-security.yml
- group: build
  href: https://artifacts.apis.io/moonbounce/packages/moonbounce-packages.yml
  title: ''
  type: Packages
  url: packages/moonbounce-packages.yml
- group: build
  href: https://artifacts.apis.io/moonbounce/packages/moonbounce-packages.yml
  title: ''
  type: SDKs
  url: packages/moonbounce-packages.yml
- group: agent
  href: https://artifacts.apis.io/moonbounce/mcp/moonbounce-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/moonbounce-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moonbounce/llms/moonbounce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonbounce-llms.txt
- group: design
  href: https://artifacts.apis.io/moonbounce/errors/moonbounce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moonbounce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moonbounce/conventions/moonbounce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moonbounce-conventions.yml
- group: design
  href: https://artifacts.apis.io/moonbounce/data-model/moonbounce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moonbounce-data-model.yml
- group: design
  href: https://artifacts.apis.io/moonbounce/conformance/moonbounce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moonbounce-conformance.yml
- group: design
  href: https://artifacts.apis.io/moonbounce/lifecycle/moonbounce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moonbounce-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/moonbounce/changelog/moonbounce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moonbounce-changelog.yml
- group: design
  href: https://artifacts.apis.io/moonbounce/asyncapi/moonbounce-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moonbounce-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/moonbounce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clavata.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clavata.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clavata.ai/getting_started/getting_started_guide
- group: other
  title: ''
  type: Playground
  url: https://play.moonbounce.io
- group: company
  title: ''
  type: Blog
  url: https://moonbounce.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://moonbounce.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.app.clavata.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:support@moonbounce.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moonbounce.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moonbounce.io/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clavataai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moonbounceio
- group: company
  title: ''
  type: Website
  url: https://moonbounce.io
- group: commercial
  href: https://artifacts.apis.io/moonbounce/terms/moonbounce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moonbounce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moonbounce/privacy/moonbounce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moonbounce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moonbounce/eligibility/moonbounce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moonbounce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moonbounce/ai-preferences/moonbounce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moonbounce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moonbounce/data-license/moonbounce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moonbounce-data-license.yml
created: '2026-07-17'
description: Moonbounce (formerly Clavata) is a realtime AI control and content-moderation platform. Its policy-first engine uses a concise, structured policy syntax to evaluate text and image content in real time and enforce an organization's safety policies at scale. The Clavata Public API v1 exposes content-evaluation jobs, bulk batch processing (CSV via presigned URL), real-time streaming evaluation, completion webhooks, and label evaluation, backed by Python, JavaScript/TypeScript, and Go SDKs and bearer-token API keys. Founded by ex-Meta Integrity and ex-Apple AI-infrastructure leaders and backed by Amplify Partners.
finops:
- has_sources: true
  method: derived
  name: Moonbounce Finops
  primary_unit: ''
  service_category: ''
  slug: moonbounce-finops
  template: true
image: https://framerusercontent.com/assets/qhocdI2pyd7eqIyEeG1ZxNPvsgw.png
layout: provider
modified: '2026-07-20'
name: Moonbounce
nav: Providers
network: true
overview: 'Moonbounce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Batch Processing API, Create Jobs API, Get Jobs API, and 1 more. Tagged areas include Company, Artificial Intelligence, Content Moderation, Trust and Safety, and AI Governance.


  The Moonbounce catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Moonbounce''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Moonbounce Plans Pricing
  plan_count: 3
  slug: moonbounce-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Moonbounce API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: moonbounce-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.89
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moonbounce/moonbounce-2026-08-07T184233.png
security:
- kind: authentication
  name: Moonbounce Authentication
  slug: moonbounce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Moonbounce Domain Security
  slug: moonbounce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Run a batch content-moderation job
  slug: moonbounce-batch-processing
  url: https://artifacts.apis.io/moonbounce/skills/moonbounce-batch-processing.md
- name: Evaluate content against a policy
  slug: moonbounce-evaluate-content
  url: https://artifacts.apis.io/moonbounce/skills/moonbounce-evaluate-content.md
- name: Evaluate content against published labels
  slug: moonbounce-evaluate-labels
  url: https://artifacts.apis.io/moonbounce/skills/moonbounce-evaluate-labels.md
slug: moonbounce
tags:
- Company
- Artificial Intelligence
- Content Moderation
- Trust and Safety
- AI Governance
- Policy Enforcement
- Content Evaluation
website: https://moonbounce.io
---
