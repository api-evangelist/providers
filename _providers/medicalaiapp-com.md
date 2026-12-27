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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Medical AI Agentic Access
  operation_count: 3
  slug: medicalaiapp-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.medicalaiapp.com
  baseurl_source: declared
  description: 'Chat-completions-style API for cited medical and clinical answers. Send messages, with optional de-identified clinical context, PDFs and images, to the standard, fast or research model, with optional '
  name: Medical AI API
  slug: medicalaiapp-com-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/medicalaiapp-com/agentic-access/medicalaiapp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medicalaiapp-com-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/medicalaiapp-com/overlays/medicalaiapp-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medicalaiapp-com-openapi-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/medicalaiapp-com/rate-limits/medicalaiapp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medicalaiapp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/medicalaiapp-com/plans/medicalaiapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medicalaiapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/medicalaiapp-com/rules/medicalaiapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/medicalaiapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/medicalaiapp-com/json-ld/medicalaiapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medicalaiapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/medicalaiapp-com/vocabulary/medicalaiapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medicalaiapp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/medicalaiapp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/medicalaiapp-com/data-model/medicalaiapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medicalaiapp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/medicalaiapp-com/conventions/medicalaiapp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medicalaiapp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/medicalaiapp-com/authentication/medicalaiapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medicalaiapp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/medicalaiapp-com/lifecycle/medicalaiapp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medicalaiapp-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/medicalaiapp-com/errors/medicalaiapp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medicalaiapp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medicalaiapp-com/conformance/medicalaiapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medicalaiapp-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/medicalaiapp-com/hosts/medicalaiapp-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/medicalaiapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/medicalaiapp-com/vendors/medicalaiapp-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/medicalaiapp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/medicalaiapp-com/security/medicalaiapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medicalaiapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medicalaiapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://medicalaiapp.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://medicalaiapp.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://medicalaiapp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://medicalaiapp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://medicalaiapp.com/login
- group: operate
  title: ''
  type: Support
  url: https://medicalaiapp.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medicalaiapp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medicalaiapp.com/billing-terms
- group: company
  title: ''
  type: About
  url: https://medicalaiapp.com/about
- group: operate
  title: ''
  type: Contact
  url: https://medicalaiapp.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://medicalaiapp.com/start
- group: start
  title: ''
  type: GettingStarted
  url: https://medicalaiapp.com/docs#start
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://medicalaiapp.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://medicalaiapp.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://medicalaiapp.com/docs
created: '2026-12-24'
description: Medical AI is a clinical reference tool for doctors and other clinicians that returns synthesized, citation-backed answers drawn from peer-reviewed research, society guidelines and drug labels, on the web and iOS. Its developer API exposes the same capability through a chat-completions-style endpoint at api.medicalaiapp.com with standard, fast and research models, live medical literature search, PDF and image inputs, structured JSON output and streaming. Any active paid subscriber can create a server-side Bearer key; chat completions are billed from separate prepaid credit, while model listing and balance checks are not.
image: https://medicalaiapp.com/og-medical-ai.png
json_schemas:
- name: Balance
  property_count: 4
  slug: medicalaiapp-com-balance
- name: CompletionRequest
  property_count: 9
  slug: medicalaiapp-com-completion-request
- name: Completion
  property_count: 7
  slug: medicalaiapp-com-completion
- name: GetV1BalanceResponse
  property_count: 4
  slug: medicalaiapp-com-get-v1-balance-response
- name: ModelList
  property_count: 2
  slug: medicalaiapp-com-model-list
- name: PostV1ChatCompletionsRequest
  property_count: 4
  slug: medicalaiapp-com-post-v1-chat-completions-request
jsonld:
- class_count: 7
  name: Medicalaiapp Com Context
  property_count: 27
  slug: medicalaiapp-com-context
layout: provider
modified: '2026-12-25'
name: Medical AI
nav: Providers
network: true
overview: 'Medical AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Medical, and Clinical Decision Support.


  The Medical AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Medical AI''s developer surface includes authentication, documentation, API reference, pricing, support, signup flow, getting-started guide, and 26 more developer resources.'
plans:
- name: Medical AI Plans Pricing
  plan_count: 3
  slug: medicalaiapp-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Medical AI Rate Limits
  slug: medicalaiapp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Medical AI API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: medicalaiapp-com-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 12.1
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.83
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Medical AI Authentication
  slug: medicalaiapp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Medical AI Domain Security
  slug: medicalaiapp-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: ask-cited-medical-question
  slug: medicalaiapp-com-ask-cited-medical-question
  url: https://artifacts.apis.io/medicalaiapp-com/skills/medicalaiapp-com-ask-cited-medical-question.md
slug: medicalaiapp-com
tags:
- Company
- Artificial Intelligence
- Healthcare
- Medical
- Clinical Decision Support
- LLM
- Search
- Citations
website: https://medicalaiapp.com/
---
