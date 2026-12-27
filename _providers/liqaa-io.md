---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: LIQAA Agentic Access
  operation_count: 8
  slug: liqaa-io-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- baseURL: https://liqaa.io/api/public/v1
  baseurl_source: declared
  description: Persistent rooms — one per (caller, callee, conversation_id).
  name: LIQAA Conversations API
  slug: liqaa-io-conversations-api
- baseURL: https://liqaa.io/api/public/v1
  baseurl_source: declared
  description: Browser-safe JWT exchange.
  name: LIQAA Tokens API
  slug: liqaa-io-tokens-api
- baseURL: https://liqaa.io/api/public/v1
  baseurl_source: declared
  description: HMAC-signed event delivery.
  name: LIQAA Webhooks API
  slug: liqaa-io-webhooks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/liqaa-io/capabilities/liqaa-io-capability-edges.yml
  title: LIQAA Business Capability Map
  type: CapabilityMap
  url: capabilities/liqaa-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/liqaa-io/agentic-access/liqaa-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liqaa-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/liqaa-io/plans/liqaa-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liqaa-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/liqaa-io/rules/liqaa-io-rules.yml
  title: ''
  type: Spectral
  url: rules/liqaa-io-rules.yml
- group: design
  href: https://artifacts.apis.io/liqaa-io/json-ld/liqaa-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liqaa-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/liqaa-io/vocabulary/liqaa-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liqaa-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/liqaa-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/liqaa-io/data-model/liqaa-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liqaa-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://liqaa.io/ar/security
- group: design
  href: https://artifacts.apis.io/liqaa-io/errors/liqaa-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liqaa-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liqaa-io/conformance/liqaa-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liqaa-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liqaa-io/llms/liqaa-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liqaa-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/liqaa-io/well-known/liqaa-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/liqaa-io-security.txt
- group: agent
  href: https://artifacts.apis.io/liqaa-io/well-known/liqaa-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liqaa-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/liqaa-io/hosts/liqaa-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liqaa-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liqaa.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://liqaa.io/status
- group: auth
  title: ''
  type: Security
  url: https://liqaa.io/security
- group: start
  title: ''
  type: Sandbox
  url: https://liqaa.io/ar/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liqaa.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://liqaa.io/pricing
- group: start
  title: ''
  type: Login
  url: https://liqaa.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.liqaa.io/
- group: auth
  href: https://artifacts.apis.io/liqaa-io/authentication/liqaa-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liqaa-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liqaa-io/security/liqaa-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liqaa-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/liqaa-io/security/liqaa-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/liqaa-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liqaa-io/security/liqaa-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liqaa-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liqaa.io/
created: '2026-11-17'
description: LIQAA is a sovereign video‑meeting platform for Algeria, offering HD calls, instant messaging, end‑to‑end encrypted meetings, drop‑in SDKs, REST API and webhooks for global teams. Part of the TKAWEN ecosystem, it provides real‑time video and messaging infrastructure for developers.
json_schemas:
- name: ConversationCreate
  property_count: 6
  slug: liqaa-io-conversation-create
- name: Conversation
  property_count: 10
  slug: liqaa-io-conversation
- name: SdkTokenRequest
  property_count: 3
  slug: liqaa-io-sdk-token-request
- name: WebhookCreate
  property_count: 3
  slug: liqaa-io-webhook-create
- name: WebhookDelivery
  property_count: 8
  slug: liqaa-io-webhook-delivery
- name: Webhook
  property_count: 10
  slug: liqaa-io-webhook
jsonld:
- class_count: 8
  name: Liqaa Io Context
  property_count: 37
  slug: liqaa-io-context
layout: provider
modified: '2026-11-17'
name: LIQAA
nav: Providers
network: true
overview: 'LIQAA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Conversations API, Tokens API, and Webhooks API. Tagged areas include Video, Messaging, SDK, Real-Time, and Algeria.


  The LIQAA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LIQAA''s developer surface includes sandbox, pricing, API reference, authentication, and 24 more developer resources.'
plans:
- name: LIQAA Plans Pricing
  plan_count: 4
  slug: liqaa-io-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: LIQAA API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: liqaa-io-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 20.3
    discoverability: 80.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - algeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/liqaa-io/liqaa-io-2026-12-08T224903.png
security:
- kind: authentication
  name: LIQAA Authentication
  slug: liqaa-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LIQAA Domain Security
  slug: liqaa-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LIQAA Vulnerability Disclosure
  slug: liqaa-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LIQAA Trust Center
  slug: liqaa-io-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: create-conversation
  slug: liqaa-io-create-conversation
  url: https://artifacts.apis.io/liqaa-io/skills/liqaa-io-create-conversation.md
slug: liqaa-io
tags:
- Video
- Messaging
- SDK
- Real-Time
- Algeria
- Company
website: https://liqaa.io/
---
