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
  band_gated_from: agent-native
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: AIGROW Agentic Access
  operation_count: 17
  slug: aigrow-gg-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://aigrow.gg/v1
  baseurl_source: declared
  description: One prepaid ag_ key for Claude, GPT, Gemini, Grok, Kimi and Qwen models over the OpenAI Chat Completions and Responses protocols (base https://aigrow.gg/v1) and the Anthropic Messages protocol (base h
  name: AIGROW AI API
  slug: aigrow-gg-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/aigrow-gg/agentic-access/aigrow-gg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aigrow-gg-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aigrow-gg/rate-limits/aigrow-gg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aigrow-gg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aigrow-gg/plans/aigrow-gg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aigrow-gg-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aigrow-gg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aigrow-gg/conventions/aigrow-gg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aigrow-gg-conventions.yml
- group: design
  href: https://artifacts.apis.io/aigrow-gg/errors/aigrow-gg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aigrow-gg-problem-types.yml
- group: build
  href: https://artifacts.apis.io/aigrow-gg/mcp/aigrow-gg-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aigrow-gg-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aigrow-gg/mcp/aigrow-gg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aigrow-gg-mcp.yml
- group: build
  href: https://artifacts.apis.io/aigrow-gg/integrations/aigrow-gg-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aigrow-gg-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/aigrow-gg/authentication/aigrow-gg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aigrow-gg-authentication.yml
- group: other
  href: https://artifacts.apis.io/aigrow-gg/capabilities/aigrow-gg-capability-edges.yml
  title: AIGROW Business Capability Map
  type: X-CapabilityMap
  url: capabilities/aigrow-gg-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/aigrow-gg/rules/aigrow-gg-rules.yml
  title: ''
  type: Spectral
  url: rules/aigrow-gg-rules.yml
- group: design
  href: https://artifacts.apis.io/aigrow-gg/json-ld/aigrow-gg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aigrow-gg-context.jsonld
- group: design
  href: https://artifacts.apis.io/aigrow-gg/vocabulary/aigrow-gg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aigrow-gg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aigrow-gg/data-model/aigrow-gg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aigrow-gg-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aigrow.gg/security
- group: design
  href: https://artifacts.apis.io/aigrow-gg/conformance/aigrow-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aigrow-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aigrow-gg/llms/aigrow-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aigrow-gg-llms.txt
- group: auth
  href: https://artifacts.apis.io/aigrow-gg/well-known/aigrow-gg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aigrow-gg-security.txt
- group: agent
  href: https://artifacts.apis.io/aigrow-gg/well-known/aigrow-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aigrow-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/aigrow-gg/hosts/aigrow-gg-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aigrow-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/aigrow-gg/vendors/aigrow-gg-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aigrow-gg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aigrow.gg/terms
- group: operate
  title: ''
  type: Support
  url: https://aigrow.gg/help
- group: operate
  title: ''
  type: StatusPage
  url: https://aigrow.gg/status
- group: auth
  title: ''
  type: Security
  url: https://aigrow.gg/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aigrow.gg/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://aigrow.gg/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://aigrow.gg/changelog
- group: auth
  href: https://artifacts.apis.io/aigrow-gg/security/aigrow-gg-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aigrow-gg-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aigrow-gg/security/aigrow-gg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aigrow-gg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aigrow-gg/security/aigrow-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aigrow-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aigrow.gg/
- group: company
  title: ''
  type: Blog
  url: https://aigrow.gg/articles
- group: start
  title: ''
  type: SignUp
  url: https://aigrow.gg/auth/login
- group: commercial
  href: https://artifacts.apis.io/aigrow-gg/terms/aigrow-gg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aigrow-gg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aigrow-gg/privacy/aigrow-gg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aigrow-gg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aigrow-gg/compliance/aigrow-gg-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aigrow-gg-compliance.yml
- group: other
  href: https://artifacts.apis.io/aigrow-gg/eligibility/aigrow-gg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aigrow-gg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aigrow-gg/ai-preferences/aigrow-gg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aigrow-gg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aigrow-gg/data-license/aigrow-gg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aigrow-gg-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://aigrow.gg/ai-api/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://aigrow.gg/ai-api
- group: docs
  title: ''
  type: APIReference
  url: https://aigrow.gg/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://aigrow.gg/ai-api/guide
- group: company
  title: ''
  type: About
  url: https://aigrow.gg/facts
created: '2026-11-01'
description: AIGROW sells prepaid API credit for Claude, GPT, Gemini, Grok, Kimi and Qwen models on one key. The endpoint speaks the OpenAI format at https://aigrow.gg/v1 and the Anthropic format at https://aigrow.gg, with the GPT models also on the OpenAI Responses protocol and image and video generation in the shape of the OpenAI Images and Videos APIs. Prices are public at https://aigrow.gg/v1/pricing with no key; credit is bought in packs or monthly plans and requests are billed per token from the key's credit. Operated by PeakCore LLC, United States.
image: https://aigrow.gg/og/default.jpg?v=3
json_schemas:
- name: ImageEditRequest
  property_count: 15
  slug: aigrow-gg-image-edit-request
- name: ImageGenerationRequest
  property_count: 13
  slug: aigrow-gg-image-generation-request
- name: PostChatCompletionsRequest
  property_count: 2
  slug: aigrow-gg-post-chat-completions-request
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: aigrow-gg-post-v1-chat-completions-request
- name: PostV1MessagesRequest
  property_count: 3
  slug: aigrow-gg-post-v1-messages-request
- name: PriceList
  property_count: 8
  slug: aigrow-gg-price-list
- name: UsageList
  property_count: 2
  slug: aigrow-gg-usage-list
- name: VideoRequest
  property_count: 9
  slug: aigrow-gg-video-request
- name: Video
  property_count: 12
  slug: aigrow-gg-video
jsonld:
- class_count: 3
  name: Aigrow Gg Context
  property_count: 3
  slug: aigrow-gg-context
layout: provider
mcp_servers:
- description: Remote MCP server at aigrow.gg; 4 tools listed.
  name: AIGROW MCP server
  slug: aigrow-mcp-server
modified: '2026-12-23'
name: AIGROW
nav: Providers
network: true
overview: 'AIGROW publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: AI API. Tagged areas include Artificial Intelligence, LLM, API Gateway, Generative AI, and Model Routing.


  The AIGROW catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AIGROW''s developer surface includes authentication, support, changelog, engineering blog, signup flow, documentation, pricing, and 39 more developer resources.'
plans:
- name: AIGROW Plans Pricing
  plan_count: 9
  slug: aigrow-gg-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: AIGROW Rate Limits
  slug: aigrow-gg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: AIGROW API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 8
  slug: aigrow-gg-rules
score:
  band: exemplar
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.6
      facet: regulatory
      mean: 17.9
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.88
  coverage:
    artifact_dirs: 33
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 80.0
    developer_ergonomics: 48.3
    discoverability: 86.7
    operational_transparency: 66.7
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aigrow-gg/aigrow-gg-2026-12-08T092138.png
security:
- kind: authentication
  name: AIGROW Authentication
  slug: aigrow-gg-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AIGROW Domain Security
  slug: aigrow-gg-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AIGROW Vulnerability Disclosure
  slug: aigrow-gg-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AIGROW Trust Center
  slug: aigrow-gg-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 1
skills:
- name: aigrow-chat-with-a-model
  slug: aigrow-gg-chat-with-a-model
  url: https://artifacts.apis.io/aigrow-gg/skills/aigrow-gg-chat-with-a-model.md
slug: aigrow-gg
tags:
- Artificial Intelligence
- LLM
- API Gateway
- Generative AI
- Model Routing
- Company
website: https://aigrow.gg/
---
