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
  band: agent-native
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
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 5
  name: RingKit Agentic Access
  operation_count: 92
  slug: ringkit-com-agentic-access
  summary_line: 92 operations · 57 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The agents API from RingKit, for agents.
  name: RingKit Agents API
  slug: ringkit-com-agents-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The api-keys API from RingKit, for api-keys.
  name: RingKit API Keys API
  slug: ringkit-com-api-keys-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The auth API from RingKit, for auth.
  name: RingKit Auth API
  slug: ringkit-com-auth-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The Blog (operator) API from RingKit, for blog (operator).
  name: RingKit Blog (operator) API
  slug: ringkit-com-blog-operator-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The businesses API from RingKit, for businesses.
  name: RingKit Businesses API
  slug: ringkit-com-businesses-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The calls API from RingKit, for calls.
  name: RingKit Calls API
  slug: ringkit-com-calls-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The destinations API from RingKit, for destinations.
  name: RingKit Destinations API
  slug: ringkit-com-destinations-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The feedback API from RingKit, for feedback.
  name: RingKit Feedback API
  slug: ringkit-com-feedback-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The knowledge API from RingKit, for knowledge.
  name: RingKit Knowledge API
  slug: ringkit-com-knowledge-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The numbers API from RingKit, for numbers.
  name: RingKit Numbers API
  slug: ringkit-com-numbers-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The onboarding API from RingKit, for onboarding.
  name: RingKit Onboarding API
  slug: ringkit-com-onboarding-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The routing API from RingKit, for routing.
  name: RingKit Routing API
  slug: ringkit-com-routing-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The setup-chat API from RingKit, for setup-chat.
  name: RingKit Setup Chat API
  slug: ringkit-com-setup-chat-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The voices API from RingKit, for voices.
  name: RingKit Voices API
  slug: ringkit-com-voices-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The wallet API from RingKit, for wallet.
  name: RingKit Wallet API
  slug: ringkit-com-wallet-api
- baseURL: https://api.ringkit.com
  baseurl_source: declared
  description: The webhooks API from RingKit, for webhooks.
  name: RingKit Webhooks API
  slug: ringkit-com-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Ringkit Com Webhooks
  slug: ringkit-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ringkit-com/capabilities/ringkit-com-capability-edges.yml
  title: RingKit Business Capability Map
  type: CapabilityMap
  url: capabilities/ringkit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ringkit-com/agentic-access/ringkit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ringkit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ringkit-com/plans/ringkit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ringkit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ringkit-com/rules/ringkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ringkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ringkit-com/json-ld/ringkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ringkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ringkit-com/vocabulary/ringkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ringkit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ringkit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ringkit-com/asyncapi/ringkit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ringkit-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ringkit-com/data-model/ringkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ringkit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ringkit-com/conventions/ringkit-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ringkit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ringkit-com/conventions/ringkit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ringkit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ringkit-com/errors/ringkit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ringkit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ringkit-com/conformance/ringkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ringkit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ringkit-com/llms/ringkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ringkit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ringkit-com/well-known/ringkit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ringkit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ringkit-com/hosts/ringkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ringkit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ringkit-com/vendors/ringkit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ringkit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ringkit.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.ringkit.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ringkit.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ringkit.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.ringkit.com/signin
- group: company
  title: ''
  type: Blog
  url: https://www.ringkit.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ringkit.com</code
- group: auth
  href: https://artifacts.apis.io/ringkit-com/authentication/ringkit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ringkit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ringkit-com/security/ringkit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ringkit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ringkit-com/security/ringkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ringkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ringkit.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ringkit.com/docs
created: '2026-12-02'
description: RingKit provides a pay‑per‑minute AI receptionist service for small businesses, enabling automated phone answering without contracts or plans. Customers pay $0.20 per minute of call time and $1.99 per month per phone number. The platform offers easy integration via API, real‑time transcription, and customizable greetings, aiming to reduce staffing costs while maintaining professional call handling.
image: https://www.ringkit.com/logo.png
json_schemas:
- name: Business
  property_count: 19
  slug: ringkit-com-business
- name: Call
  property_count: 18
  slug: ringkit-com-call
- name: KnowledgeProfile
  property_count: 22
  slug: ringkit-com-knowledge-profile
- name: OnboardingStatus
  property_count: 10
  slug: ringkit-com-onboarding-status
- name: ProvisionedNumber
  property_count: 11
  slug: ringkit-com-provisioned-number
- name: RoutingPolicy
  property_count: 16
  slug: ringkit-com-routing-policy
jsonld:
- class_count: 14
  name: Ringkit Com Context
  property_count: 120
  slug: ringkit-com-context
layout: provider
modified: '2026-12-02'
name: RingKit
nav: Providers
network: true
overview: 'RingKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Agents API, API Keys API, Auth API, and 13 more. Tagged areas include Company, Artificial Intelligence, Receptionist, Telephony, and Pay-per-minute.


  The RingKit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RingKit''s developer surface includes pricing, engineering blog, authentication, documentation, and 25 more developer resources.'
plans:
- name: RingKit Plans Pricing
  plan_count: 2
  slug: ringkit-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: RingKit API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 6
  slug: ringkit-com-rules
score:
  band: developing
  composite: 48.6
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
    base: 47.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.64
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: unknown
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
security:
- kind: authentication
  name: RingKit Authentication
  slug: ringkit-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: RingKit Domain Security
  slug: ringkit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RingKit Vulnerability Disclosure
  slug: ringkit-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: ringkit-com-accept-call-offer
  slug: ringkit-com-accept-call-offer
  url: https://artifacts.apis.io/ringkit-com/skills/ringkit-com-accept-call-offer.md
- name: ringkit-com-manage-business
  slug: ringkit-com-manage-business
  url: https://artifacts.apis.io/ringkit-com/skills/ringkit-com-manage-business.md
- name: ringkit-com-manage-webhooks
  slug: ringkit-com-manage-webhooks
  url: https://artifacts.apis.io/ringkit-com/skills/ringkit-com-manage-webhooks.md
- name: ringkit-com-onboarding-flow
  slug: ringkit-com-onboarding-flow
  url: https://artifacts.apis.io/ringkit-com/skills/ringkit-com-onboarding-flow.md
- name: ringkit-com-top-up-wallet
  slug: ringkit-com-top-up-wallet
  url: https://artifacts.apis.io/ringkit-com/skills/ringkit-com-top-up-wallet.md
slug: ringkit-com
tags:
- Company
- Artificial Intelligence
- Receptionist
- Telephony
- Pay-per-minute
website: https://www.ringkit.com
---
