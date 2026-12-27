---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Ambral Agentic Access
  operation_count: 6
  slug: ambral-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 6
apis:
- baseURL: https://api.ambral.ai
  baseurl_source: declared
  description: OpenAI's Chat Completions API, and the models it lists
  name: Ambral Inference API
  slug: ambral-inference-api
- baseURL: https://api.ambral.ai
  baseurl_source: declared
  description: Anthropic's Messages API
  name: Ambral Messages API
  slug: ambral-messages-api
- baseURL: https://app.ambral.ai
  baseurl_source: declared
  description: 'Offline runs: a suite''s scenarios, run and scored by its own harness, reported as they finish'
  name: Ambral Runs API
  slug: ambral-runs-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/ambral/agentic-access/ambral-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ambral-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ambral/rate-limits/ambral-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ambral-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ambral/plans/ambral-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ambral-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ambral/rules/ambral-rules.yml
  title: ''
  type: Spectral
  url: rules/ambral-rules.yml
- group: design
  href: https://artifacts.apis.io/ambral/json-ld/ambral-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ambral-context.jsonld
- group: design
  href: https://artifacts.apis.io/ambral/vocabulary/ambral-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ambral-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ambral/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ambral/data-model/ambral-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ambral-data-model.yml
- group: build
  href: https://artifacts.apis.io/ambral/cli/ambral-cli.yml
  title: ''
  type: CLI
  url: cli/ambral-cli.yml
- group: design
  href: https://artifacts.apis.io/ambral/conventions/ambral-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ambral-conventions.yml
- group: design
  href: https://artifacts.apis.io/ambral/conventions/ambral-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ambral-conventions.yml
- group: design
  href: https://artifacts.apis.io/ambral/lifecycle/ambral-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ambral-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ambral/errors/ambral-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ambral-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ambral/conformance/ambral-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ambral-conformance.yml
- group: other
  href: https://artifacts.apis.io/ambral/overlays/ambral-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ambral-gateway-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ambral/a2a/ambral-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ambral-a2a.yml
- group: other
  href: https://artifacts.apis.io/ambral/hosts/ambral-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ambral-hosts.yml
- group: build
  href: https://artifacts.apis.io/ambral/integrations/ambral-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ambral-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ambral/vendors/ambral-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ambral-vendors.yml
- group: build
  href: https://artifacts.apis.io/ambral/packages/ambral-packages.yml
  title: ''
  type: SDKs
  url: packages/ambral-packages.yml
- group: build
  href: https://artifacts.apis.io/ambral/packages/ambral-packages.yml
  title: ''
  type: Packages
  url: packages/ambral-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ambral.ai
- group: auth
  href: https://artifacts.apis.io/ambral/authentication/ambral-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ambral-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ambral/security/ambral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ambral.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ambral.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ambral.ai/api-reference/index
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ambral.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://labs.ambral.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://labs.ambral.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ambral.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.ambral.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.ambral.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ambral.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ambral.com/legal/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/Ambral
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.ambral.ai/llms.txt
created: '2026-12-09'
description: Ambral (Ambral Labs, backed by Y Combinator) provides a single inference endpoint that learns from an agent's traffic and from team judgment to optimize prompts, route requests across models and train custom models, lowering inference cost without compromising quality. Its gateway at api.ambral.ai serves OpenAI-compatible Chat Completions and Anthropic-compatible Messages APIs, and a Report API lets eval suites open offline runs, report scenarios and close them. Workloads, tasksets, scoring, shadow and replay evals are managed through the ambral CLI, TypeScript and Python SDKs, and the web app.
image: https://labs.ambral.com/social/ambral-labs-og.jpg
json_schemas:
- name: ChatCompletionsChatCompletionChunk
  property_count: 9
  slug: ambral-chat-completions-chat-completion-chunk
- name: ChatCompletionsChatCompletionRequest
  property_count: 7
  slug: ambral-chat-completions-chat-completion-request
- name: ChatCompletionsChatCompletion
  property_count: 8
  slug: ambral-chat-completions-chat-completion
- name: CloseOfflineRun
  property_count: 1
  slug: ambral-close-offline-run
- name: MessagesErrorBody
  property_count: 3
  slug: ambral-messages-error-body
- name: MessagesMessage
  property_count: 11
  slug: ambral-messages-message
- name: MessagesRequest
  property_count: 7
  slug: ambral-messages-request
- name: OfflineReported
  property_count: 1
  slug: ambral-offline-reported
- name: OfflineReports
  property_count: 1
  slug: ambral-offline-reports
- name: OfflineRunClosed
  property_count: 0
  slug: ambral-offline-run-closed
- name: OfflineRunOpened
  property_count: 3
  slug: ambral-offline-run-opened
- name: OpenOfflineRun
  property_count: 5
  slug: ambral-open-offline-run
jsonld:
- class_count: 82
  name: Ambral Context
  property_count: 136
  slug: ambral-context
layout: provider
modified: '2026-12-09'
name: Ambral
nav: Providers
network: true
overview: 'Ambral publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Inference API, Messages API, and Runs API. Tagged areas include Company, Artificial Intelligence, LLM Gateway, Inference, and Model Routing.


  The Ambral catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ambral''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Ambral Plans Pricing
  plan_count: 2
  slug: ambral-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Ambral Rate Limits
  slug: ambral-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Ambral API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 4
  slug: ambral-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.77
  coverage:
    artifact_dirs: 27
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 76.4
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ambral Authentication
  slug: ambral-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Ambral Domain Security
  slug: ambral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ambral
  slug: ambral-ambral
  url: https://artifacts.apis.io/ambral/skills/ambral-ambral.md
- name: ambral-report-an-offline-eval-run
  slug: ambral-report-an-offline-eval-run
  url: https://artifacts.apis.io/ambral/skills/ambral-report-an-offline-eval-run.md
- name: ambral-route-inference-through-the-gateway
  slug: ambral-route-inference-through-the-gateway
  url: https://artifacts.apis.io/ambral/skills/ambral-route-inference-through-the-gateway.md
slug: ambral
tags:
- Company
- Artificial Intelligence
- LLM Gateway
- Inference
- Model Routing
- Evaluation
- Prompt Optimization
- AI Agents
website: https://www.ambral.com/
---
