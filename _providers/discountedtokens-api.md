---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://discountedtokens.com/v1
  baseurl_source: declared
  description: The Messages API from DiscountedTokens API — 1 operation(s) for messages.
  name: DiscountedTokens API Messages API
  phrasing_intents:
  - id: createAnthropicMessage
    intent: Send a message to an Anthropic-compatible model
    question: How do I send a prompt to Claude through the discountedtokens API?
  phrasing_ops: 1
  slug: discountedtokens-api-messages-api
- baseURL: https://discountedtokens.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Models API from DiscountedTokens API — 1 operation(s) for models.
  name: DiscountedTokens API Models API
  phrasing_intents:
  - id: listModels
    intent: List available models and prices
    question: Which models are available for inference and how much do they cost?
  phrasing_ops: 1
  slug: discountedtokens-api-models-api
- baseURL: https://discountedtokens.com/v1
  baseurl_source: declared
  description: The Responses API from DiscountedTokens API — 1 operation(s) for responses.
  name: DiscountedTokens API Responses API
  phrasing_intents:
  - id: createResponse
    intent: Generate a Responses-compatible model response
    question: How do I send a prompt to the Responses-compatible endpoint and get a model response back?
  phrasing_ops: 1
  slug: discountedtokens-api-responses-api
- baseURL: https://discountedtokens.com/v1
  baseurl_source: declared
  description: The Chat Completions API from DiscountedTokens API — 1 operation(s) for chat completions.
  name: DiscountedTokens API Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a chat reply from a model I've prepaid for?
  phrasing_ops: 1
  slug: discountedtokens-api-chat-completions-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/discountedtokens-api/capabilities/discountedtokens-api-capability-edges.yml
  title: DiscountedTokens API Business Capability Map
  type: CapabilityMap
  url: capabilities/discountedtokens-api-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/discountedtokens-api/plans/discountedtokens-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/discountedtokens-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/discountedtokens-api/rate-limits/discountedtokens-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/discountedtokens-api-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/discountedtokens-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/discountedtokens-api/security/discountedtokens-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/discountedtokens-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/discountedtokens-api/security/discountedtokens-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discountedtokens-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/discountedtokens-api/authentication/discountedtokens-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/discountedtokens-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/discountedtokens-api/security/discountedtokens-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/discountedtokens-api-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/discountedtokens-api/well-known/discountedtokens-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/discountedtokens-api-well-known.yml
- group: auth
  href: https://artifacts.apis.io/discountedtokens-api/well-known/discountedtokens-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/discountedtokens-api-security.txt
- group: design
  href: https://artifacts.apis.io/discountedtokens-api/conformance/discountedtokens-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/discountedtokens-api-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://discountedtokens.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://discountedtokens.com/status
- group: commercial
  title: ''
  type: Pricing
  url: https://discountedtokens.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://discountedtokens.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://discountedtokens.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://discountedtokens.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://discountedtokens.com/guest
- group: company
  title: ''
  type: Blog
  url: https://discountedtokens.com/updates
- group: commercial
  href: https://artifacts.apis.io/discountedtokens-api/terms/discountedtokens-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/discountedtokens-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/discountedtokens-api/privacy/discountedtokens-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/discountedtokens-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/discountedtokens-api/eligibility/discountedtokens-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/discountedtokens-api-eligibility.yml
created: '2026-09-17'
description: An independent, third-party prepaid API reseller providing OpenAI/Anthropic-compatible access to frontier GPT-family models via a single Bearer key. Exposes OpenAI Chat, OpenAI Responses, and Anthropic Messages compatible endpoints with usage-based prepaid billing (no subscription, no free trial).
finops:
- has_sources: true
  method: derived
  name: DiscountedTokens API Finops
  primary_unit: 1m tokens input / output
  service_category: ''
  slug: discountedtokens-api-finops
  template: false
image: https://discountedtokens.com/og-image.png
layout: provider
modified: '2026-10-05'
name: DiscountedTokens API
nav: Providers
network: true
overview: 'DiscountedTokens API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Messages API, Models API, Responses API, and 1 more. Tagged areas include Artificial Intelligence, LLM, Generative AI Inference, OpenAI-Compatible, and Anthropic Compatible.


  The DiscountedTokens API catalog on APIs.io includes 1 Spectral governance ruleset.


  DiscountedTokens API''s developer surface includes authentication, pricing, support, signup flow, engineering blog, and 17 more developer resources.'
plans:
- name: DiscountedTokens API Plans Pricing
  plan_count: 8
  slug: discountedtokens-api-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: DiscountedTokens API Rate Limits
  slug: discountedtokens-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: DiscountedTokens API API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: discountedtokens-api-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.81
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 38.1
  previous_composite: 56.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/discountedtokens-api/discountedtokens-api-2026-10-11T103817.png
security:
- kind: authentication
  name: DiscountedTokens API Authentication
  slug: discountedtokens-api-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: DiscountedTokens API Domain Security
  slug: discountedtokens-api-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: DiscountedTokens API Vulnerability Disclosure
  slug: discountedtokens-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: discountedtokens-chat-completion
  slug: discountedtokens-api-chat-completion
  url: https://artifacts.apis.io/discountedtokens-api/skills/discountedtokens-api-chat-completion.md
slug: discountedtokens-api
tags:
- Artificial Intelligence
- LLM
- Generative AI Inference
- OpenAI-Compatible
- Anthropic Compatible
- API Reseller
- Aggregator
- Prepaid
- Usage-Based
- Developer Tools
- AI Infrastructure
website: https://discountedtokens.com/
---
