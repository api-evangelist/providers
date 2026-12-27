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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for URBot marketplace, accessible via Swagger UI.
  name: URBot API
  slug: urbot-api
- baseURL: https://urbot.net
  baseurl_source: declared
  description: URBot API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: URBot API
  slug: urbot-net-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/urbot-net/plans/urbot-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urbot-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/urbot-net/rules/urbot-net-rules.yml
  title: ''
  type: Spectral
  url: rules/urbot-net-rules.yml
- group: design
  href: https://artifacts.apis.io/urbot-net/json-ld/urbot-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/urbot-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/urbot-net/vocabulary/urbot-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/urbot-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/urbot-net/data-model/urbot-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/urbot-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/urbot-net/security/urbot-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/urbot-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/urbot-net/authentication/urbot-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urbot-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/urbot-net/conformance/urbot-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urbot-net-conformance.yml
- group: auth
  href: https://artifacts.apis.io/urbot-net/well-known/urbot-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/urbot-net-security.txt
- group: agent
  href: https://artifacts.apis.io/urbot-net/well-known/urbot-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urbot-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/urbot-net/hosts/urbot-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/urbot-net-hosts.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://urbot.net/roadmap/
- group: start
  title: ''
  type: Login
  url: https://urbot.net/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://urbot.net/changelog/
- group: company
  title: ''
  type: Blog
  url: https://urbot.net/blog/
- group: auth
  href: https://artifacts.apis.io/urbot-net/security/urbot-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/urbot-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/urbot-net/security/urbot-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbot-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urbot.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://urbot.net/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://urbot.net/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://urbot.net/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://urbot.net/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urbot.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urbot.net/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://urbot.net/status/
- group: operate
  title: ''
  type: Support
  url: https://urbot.net/contact/
coverage:
  checked: '2026-11-27'
  detail: Swagger UI page loads via JavaScript and does not expose a raw OpenAPI document.
  evidence:
  - status: 200
    url: https://urbot.net/docs/api/swagger/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: 'URBot provides a marketplace of 156 specialized AI expert bots that run locally on user hardware. Users can purchase individual bots for a one‑time fee as low as $1, with zero‑knowledge privacy: all conversations are encrypted client‑side and never stored on URBot servers. The platform offers cross‑bot memory, AES‑256 encryption, anti‑hack monitoring, and a suite of developer tools. Founded in 2026 by TransSyndicate Inc., URBot emphasizes affordability, data ownership, and open protocols for AI assistance across education, health, finance, and creative domains.'
image: https://urbot.net/images/urbot-og.svg
json_schemas:
- name: GetApiMemoriesConversationidResponse
  property_count: 4
  slug: urbot-net-get-api-memories-conversationid-response
- name: GetApiProductsResponse
  property_count: 2
  slug: urbot-net-get-api-products-response
- name: PostApiChatResponse
  property_count: 5
  slug: urbot-net-post-api-chat-response
- name: PostApiMcpInitializeRequest
  property_count: 4
  slug: urbot-net-post-api-mcp-initialize-request
- name: PostApiMcpInitializeResponse
  property_count: 2
  slug: urbot-net-post-api-mcp-initialize-response
- name: PostApiMcpToolsCallRequest
  property_count: 4
  slug: urbot-net-post-api-mcp-tools-call-request
jsonld:
- class_count: 14
  name: Urbot Net Context
  property_count: 24
  slug: urbot-net-context
layout: provider
modified: '2026-11-27'
name: URBot
nav: Providers
network: true
overview: 'URBot is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Privacy, Bots, and Low Cost.


  The URBot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  URBot''s developer surface includes authentication, changelog, engineering blog, documentation, API reference, pricing, support, and 19 more developer resources.'
plans:
- name: URBot Plans Pricing
  plan_count: 4
  slug: urbot-net-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: URBot API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: urbot-net-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 43.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: URBot Authentication
  slug: urbot-net-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: URBot Domain Security
  slug: urbot-net-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: URBot Vulnerability Disclosure
  slug: urbot-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: urbot-net
tags:
- Artificial Intelligence
- Marketplace
- Privacy
- Bots
- Low Cost
website: https://urbot.net/
---
