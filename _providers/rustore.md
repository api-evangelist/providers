---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: verified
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://vkpns.rustore.ru
  baseurl_source: declared
  description: Server API for sending push notifications to Android devices via RuStore, designed as a drop-in replacement for Firebase Cloud Messaging. Messages are sent per push token with POST /v1/projects/{proje
  name: RuStore Push API
  slug: rustore-push-api
- description: Topic-based push API for subscribing and unsubscribing device push tokens to project topics in batches and publishing a notification to every subscriber of a topic, authorized with a project service t
  name: RuStore Push Topics API
  slug: rustore-push-topics-api
- baseURL: https://public-api-m.rustore.ru
  baseurl_source: declared
  description: Developer API for the RuStore console covering app upload and publication (drafts, APK/AAB, icons, screenshots, versions), user reviews and feedback answers, app ratings, product and subscription cata
  name: RuStore Public API
  slug: rustore-public-api
artifact_total: 20
asyncapis:
- description: ''
  name: Rustore Webhooks
  slug: rustore-webhooks
common:
- group: design
  href: https://artifacts.apis.io/rustore/rules/rustore-rules.yml
  title: ''
  type: Spectral
  url: rules/rustore-rules.yml
- group: design
  href: https://artifacts.apis.io/rustore/json-ld/rustore-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rustore-context.jsonld
- group: design
  href: https://artifacts.apis.io/rustore/vocabulary/rustore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rustore-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rustore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rustore/asyncapi/rustore-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rustore-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rustore/data-model/rustore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rustore-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rustore/changelog/rustore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rustore-changelog.yml
- group: design
  href: https://artifacts.apis.io/rustore/conventions/rustore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rustore-conventions.yml
- group: start
  href: https://artifacts.apis.io/rustore/sandbox/rustore-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rustore-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/rustore/authentication/rustore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rustore-authentication.yml
- group: design
  href: https://artifacts.apis.io/rustore/lifecycle/rustore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rustore-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rustore/errors/rustore-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rustore-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rustore/conformance/rustore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rustore-conformance.yml
- group: other
  href: https://artifacts.apis.io/rustore/hosts/rustore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rustore-hosts.yml
- group: build
  href: https://artifacts.apis.io/rustore/integrations/rustore-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rustore-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/rustore/packages/rustore-packages.yml
  title: ''
  type: Packages
  url: packages/rustore-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.rustore.ru/help/sdk
- group: auth
  href: https://artifacts.apis.io/rustore/security/rustore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rustore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rustore.ru/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rustore.ru/developer
- group: docs
  title: ''
  type: Documentation
  url: https://www.rustore.ru/help/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rustore.ru/help/en/sdk/push-notifications/test-push-notifications
- group: start
  title: ''
  type: Login
  url: https://console.rustore.ru/
- group: operate
  title: ''
  type: Support
  url: https://www.rustore.ru/help/en/contact-support
- group: company
  title: ''
  type: Blog
  url: https://www.rustore.ru/developer/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rustore.ru/help/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rustore.ru/help/legal/devs/privacy-policy-developers
- group: build
  title: ''
  type: SourceCode
  url: https://gitflic.ru/project/rustore/flutter-rustore-push
- group: company
  title: ''
  type: Newsroom
  url: https://www.rustore.ru/catalog/news
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rustore.ru/help/legal/devs/privacy-policy-developers
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://api.rustore.ru/mcp
  - status: 403
    url: https://api.gitflic.ru/mcp
  - status: 200
    url: https://www.rustore.ru/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: RuStore is the Russian Android app store and developer platform operated within the VK ecosystem. Its developer surface includes the RuStore push notification service, a Firebase-compatible server API (vkpns.rustore.ru) for sending push notifications to Android devices through RuStore and other VK distributor apps, with topic-based subscription and publishing on vkpns-topics.rustore.ru, plus client Push SDKs for Kotlin/Java, Flutter, React Native, Unity, Godot, Defold and Unreal. RuStore also publishes the RuStore Public API (public-api-m.rustore.ru) for app publication, review and feedback management, product catalog, and payment and subscription validation, authenticated with a signed JWE token. The record was surfaced as "RuStore push" from application blueprints. RuStore is operated by OOO "Mnogo prilozheniy" (ООО «Много приложений», Moscow), the rights holder of the service per its developer privacy policy; RuStore docs note the Push SDK itself is developed by VK.
image: https://www.rustore.ru/help/logo.png
json_schemas:
- name: GetPublicSandboxSubscriptionSubscriptiontokenResponse
  property_count: 27
  slug: rustore-get-public-sandbox-subscription-subscriptiontoken-response
- name: GetPublicSubscriptionSubscriptiontokenResponse
  property_count: 33
  slug: rustore-get-public-subscription-subscriptiontoken-response
- name: GetPublicV1ApplicationPackagenameVersionResponse
  property_count: 22
  slug: rustore-get-public-v1-application-packagename-version-response
- name: PatchPublicV2ApplicationPackagenameVersionVersionidRequest
  property_count: 24
  slug: rustore-patch-public-v2-application-packagename-version-versionid-request
- name: PostPublicV1ApplicationPackagenameVersionRequest
  property_count: 25
  slug: rustore-post-public-v1-application-packagename-version-request
- name: PostV1ProjectsProjectidMessagesSendRequest
  property_count: 18
  slug: rustore-post-v1-projects-projectid-messages-send-request
jsonld:
- class_count: 79
  name: Rustore Context
  property_count: 140
  slug: rustore-context
layout: provider
modified: '2026-12-24'
name: RuStore
nav: Providers
network: true
overview: 'RuStore is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Push API, Public API, and 1 more. Tagged areas include Company, Push Notifications, Mobile, Android, and App Store.


  The RuStore catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RuStore''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, support, engineering blog, and 23 more developer resources.'
plans:
- name: RuStore Plans Pricing
  plan_count: 0
  slug: rustore-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: RuStore Rate Limits
  slug: rustore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: RuStore API Rules
  rule_count: 47
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 8
  slug: rustore-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    base: 42.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.71
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 26.2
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RuStore Authentication
  slug: rustore-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RuStore Domain Security
  slug: rustore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: rustore-answer-app-review
  slug: rustore-answer-app-review
  url: https://artifacts.apis.io/rustore/skills/rustore-answer-app-review.md
- name: rustore-publish-app-version
  slug: rustore-publish-app-version
  url: https://artifacts.apis.io/rustore/skills/rustore-publish-app-version.md
- name: rustore-refund-purchase
  slug: rustore-refund-purchase
  url: https://artifacts.apis.io/rustore/skills/rustore-refund-purchase.md
- name: rustore-send-push-notification
  slug: rustore-send-push-notification
  url: https://artifacts.apis.io/rustore/skills/rustore-send-push-notification.md
slug: rustore
tags:
- Company
- Push Notifications
- Mobile
- Android
- App Store
- Messaging
- In-App Payments
website: https://www.rustore.ru/
---
