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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Meet.bot Agentic Access
  operation_count: 20
  slug: meet-bot-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- baseURL: https://meet.bot/api
  baseurl_source: declared
  description: The API v1 API from Meet.bot — 12 operation(s) for api v1.
  name: Meet.bot API v1 API
  slug: meet-bot-api-v1-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/meet-bot/agentic-access/meet-bot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meet-bot-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/meet-bot/plans/meet-bot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meet-bot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meet-bot/rules/meet-bot-rules.yml
  title: ''
  type: Spectral
  url: rules/meet-bot-rules.yml
- group: design
  href: https://artifacts.apis.io/meet-bot/json-ld/meet-bot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meet-bot-context.jsonld
- group: design
  href: https://artifacts.apis.io/meet-bot/vocabulary/meet-bot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meet-bot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/meet-bot/data-model/meet-bot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meet-bot-data-model.yml
- group: design
  href: https://artifacts.apis.io/meet-bot/errors/meet-bot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meet-bot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meet-bot/conformance/meet-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meet-bot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meet-bot/llms/meet-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meet-bot-llms.txt
- group: other
  href: https://artifacts.apis.io/meet-bot/hosts/meet-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meet-bot-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meet.bot/terms
- group: operate
  title: ''
  type: Support
  url: https://help.meet.bot/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meet.bot/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://meet.bot/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://meet.bot/developers
- group: docs
  title: ''
  type: Documentation
  url: https://help.meet.bot/
- group: auth
  href: https://artifacts.apis.io/meet-bot/authentication/meet-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meet-bot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meet-bot/security/meet-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meet-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meet.bot/
created: '2026-11-18'
description: 'meet-bot is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: BookSlot
  property_count: 8
  slug: meet-bot-book-slot
- name: BookingPage
  property_count: 18
  slug: meet-bot-booking-page
- name: CreateMeeting
  property_count: 10
  slug: meet-bot-create-meeting
- name: PatchedBookingPage
  property_count: 18
  slug: meet-bot-patched-booking-page
- name: PatchedUpdateEvent
  property_count: 6
  slug: meet-bot-patched-update-event
- name: UserWebhook
  property_count: 10
  slug: meet-bot-user-webhook
jsonld:
- class_count: 27
  name: Meet Bot Context
  property_count: 59
  slug: meet-bot-context
layout: provider
modified: '2026-11-18'
name: Meet.bot
nav: Providers
network: true
overview: 'Meet.bot publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: API v1 API. Tagged areas include Scheduling, AI Agents, Integration, Meetings, and Automation.


  The Meet.bot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Meet.bot''s developer surface includes support, pricing, documentation, authentication, and 15 more developer resources.'
plans:
- name: Meet.bot Plans Pricing
  plan_count: 11
  slug: meet-bot-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Meet.bot API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: meet-bot-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 34.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meet-bot/meet-bot-2026-12-08T230620.png
security:
- kind: authentication
  name: Meet.bot Authentication
  slug: meet-bot-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Meet.bot Domain Security
  slug: meet-bot-domain-security
  summary_line: TLSv1.2 · DMARC
slug: meet-bot
tags:
- Scheduling
- AI Agents
- Integration
- Meetings
- Automation
website: https://meet.bot/
---
