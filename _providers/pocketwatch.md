---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
  score: 14.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Pocketwatch platform providing sensor data, device configuration and operational metrics.
  name: Pocketwatch API
  slug: pocketwatch-api
- description: Multi-tenant SPC & AI coaching platform for manufacturing.
  name: Pocketwatch.ai API API
  slug: pocketwatch-ai-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/pocketwatch/rules/pocketwatch-rules.yml
  title: ''
  type: Spectral
  url: rules/pocketwatch-rules.yml
- group: design
  href: https://artifacts.apis.io/pocketwatch/json-ld/pocketwatch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pocketwatch-context.jsonld
- group: design
  href: https://artifacts.apis.io/pocketwatch/vocabulary/pocketwatch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pocketwatch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pocketwatch/data-model/pocketwatch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pocketwatch-data-model.yml
- group: design
  href: https://artifacts.apis.io/pocketwatch/conventions/pocketwatch-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pocketwatch-conventions.yml
- group: design
  href: https://artifacts.apis.io/pocketwatch/conventions/pocketwatch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pocketwatch-conventions.yml
- group: design
  href: https://artifacts.apis.io/pocketwatch/errors/pocketwatch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pocketwatch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pocketwatch/conformance/pocketwatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pocketwatch-conformance.yml
- group: other
  href: https://artifacts.apis.io/pocketwatch/hosts/pocketwatch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pocketwatch-hosts.yml
- group: other
  href: https://artifacts.apis.io/pocketwatch/vendors/pocketwatch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pocketwatch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pocketwatch.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pocketwatch.ai/privacy
- group: auth
  href: https://artifacts.apis.io/pocketwatch/security/pocketwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocketwatch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pocketwatch.ai/
created: '2026-12-19'
description: Pocketwatch provides manufacturing process control solutions, enabling real‑time monitoring and analytics of production lines through a cloud‑based platform. Their API allows developers to integrate sensor data, manage device configurations, and retrieve operational metrics, supporting Industry 4.0 initiatives and improving operational efficiency for factories worldwide.
json_schemas:
- name: AskRequest
  property_count: 12
  slug: pocketwatch-ask-request
- name: AskResponse
  property_count: 16
  slug: pocketwatch-ask-response
- name: ChartShareCreateRequest
  property_count: 13
  slug: pocketwatch-chart-share-create-request
- name: ChartShareListItem
  property_count: 18
  slug: pocketwatch-chart-share-list-item
- name: DetailedProfileResponse
  property_count: 14
  slug: pocketwatch-detailed-profile-response
- name: UserSetupCreate
  property_count: 10
  slug: pocketwatch-user-setup-create
jsonld:
- class_count: 120
  name: Pocketwatch Context
  property_count: 256
  slug: pocketwatch-context
layout: provider
modified: '2026-12-19'
name: Pocketwatch
nav: Providers
network: true
overview: 'Pocketwatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Pocketwatch.ai API API, and 1 more. Tagged areas include Manufacturing, IoT, Industry 4.0, and Cloud.


  The Pocketwatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Pocketwatch API Rules
  rule_count: 48
  severity_counts:
    error: 33
    hint: 0
    info: 5
    warn: 10
  slug: pocketwatch-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 25.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: domain-security
  name: Pocketwatch Domain Security
  slug: pocketwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pocketwatch
tags:
- Manufacturing
- IoT
- Industry 4.0
- Cloud
website: https://www.pocketwatch.ai/
---
