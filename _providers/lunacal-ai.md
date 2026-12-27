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
    agent_skills: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Lunacal API provides scheduling and appointment booking functionality as documented in the developer portal.
  name: Lunacal API
  slug: lunacal-api
- baseURL: https://app.lunacal.ai
  baseurl_source: declared
  description: 'Lunacal API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Lunacal API
  slug: lunacal-ai-api
artifact_total: 14
asyncapis:
- description: ''
  name: Lunacal Ai Webhooks
  slug: lunacal-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/lunacal-ai/plans/lunacal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lunacal-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lunacal-ai/rules/lunacal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lunacal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lunacal-ai/json-ld/lunacal-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lunacal-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lunacal-ai/vocabulary/lunacal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lunacal-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lunacal-ai/asyncapi/lunacal-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lunacal-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lunacal-ai/data-model/lunacal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lunacal-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lunacal-ai/authentication/lunacal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lunacal-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/lunacal-ai/conformance/lunacal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lunacal-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lunacal-ai/llms/lunacal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lunacal-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/lunacal-ai/a2a/lunacal-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lunacal-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/lunacal-ai/hosts/lunacal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lunacal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lunacal-ai/vendors/lunacal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lunacal-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://help.lunacal.ai/webhooks
- group: commercial
  title: ''
  type: Pricing
  url: https://lunacal.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.lunacal.ai/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.lunacal.ai/event-types/event-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.lunacal.ai/
- group: auth
  href: https://artifacts.apis.io/lunacal-ai/security/lunacal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunacal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lunacal.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lunacal.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://lunacal.ai/terms-of-use
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.lunacal.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.lunacal.ai/.well-known/skills/index.json
created: '2026-11-17'
description: Lunacal provides an online appointment booking and scheduling platform for businesses of all sizes. Their AI‑powered system supports multi‑service bookings, team scheduling, payments, calendar sync, and customizable workflows across industries such as legal, consulting, healthcare, education, and personal services. Operating from Sheridan, WY, Lunacal serves a global customer base with a GDPR‑compliant, commission‑free solution.
json_schemas:
- name: PostApiAvailabilityRequest
  property_count: 4
  slug: lunacal-ai-post-api-availability-request
- name: PostApiBookingsCreateRequest
  property_count: 8
  slug: lunacal-ai-post-api-bookings-create-request
- name: PostApiBookingsListRequest
  property_count: 2
  slug: lunacal-ai-post-api-bookings-list-request
- name: PostApiEventTypesCreateRequest
  property_count: 3
  slug: lunacal-ai-post-api-event-types-create-request
- name: PostApiEventTypesListRequest
  property_count: 1
  slug: lunacal-ai-post-api-event-types-list-request
- name: PostApiEventTypesUpdateRequest
  property_count: 3
  slug: lunacal-ai-post-api-event-types-update-request
jsonld:
- class_count: 11
  name: Lunacal Ai Context
  property_count: 20
  slug: lunacal-ai-context
layout: provider
modified: '2026-11-17'
name: Lunacal
nav: Providers
network: true
overview: 'Lunacal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Appointment, Artificial Intelligence, Software-as-a-Service, and Business.


  The Lunacal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lunacal''s developer surface includes authentication, pricing, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Lunacal Plans Pricing
  plan_count: 3
  slug: lunacal-ai-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Lunacal API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: lunacal-ai-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 39.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 38.8
    discoverability: 60.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lunacal-ai/lunacal-ai-2026-12-08T225532.png
security:
- kind: authentication
  name: Lunacal Authentication
  slug: lunacal-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lunacal Domain Security
  slug: lunacal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lunacal-ai
tags:
- Scheduling
- Appointment
- Artificial Intelligence
- Software-as-a-Service
- Business
website: https://lunacal.ai/
---
