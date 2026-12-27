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
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for The Margin family organizer and planner app
  name: The Margin API
  slug: the-margin-api
- baseURL: https://mcp.themarginapp.com
  baseurl_source: declared
  description: The Margin API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: The Margin API
  slug: themarginapp-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Themarginapp Com Webhooks
  slug: themarginapp-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/themarginapp-com/plans/themarginapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/themarginapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/themarginapp-com/rules/themarginapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/themarginapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/themarginapp-com/json-ld/themarginapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/themarginapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/themarginapp-com/vocabulary/themarginapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/themarginapp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/themarginapp-com/asyncapi/themarginapp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/themarginapp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/themarginapp-com/data-model/themarginapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/themarginapp-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/themarginapp-com/changelog/themarginapp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/themarginapp-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://themarginapp.com/trust
- group: auth
  href: https://artifacts.apis.io/themarginapp-com/authentication/themarginapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/themarginapp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/themarginapp-com/conformance/themarginapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/themarginapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/themarginapp-com/llms/themarginapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/themarginapp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/themarginapp-com/a2a/themarginapp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/themarginapp-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/themarginapp-com/well-known/themarginapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/themarginapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/themarginapp-com/hosts/themarginapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/themarginapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/themarginapp-com/vendors/themarginapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/themarginapp-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://themarginapp.com/status
- group: start
  title: ''
  type: Login
  url: https://themarginapp.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rabhanz
- group: operate
  title: ''
  type: ChangeLog
  url: https://themarginapp.com/changelog
- group: auth
  href: https://artifacts.apis.io/themarginapp-com/security/themarginapp-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/themarginapp-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/themarginapp-com/security/themarginapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/themarginapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://themarginapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://themarginapp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://themarginapp.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://themarginapp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://themarginapp.com/terms
created: '2026-11-26'
description: The Margin is a family organizer and planner app that combines chores, meals, grocery lists, money management, notes, and boards into a single offline-first experience. Powered by an AI assistant, it helps families coordinate daily life, offering 505 MCP tools, multiple themes, and a chat feature, all without requiring an account. The platform emphasizes privacy, offline capability, and seamless collaboration across devices.
image: https://themarginapp.com/opengraph-image.png?opengraph-image.9d2cfab1.png
json_schemas:
- name: PostApiWebhooksActionsCardsRequest
  property_count: 6
  slug: themarginapp-com-post-api-webhooks-actions-cards-request
- name: PostApiWebhooksActionsNotesRequest
  property_count: 2
  slug: themarginapp-com-post-api-webhooks-actions-notes-request
- name: PostApiWebhooksActionsShoppingItemsRequest
  property_count: 3
  slug: themarginapp-com-post-api-webhooks-actions-shopping-items-request
- name: PostApiWebhooksSubscribeRequest
  property_count: 2
  slug: themarginapp-com-post-api-webhooks-subscribe-request
- name: PostApiWebhooksSubscribeResponse
  property_count: 1
  slug: themarginapp-com-post-api-webhooks-subscribe-response
jsonld:
- class_count: 5
  name: Themarginapp Com Context
  property_count: 13
  slug: themarginapp-com-context
layout: provider
modified: '2026-11-26'
name: The Margin
nav: Providers
network: true
overview: 'The Margin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Family Organizer, Planner, AI Assistant, Chores, and Family Chat.


  The The Margin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  The Margin''s developer surface includes changelog, authentication, documentation, pricing, and 22 more developer resources.'
plans:
- name: The Margin Plans Pricing
  plan_count: 5
  slug: themarginapp-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: The Margin API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: themarginapp-com-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 17.9
      score: 25.6
      weight: 0.15
    base: 43.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.19
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.2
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: The Margin Authentication
  slug: themarginapp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: The Margin Domain Security
  slug: themarginapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: The Margin Trust Center
  slug: themarginapp-com-trust-center
  summary_line: SOC 2
slug: themarginapp-com
tags:
- Family Organizer
- Planner
- AI Assistant
- Chores
- Family Chat
website: https://themarginapp.com/
---
