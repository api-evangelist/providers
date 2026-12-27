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
    pagination_ratio: false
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
  score: 31.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fluid Topics API provides programmatic access to content, search, and analytics features as documented in the API Reference Guide.
  name: Fluid Topics API
  slug: fluid-topics-api
- baseURL: https://docs.fluidtopics.com
  baseurl_source: declared
  description: Fluid Topics API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Fluid Topics API
  slug: fluidtopics-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/fluidtopics/rules/fluidtopics-rules.yml
  title: ''
  type: Spectral
  url: rules/fluidtopics-rules.yml
- group: design
  href: https://artifacts.apis.io/fluidtopics/json-ld/fluidtopics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluidtopics-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluidtopics/vocabulary/fluidtopics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluidtopics-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fluidtopics/data-model/fluidtopics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluidtopics-data-model.yml
- group: design
  href: https://artifacts.apis.io/fluidtopics/conformance/fluidtopics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluidtopics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluidtopics/llms/fluidtopics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluidtopics-llms.txt
- group: agent
  href: https://artifacts.apis.io/fluidtopics/well-known/fluidtopics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluidtopics-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluidtopics/hosts/fluidtopics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluidtopics-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluidtopics/vendors/fluidtopics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluidtopics-vendors.yml
- group: build
  href: https://artifacts.apis.io/fluidtopics/packages/fluidtopics-packages.yml
  title: ''
  type: SDKs
  url: packages/fluidtopics-packages.yml
- group: build
  href: https://artifacts.apis.io/fluidtopics/packages/fluidtopics-packages.yml
  title: ''
  type: Packages
  url: packages/fluidtopics-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fluidtopics.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/fluidtopics/security/fluidtopics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluidtopics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fluidtopics.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluidtopics.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fluidtopics.com/r/Fluid-Topics-API-Reference-Guide
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.fluidtopics.com/portal/en/home
- group: company
  title: ''
  type: Blog
  url: https://www.fluidtopics.com/blog
coverage:
  checked: '2026-12-02'
  detail: API reference pages are HTML without a downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.fluidtopics.com/r/Fluid-Topics-API-Reference-Guide
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fluid Topics provides a Product Knowledge Platform that leverages AI to deliver tailored content experiences across organizations. It offers capabilities such as AI Search, Content Delivery, Generative AI, and analytics to help technical writers, product teams, and support staff create and manage documentation efficiently.
image: https://www.fluidtopics.com/wp-content/uploads/Fluid-Topics-Website-HomePage-Image-e1759477494473.png
json_schemas:
- name: GetApiKhubMapsMapidRatingResponse
  property_count: 13
  slug: fluidtopics-get-api-khub-maps-mapid-rating-response
- name: GetApiKhubMapsMapidResponse
  property_count: 21
  slug: fluidtopics-get-api-khub-maps-mapid-response
- name: GetApiKhubMapsMapidTocResponse
  property_count: 6
  slug: fluidtopics-get-api-khub-maps-mapid-toc-response
- name: GetApiKhubMapsMapidTopicsContentidResponse
  property_count: 7
  slug: fluidtopics-get-api-khub-maps-mapid-topics-contentid-response
- name: GetApiKhubMapsMapidTopicsResponse
  property_count: 9
  slug: fluidtopics-get-api-khub-maps-mapid-topics-response
- name: GetApiKhubMapsResponse
  property_count: 4
  slug: fluidtopics-get-api-khub-maps-response
jsonld:
- class_count: 14
  name: Fluidtopics Context
  property_count: 52
  slug: fluidtopics-context
layout: provider
modified: '2026-12-01'
name: Fluid Topics
nav: Providers
network: true
overview: 'Fluid Topics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Product Knowledge, Artificial Intelligence, Documentation Portal, Chatbots, and In‑Product Help.


  The Fluid Topics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fluid Topics'' developer surface includes documentation, API reference, support, engineering blog, and 14 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Fluid Topics API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: fluidtopics-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 17.9
      score: 12.6
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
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
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluidtopics/fluidtopics-2026-12-08T210127.png
security:
- kind: domain-security
  name: Fluid Topics Domain Security
  slug: fluidtopics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fluidtopics
tags:
- Product Knowledge
- Artificial Intelligence
- Documentation Portal
- Chatbots
- In‑Product Help
- Help Desk
- Content Delivery
- Analytics
website: https://www.fluidtopics.com
---
