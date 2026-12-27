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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.runlatent.ai
  baseurl_source: declared
  description: 'The hosted scoring API behind the runlatent Python SDK: it accepts a finished LLM prompt/answer pair (with optional source context) and returns a risk score and a verdict against the project''s cut, au'
  name: Latent Scoring API
  slug: latent-scoring-api
artifact_total: 16
asyncapis:
- description: ''
  name: Runlatent Ai Alert Webhooks
  slug: runlatent-ai-alert-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.runlatent.ai/
- group: auth
  href: https://artifacts.apis.io/runlatent-ai/authentication/runlatent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runlatent-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/runlatent-ai/rate-limits/runlatent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runlatent-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runlatent-ai/plans/runlatent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runlatent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/runlatent-ai/rules/runlatent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/runlatent-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/runlatent-ai/json-ld/runlatent-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runlatent-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/runlatent-ai/vocabulary/runlatent-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runlatent-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runlatent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runlatent-ai/asyncapi/runlatent-ai-alert-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/runlatent-ai-alert-webhooks.yml
- group: design
  href: https://artifacts.apis.io/runlatent-ai/data-model/runlatent-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runlatent-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/runlatent-ai/conventions/runlatent-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/runlatent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/runlatent-ai/conventions/runlatent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runlatent-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://runlatent.ai/security
- group: auth
  title: ''
  type: Security
  url: https://runlatent.ai/disclosure
- group: design
  href: https://artifacts.apis.io/runlatent-ai/errors/runlatent-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runlatent-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runlatent-ai/conformance/runlatent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runlatent-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/runlatent-ai/overlays/runlatent-ai-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/runlatent-ai-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/runlatent-ai/llms/runlatent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runlatent-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/runlatent-ai/well-known/runlatent-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runlatent-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/runlatent-ai/well-known/runlatent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runlatent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/runlatent-ai/hosts/runlatent-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runlatent-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/runlatent-ai/integrations/runlatent-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/runlatent-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runlatent-ai/vendors/runlatent-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/runlatent-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/runlatent-ai/packages/runlatent-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/runlatent-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/runlatent-ai/packages/runlatent-ai-packages.yml
  title: ''
  type: Packages
  url: packages/runlatent-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/runlatent-ai/security/runlatent-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runlatent-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runlatent-ai/security/runlatent-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runlatent-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runlatent-ai/security/runlatent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runlatent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runlatent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://runlatent.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://runlatent.ai/docs/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.runlatent.ai/
- group: company
  title: ''
  type: Blog
  url: https://runlatent.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://runlatent.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runlatent.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runlatent.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runlatentai
- group: company
  title: ''
  type: Careers
  url: https://runlatent.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/runlatent
- group: other
  title: ''
  type: X
  url: https://x.com/runlatentai
- group: other
  title: ''
  type: Subprocessors
  url: https://runlatent.ai/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://runlatent.ai/security
created: '2026-12-23'
description: 'Latent (Latent Systems, Inc., backed by Y Combinator) builds autonomous continual learning for LLMs: it uses interpretability on a model''s internal state to score and label every answer in milliseconds with no human labelers, so a model can keep training on its own production traffic, and it can hold or replace hallucinated answers before users see them. It ships a Python SDK (runlatent) that posts finished OpenAI, Anthropic, Google GenAI and Ollama calls to a hosted scoring API, a vLLM plugin and gateway for self-hosted models, alerting to Slack, PagerDuty, email and webhooks, and hosted Pro or in-VPC Enterprise deployments.'
image: https://runlatent.ai/og.png?v=2
json_schemas:
- name: GetExportJsonlResponse
  property_count: 9
  slug: runlatent-ai-get-export-jsonl-response
- name: GetPolicyEnforcedResponse
  property_count: 1
  slug: runlatent-ai-get-policy-enforced-response
- name: PostImprovePushRequest
  property_count: 1
  slug: runlatent-ai-post-improve-push-request
- name: PostScoreRequest
  property_count: 5
  slug: runlatent-ai-post-score-request
- name: PostScoreResponse
  property_count: 3
  slug: runlatent-ai-post-score-response
jsonld:
- class_count: 5
  name: Runlatent Ai Context
  property_count: 14
  slug: runlatent-ai-context
layout: provider
modified: '2026-12-23'
name: Latent
nav: Providers
network: true
overview: 'Latent is listed with 1 API on the [APIs.io](https://apis.io/) network: Scoring API. Tagged areas include Company, Artificial Intelligence, LLM, Hallucination Detection, and Guardrails.


  The Latent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Latent''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Latent Plans Pricing
  plan_count: 2
  slug: runlatent-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Latent Rate Limits
  slug: runlatent-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Latent API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: runlatent-ai-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 15.1
      score: 43.1
      weight: 0.15
    base: 48.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.2
  coverage:
    artifact_dirs: 25
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Latent Authentication
  slug: runlatent-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Latent Domain Security
  slug: runlatent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Latent Vulnerability Disclosure
  slug: runlatent-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Latent Trust Center
  slug: runlatent-ai-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: score-an-answer
  slug: runlatent-ai-score-an-answer
  url: https://artifacts.apis.io/runlatent-ai/skills/runlatent-ai-score-an-answer.md
slug: runlatent-ai
tags:
- Company
- Artificial Intelligence
- LLM
- Hallucination Detection
- Guardrails
- Observability
- Machine Learning
- Interpretability
website: https://runlatent.ai/
---
