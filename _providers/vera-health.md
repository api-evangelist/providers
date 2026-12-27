---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vera Health Agentic Access
  operation_count: 6
  slug: vera-health-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 2
apis:
- baseURL: https://www.verahealth.ai
  baseurl_source: declared
  description: The Chat API from Vera Health — 6 operation(s) for chat.
  name: Vera Health Chat API
  phrasing_intents:
  - id: chatV1
    intent: Ask a medical question and stream the answer
    question: How do I ask a medical question and get an answer back as a stream?
  - id: chatV2
    intent: Ask a clinical question and get an answer
    question: How do I ask a clinician a question and get an AI answer?
  - id: resume-a-chat-stream
    intent: Resume a chat stream by run ID
    question: How do I reconnect to a chat stream that dropped mid-answer?
  - id: get-your-rate-limit-quotas
    intent: Check my rate-limit quotas
    question: How much chat quota do I have left before I get throttled?
  - id: chatV3
    intent: Ask a question with a chosen tool set
    question: Can I choose which tools the agent uses when answering a question?
  - id: reconnect-to-an-agentic-stream
    intent: Reconnect to an agentic chat stream
    question: How do I pick up an agentic answer after my connection dropped?
  phrasing_ops: 6
  slug: vera-health-chat-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/vera-health/capabilities/vera-health-capability-edges.yml
  title: Vera Health Business Capability Map
  type: CapabilityMap
  url: capabilities/vera-health-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vera-health/agentic-access/vera-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vera-health-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vera-health/rate-limits/vera-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vera-health-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vera-health/rules/vera-health-rules.yml
  title: ''
  type: Spectral
  url: rules/vera-health-rules.yml
- group: design
  href: https://artifacts.apis.io/vera-health/json-ld/vera-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vera-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/vera-health/vocabulary/vera-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vera-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vera-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vera-health/data-model/vera-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vera-health-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.verahealth.ai/
- group: auth
  href: https://artifacts.apis.io/vera-health/authentication/vera-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vera-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/vera-health/errors/vera-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vera-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vera-health/conformance/vera-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vera-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vera-health/llms/vera-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vera-health-llms.txt
- group: other
  href: https://artifacts.apis.io/vera-health/a2a/vera-health-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vera-health-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vera-health/well-known/vera-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vera-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/vera-health/hosts/vera-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vera-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/vera-health/vendors/vera-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vera-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verahealth.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verahealth.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://verahealth.ai/news
- group: company
  title: ''
  type: Blog
  url: https://www.verahealth.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verahealth.ai/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verahealth.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.verahealth.ai/api-reference/v1/chat
- group: auth
  href: https://artifacts.apis.io/vera-health/security/vera-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vera-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vera-health/security/vera-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vera-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verahealth.ai/home
- group: commercial
  href: https://artifacts.apis.io/vera-health/terms/vera-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vera-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vera-health/privacy/vera-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vera-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vera-health/eligibility/vera-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vera-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vera-health/ai-preferences/vera-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vera-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vera-health/data-license/vera-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vera-health-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.verahealth.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.verahealth.ai/.well-known/skills/index.json
created: '2026-10-29'
description: Vera Health provides AI‑driven clinical decision support, offering clinicians rapid access to medical knowledge, guidelines, drug references, calculators and peer‑reviewed sources. Backed by Gradient Ventures, the platform combines evidence‑based content with large language models to answer point‑of‑care questions, accelerate research and improve patient outcomes across specialties.
image: https://verahealth.ai/og_banner.png
json_schemas:
- name: AgentChatRequest
  property_count: 6
  slug: vera-health-agent-chat-request
- name: AgentChatResponse
  property_count: 6
  slug: vera-health-agent-chat-response
- name: ChatRequest
  property_count: 4
  slug: vera-health-chat-request
- name: ChatResponse
  property_count: 3
  slug: vera-health-chat-response
- name: QuotasResponse
  property_count: 1
  slug: vera-health-quotas-response
jsonld:
- class_count: 23
  name: Vera Health Context
  property_count: 65
  slug: vera-health-context
layout: provider
modified: '2026-10-29'
name: Vera Health
nav: Providers
network: true
overview: 'Vera Health publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Chat API. Tagged areas include Health, Artificial Intelligence, Clinical Decision Support, Medical Knowledge, and Healthcare.


  The Vera Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vera Health''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, and 29 more developer resources.'
plans:
- name: Vera Health Plans Pricing
  plan_count: 0
  slug: vera-health-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Vera Health Rate Limits
  slug: vera-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Vera Health API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 6
  slug: vera-health-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 12.1
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.17
  coverage:
    artifact_dirs: 45
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vera-health/vera-health-2026-11-03T145705.png
security:
- kind: authentication
  name: Vera Health Authentication
  slug: vera-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vera Health Domain Security
  slug: vera-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vera Health Trust Center
  slug: vera-health-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: chat
  slug: vera-health-chat
  url: https://artifacts.apis.io/vera-health/skills/vera-health-chat.md
slug: vera-health
tags:
- Health
- Artificial Intelligence
- Clinical Decision Support
- Medical Knowledge
- Healthcare
website: https://www.verahealth.ai/home
---
