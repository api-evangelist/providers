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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.todowl.com
  baseurl_source: declared
  description: ToDowl API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: ToDowl API
  slug: todowl-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/todowl-com/plans/todowl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/todowl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/todowl-com/rules/todowl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/todowl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/todowl-com/json-ld/todowl-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/todowl-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/todowl-com/vocabulary/todowl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/todowl-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/todowl-com/data-model/todowl-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/todowl-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/todowl-com/changelog/todowl-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/todowl-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/todowl-com/authentication/todowl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/todowl-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/todowl-com/conformance/todowl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/todowl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/todowl-com/llms/todowl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/todowl-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/todowl-com/well-known/todowl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/todowl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/todowl-com/hosts/todowl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/todowl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/todowl-com/vendors/todowl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/todowl-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://todowl.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.todowl.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://todowl.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://todowl.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.todowl.com/articles/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://todowl.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://todowl.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.todowl.com/
- group: auth
  href: https://artifacts.apis.io/todowl-com/security/todowl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/todowl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://todowl.com/
created: '2026-11-26'
description: ToDowl is a productivity platform built by Supafast that combines tasks, calendar, notes, and money tracking into a single app. It helps individuals and small teams manage projects, schedule events, and keep financial records across multiple currencies, offering free unlimited tasks and notes with optional paid features for calendar sync and advanced budgeting.
image: https://todowl.com/og-image.png
json_schemas:
- name: DeleteAuthTokensIdResponse
  property_count: 8
  slug: todowl-com-delete-auth-tokens-id-response
- name: GetHealthResponse
  property_count: 3
  slug: todowl-com-get-health-response
- name: PostAssistantChatRequest
  property_count: 5
  slug: todowl-com-post-assistant-chat-request
- name: PostAssistantChatResponse
  property_count: 6
  slug: todowl-com-post-assistant-chat-response
- name: PostAssistantTitleRequest
  property_count: 2
  slug: todowl-com-post-assistant-title-request
- name: PostAuthTokenResponse
  property_count: 9
  slug: todowl-com-post-auth-token-response
jsonld:
- class_count: 10
  name: Todowl Com Context
  property_count: 27
  slug: todowl-com-context
layout: provider
modified: '2026-11-26'
name: ToDowl
nav: Providers
network: true
overview: 'ToDowl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Calendar, Notes, AI Assistant, and Integration.


  The ToDowl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ToDowl''s developer surface includes changelog, authentication, support, pricing, getting-started guide, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: ToDowl Plans Pricing
  plan_count: 3
  slug: todowl-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ToDowl API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: todowl-com-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    base: 36.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ToDowl Authentication
  slug: todowl-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ToDowl Domain Security
  slug: todowl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: todowl-com
tags:
- Calendar
- Notes
- AI Assistant
- Integration
website: https://todowl.com/
---
