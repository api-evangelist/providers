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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Arena Club API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Arena Club API
  slug: arena-club-api
artifact_total: 15
asyncapis:
- description: ''
  name: Arena Club Webhooks
  slug: arena-club-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/arena-club/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arena-club/asyncapi/arena-club-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/arena-club-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/arena-club/rate-limits/arena-club-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arena-club-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/arena-club/rules/arena-club-rules.yml
  title: ''
  type: Spectral
  url: rules/arena-club-rules.yml
- group: design
  href: https://artifacts.apis.io/arena-club/json-ld/arena-club-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arena-club-context.jsonld
- group: design
  href: https://artifacts.apis.io/arena-club/vocabulary/arena-club-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arena-club-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arena-club/data-model/arena-club-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arena-club-data-model.yml
- group: design
  href: https://artifacts.apis.io/arena-club/conventions/arena-club-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arena-club-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arena-club/authentication/arena-club-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arena-club-authentication.yml
- group: design
  href: https://artifacts.apis.io/arena-club/conformance/arena-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arena-club-conformance.yml
- group: other
  href: https://artifacts.apis.io/arena-club/hosts/arena-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arena-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/arena-club/vendors/arena-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arena-club-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: auth
  href: https://artifacts.apis.io/arena-club/security/arena-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arena-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arenaclub.com
- group: other
  title: ''
  type: Marketplace
  url: https://arenaclub.com/marketplace
- group: operate
  title: ''
  type: Support
  url: https://arenaclubsupport.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://arenaclub.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.arenaclub.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.arenaclub.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arenaclub
- group: commercial
  href: https://artifacts.apis.io/arena-club/terms/arena-club-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arena-club-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arena-club/privacy/arena-club-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arena-club-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arena-club/eligibility/arena-club-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arena-club-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arena-club/ai-preferences/arena-club-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arena-club-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arena-club/data-license/arena-club-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arena-club-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: Arena Club provides no public API specification; attempts to fetch OpenAPI files from api.arenaclub.com returned 404.
  evidence:
  - status: 404
    url: https://api.arenaclub.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Arena Club is a technology-first trading-card and collectibles platform founded in 2022 by entrepreneur Brian Lee and baseball Hall-of-Famer Derek Jeter, operating as Arenaclub.com, Inc. The company combines AI- and computer-vision-assisted card grading, an insured physical vault with 24/7 surveillance and climate control, a digital "Showroom" where collectors organize vaulted cards into collections, and an online marketplace for buying, selling and trading slabbed sports and trading-card-game cards. Members submit cards for grading and vaulting, browse and transact in the marketplace, open digital packs, and can retrieve physical cards from the vault on demand. Arena Club ships web and native iOS/Android apps but publishes no public developer program, API documentation, or machine-readable API contract.
image: https://assets.arenaclub.com/homepage_assets/social_img.png
json_schemas:
- name: GetApiV2ChatRolesResponse
  property_count: 6
  slug: arena-club-get-api-v2-chat-roles-response
- name: GetV2TagsResponse
  property_count: 2
  slug: arena-club-get-v2-tags-response
- name: PostApiV2ChatChatsRequest
  property_count: 5
  slug: arena-club-post-api-v2-chat-chats-request
- name: PostApiV2ChatChatsResponse
  property_count: 12
  slug: arena-club-post-api-v2-chat-chats-response
- name: PostApiV2ChatRolesResponse
  property_count: 6
  slug: arena-club-post-api-v2-chat-roles-response
- name: PutApiV2ChatGoalsGoalidResponse
  property_count: 7
  slug: arena-club-put-api-v2-chat-goals-goalid-response
jsonld:
- class_count: 23
  name: Arena Club Context
  property_count: 41
  slug: arena-club-context
layout: provider
modified: '2026-08-06'
name: Arena Club
nav: Providers
network: true
overview: 'Arena Club is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collectibles, Trading Cards, Marketplace, and E-Commerce.


  The Arena Club catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Arena Club''s developer surface includes authentication, getting-started guide, documentation, support, signup flow, and 22 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 15
  name: Arena Club Rate Limits
  slug: arena-club-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Arena Club API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 1
  slug: arena-club-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 38.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.42
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 39.0
    discoverability: 64.3
    operational_transparency: 40.5
  previous_composite: 39.4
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arena-club/arena-club-2026-08-07T161644.png
security:
- kind: authentication
  name: Arena Club Authentication
  slug: arena-club-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Arena Club Domain Security
  slug: arena-club-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: arena-club-create-chat-agent
  slug: arena-club-create-chat-agent
  url: https://artifacts.apis.io/arena-club/skills/arena-club-create-chat-agent.md
- name: arena-club-manage-tags
  slug: arena-club-manage-tags
  url: https://artifacts.apis.io/arena-club/skills/arena-club-manage-tags.md
slug: arena-club
tags:
- Company
- Collectibles
- Trading Cards
- Marketplace
- E-Commerce
- Sports
- Grading
- Consumer
website: https://arenaclub.com
---
