---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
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
api_count: 2
apis:
- description: REST API for Tweek tasks and calendars
  name: Tweek API
  slug: tweek-api
- baseURL: https://tweek.so
  baseurl_source: declared
  description: Tweek API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Tweek API
  slug: tweek-so-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/tweek-so/plans/tweek-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tweek-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tweek-so/rules/tweek-so-rules.yml
  title: ''
  type: Spectral
  url: rules/tweek-so-rules.yml
- group: design
  href: https://artifacts.apis.io/tweek-so/json-ld/tweek-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tweek-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/tweek-so/vocabulary/tweek-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tweek-so-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tweek-so/data-model/tweek-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tweek-so-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tweek-so/changelog/tweek-so-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tweek-so-changelog.yml
- group: design
  href: https://artifacts.apis.io/tweek-so/conformance/tweek-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tweek-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tweek-so/llms/tweek-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tweek-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/tweek-so/well-known/tweek-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tweek-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/tweek-so/hosts/tweek-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tweek-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/tweek-so/vendors/tweek-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tweek-so-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://tweek.so/calendar/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://tweek.so/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://tweek.so/calendar/blog
- group: auth
  href: https://artifacts.apis.io/tweek-so/security/tweek-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tweek-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tweek.so/
- group: docs
  title: ''
  type: Documentation
  url: https://tweek.so/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tweek.so/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://tweek.so/calendar/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tweek.so/calendar/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tweek.so/calendar/privacy
- group: operate
  title: ''
  type: Support
  url: https://tweek.so/calendar/help
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://tweek.so/mcp
  - status: 200
    url: https://tweek.so/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Tweek provides a minimal weekly planner and to‑do list app that syncs across devices and calendars. It offers a free tier with core task management and a Premium plan unlocking subtasks, attachments, recurring tasks, and calendar integrations with Google, Outlook, and Apple. The service runs on Google Cloud Firestore, encrypting data at rest, and exposes a REST API and an MCP server for AI assistants. Users can share calendars via links, and the platform includes web, iOS, Android, and desktop clients.
image: https://tweek.so/og-tweek-image.png
json_schemas:
- name: GetApiV1CustomColorsResponse
  property_count: 3
  slug: tweek-so-get-api-v1-custom-colors-response
- name: GetApiV1TasksIdResponse
  property_count: 7
  slug: tweek-so-get-api-v1-tasks-id-response
- name: PostApiV1Oauth2IntrospectResponse
  property_count: 2
  slug: tweek-so-post-api-v1-oauth2-introspect-response
- name: PostApiV1Oauth2TokenResponse
  property_count: 1
  slug: tweek-so-post-api-v1-oauth2-token-response
- name: PostApiV1TasksRequest
  property_count: 4
  slug: tweek-so-post-api-v1-tasks-request
jsonld:
- class_count: 5
  name: Tweek So Context
  property_count: 9
  slug: tweek-so-context
layout: provider
modified: '2026-11-27'
name: Tweek
nav: Providers
network: true
overview: 'Tweek is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Calendar, To-Do, and Task Management.


  The Tweek catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tweek''s developer surface includes changelog, engineering blog, documentation, API reference, pricing, support, and 16 more developer resources.'
plans:
- name: Tweek Plans Pricing
  plan_count: 4
  slug: tweek-so-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Tweek API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: tweek-so-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 33.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tweek Domain Security
  slug: tweek-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tweek-so
tags:
- Calendar
- To-Do
- Task Management
website: https://tweek.so/
---
