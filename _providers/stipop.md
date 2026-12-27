---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://messenger.stipop.io
  baseurl_source: declared
  description: 'REST API for chat stickers: search stickers by tag in many languages, list trending search terms and a user''s recent searches, browse the sticker store (trending and new packs, pack details, banners, '
  name: Stipop Chat Sticker API
  slug: chat-sticker-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/stipop/rate-limits/stipop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stipop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stipop/plans/stipop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stipop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stipop/rules/stipop-rules.yml
  title: ''
  type: Spectral
  url: rules/stipop-rules.yml
- group: design
  href: https://artifacts.apis.io/stipop/json-ld/stipop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stipop-context.jsonld
- group: design
  href: https://artifacts.apis.io/stipop/vocabulary/stipop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stipop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stipop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stipop/data-model/stipop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stipop-data-model.yml
- group: design
  href: https://artifacts.apis.io/stipop/conventions/stipop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stipop-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stipop/authentication/stipop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stipop-authentication.yml
- group: design
  href: https://artifacts.apis.io/stipop/errors/stipop-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/stipop-error-codes.yml
- group: design
  href: https://artifacts.apis.io/stipop/conformance/stipop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stipop-conformance.yml
- group: other
  href: https://artifacts.apis.io/stipop/hosts/stipop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stipop-hosts.yml
- group: build
  href: https://artifacts.apis.io/stipop/integrations/stipop-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stipop-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/stipop/packages/stipop-packages.yml
  title: ''
  type: SDKs
  url: packages/stipop-packages.yml
- group: build
  href: https://artifacts.apis.io/stipop/packages/stipop-packages.yml
  title: ''
  type: Packages
  url: packages/stipop-packages.yml
- group: auth
  href: https://artifacts.apis.io/stipop/security/stipop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stipop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stipop.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.stipop.io/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stipop.io/en
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stipop.io/en/chat/api-endpoints/search/sticker-search
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stipop.io/en/chat/get-started/before-you-begin
- group: commercial
  title: ''
  type: Pricing
  url: https://stipop.io/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://stipop.io/en/blog
- group: operate
  title: ''
  type: Support
  url: https://stipop.io/en/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stipop-development
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.stipop.io/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://dashboard.stipop.io/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stipop.io/en/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stipop.io/en/policies/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stipop.io/en/policies/privacy
created: '2026-12-23'
description: Stipop, Inc. is a Y Combinator-backed sticker API and SDK provider that gives chat, social, dating, live-stream, camera and design apps access to a library of sticker artwork published by a global community of creators. Developers integrate through the REST Chat Sticker API (sticker search, trending search terms, sticker store, sticker send analytics, user sticker libraries and gift packs) authenticated with an apikey header, or through native Sticker SDKs for iOS, Android, React, React Native and Flutter, with a dashboard for API keys, analytics and sticker filtering.
image: https://stipop.io/metaImages/thumbnail.png
json_schemas:
- name: GetV1DownloadUseridResponse
  property_count: 11
  slug: stipop-get-v1-download-userid-response
- name: GetV1GiftReceiveUseridResponse
  property_count: 16
  slug: stipop-get-v1-gift-receive-userid-response
- name: GetV1GiftSendUseridResponse
  property_count: 16
  slug: stipop-get-v1-gift-send-userid-response
- name: GetV1MystickerHideUseridResponse
  property_count: 13
  slug: stipop-get-v1-mysticker-hide-userid-response
- name: GetV1MystickerUseridResponse
  property_count: 13
  slug: stipop-get-v1-mysticker-userid-response
- name: PutV1GiftPackageidSenduseridReceiveuseridResponse
  property_count: 16
  slug: stipop-put-v1-gift-packageid-senduserid-receiveuserid-response
jsonld:
- class_count: 18
  name: Stipop Context
  property_count: 34
  slug: stipop-context
layout: provider
modified: '2026-12-23'
name: Stipop
nav: Providers
network: true
overview: 'Stipop is listed with 1 API on the [APIs.io](https://apis.io/) network: Chat Sticker API. Tagged areas include Company, Stickers, Messaging, Chat, and SDK.


  The Stipop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stipop''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 23 more developer resources.'
plans:
- name: Stipop Plans Pricing
  plan_count: 12
  slug: stipop-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Stipop Rate Limits
  slug: stipop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Stipop API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: stipop-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 45.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.37
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stipop Authentication
  slug: stipop-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Stipop Domain Security
  slug: stipop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: stipop-download-sticker-pack
  slug: stipop-download-sticker-pack
  url: https://artifacts.apis.io/stipop/skills/stipop-download-sticker-pack.md
- name: stipop-search-and-send-sticker
  slug: stipop-search-and-send-sticker
  url: https://artifacts.apis.io/stipop/skills/stipop-search-and-send-sticker.md
- name: stipop-send-and-confirm-gift
  slug: stipop-send-and-confirm-gift
  url: https://artifacts.apis.io/stipop/skills/stipop-send-and-confirm-gift.md
slug: stipop
tags:
- Company
- Stickers
- Messaging
- Chat
- SDK
- Content
- Social Media
website: https://stipop.io/
---
