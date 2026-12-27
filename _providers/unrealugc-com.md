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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: UnrealUGC API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: UnrealUGC API
  slug: unrealugc-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Unrealugc Com Webhooks
  slug: unrealugc-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/unrealugc-com/capabilities/unrealugc-com-capability-edges.yml
  title: UnrealUGC Business Capability Map
  type: CapabilityMap
  url: capabilities/unrealugc-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/unrealugc-com/plans/unrealugc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unrealugc-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unrealugc-com/rules/unrealugc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unrealugc-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unrealugc-com/json-ld/unrealugc-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unrealugc-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/unrealugc-com/vocabulary/unrealugc-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unrealugc-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unrealugc-com/asyncapi/unrealugc-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unrealugc-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/unrealugc-com/data-model/unrealugc-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unrealugc-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/unrealugc-com/conventions/unrealugc-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unrealugc-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/unrealugc-com/conformance/unrealugc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unrealugc-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/unrealugc-com/hosts/unrealugc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unrealugc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unrealugc-com/vendors/unrealugc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unrealugc-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unrealugc.com/terms
- group: operate
  title: ''
  type: Support
  url: https://unrealugc.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unrealugc.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://unrealugc.com/pricing
- group: start
  title: ''
  type: Login
  url: https://unrealugc.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://unrealugc.com/docs
- group: company
  title: ''
  type: Blog
  url: https://unrealugc.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://unrealugc.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UnrealUGC
- group: auth
  href: https://artifacts.apis.io/unrealugc-com/security/unrealugc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unrealugc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unrealugc.com/
coverage:
  checked: '2026-11-27'
  detail: Documentation is served as HTML without a machine‑readable OpenAPI or GraphQL spec.
  evidence:
  - status: 200
    url: https://unrealugc.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: UnrealUGC provides AI-generated user‑generated content (UGC) video ads. Users select an AI creator, write a script, and receive ready‑to‑run video ads. Credit packs start at $19 with no subscription required. The platform aims to simplify ad creation for marketers and creators, offering fast, realistic video generation.
image: https://unrealugc.com/opengraph-image
json_schemas:
- name: GetCreatorsResponse
  property_count: 12
  slug: unrealugc-com-get-creators-response
- name: GetModelsResponse
  property_count: 8
  slug: unrealugc-com-get-models-response
- name: GetProjectsIdResponse
  property_count: 10
  slug: unrealugc-com-get-projects-id-response
- name: PostV1ProjectsResponse
  property_count: 10
  slug: unrealugc-com-post-v1-projects-response
- name: PostV1VideosEstimateRequest
  property_count: 12
  slug: unrealugc-com-post-v1-videos-estimate-request
- name: PostV1VideosRequest
  property_count: 12
  slug: unrealugc-com-post-v1-videos-request
jsonld:
- class_count: 39
  name: Unrealugc Com Context
  property_count: 54
  slug: unrealugc-com-context
layout: provider
modified: '2026-11-27'
name: UnrealUGC
nav: Providers
network: true
overview: 'UnrealUGC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Advertising, Marketing, and UGC.


  The UnrealUGC catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  UnrealUGC''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: UnrealUGC Plans Pricing
  plan_count: 6
  slug: unrealugc-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: UnrealUGC API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: unrealugc-com-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 36.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UnrealUGC Domain Security
  slug: unrealugc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unrealugc-com
tags:
- Artificial Intelligence
- Video
- Advertising
- Marketing
- UGC
website: https://unrealugc.com/
---
