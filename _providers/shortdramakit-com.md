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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 15.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The ShortDramaKit API provides endpoints to search titles, retrieve metadata, and export results as CSV or JSON across supported short‑drama platforms. Documentation is available at the API reference '
  name: ShortDramaKit API
  slug: shortdramakit-api
- description: 'ShortDramaKit API API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: ShortDramaKit API API
  slug: shortdramakit-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/shortdramakit-com/plans/shortdramakit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shortdramakit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shortdramakit-com/rules/shortdramakit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shortdramakit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shortdramakit-com/json-ld/shortdramakit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shortdramakit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shortdramakit-com/vocabulary/shortdramakit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shortdramakit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shortdramakit-com/data-model/shortdramakit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shortdramakit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/shortdramakit-com/conventions/shortdramakit-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shortdramakit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/shortdramakit-com/conventions/shortdramakit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shortdramakit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/shortdramakit-com/conformance/shortdramakit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shortdramakit-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/shortdramakit-com/hosts/shortdramakit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shortdramakit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shortdramakit-com/vendors/shortdramakit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shortdramakit-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shortdramakit-com/security/shortdramakit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortdramakit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shortdramakit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shortdramakit.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://shortdramakit.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://shortdramakit.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://shortdramakit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://shortdramakit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://shortdramakit.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shortdramakit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shortdramakit.com/privacy
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are static HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://shortdramakit.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: ShortDramaKit provides developers with tools to organize and export metadata from various short‑drama platforms. Users can input title links, receive upfront estimates, and generate collections, exporting results as CSV or JSON. The service offers a web interface and an API for searching titles, selecting fields, and downloading data, supporting platforms such as ReelShort, DramaBox, NetShort, GoodShort, ShortMax, and PineDrama. Pricing is transparent, and a free read‑only endpoint allows capability checks without authentication.
image: https://shortdramakit.com/social-card.png
json_schemas:
- name: GetApiV1ToolkitTasksTaskidResponse
  property_count: 2
  slug: shortdramakit-com-get-api-v1-toolkit-tasks-taskid-response
- name: GetApiV1ToolkitTasksTaskidVersionsResponse
  property_count: 2
  slug: shortdramakit-com-get-api-v1-toolkit-tasks-taskid-versions-response
- name: PostApiV1ToolkitQuotesRequest
  property_count: 4
  slug: shortdramakit-com-post-api-v1-toolkit-quotes-request
- name: PostApiV1ToolkitQuotesResponse
  property_count: 2
  slug: shortdramakit-com-post-api-v1-toolkit-quotes-response
- name: PostApiV1ToolkitTasksResponse
  property_count: 2
  slug: shortdramakit-com-post-api-v1-toolkit-tasks-response
- name: PostApiV1ToolkitTasksTaskidAdvanceResponse
  property_count: 2
  slug: shortdramakit-com-post-api-v1-toolkit-tasks-taskid-advance-response
jsonld:
- class_count: 9
  name: Shortdramakit Com Context
  property_count: 8
  slug: shortdramakit-com-context
layout: provider
modified: '2026-11-16'
name: ShortDramaKit API
nav: Providers
network: true
overview: 'ShortDramaKit API is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Short Drama, Data, Research Tools, and Content Catalog.


  The ShortDramaKit API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShortDramaKit API''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 14 more developer resources.'
plans:
- name: ShortDramaKit API Plans Pricing
  plan_count: 3
  slug: shortdramakit-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: ShortDramaKit API API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: shortdramakit-com-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 32.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShortDramaKit API Domain Security
  slug: shortdramakit-com-domain-security
  summary_line: TLSv1.3
slug: shortdramakit-com
tags:
- Short Drama
- Data
- Research Tools
- Content Catalog
website: https://shortdramakit.com/
---
