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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Construction scheduling API documented at Outbuild developer docs.
  name: Outbuild API
  slug: outbuild-api-2
- baseURL: https://datahub.outbuild.com
  baseurl_source: declared
  description: Outbuild API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Outbuild API
  slug: outbuild-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/outbuild/plans/outbuild-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outbuild-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/outbuild/rules/outbuild-rules.yml
  title: ''
  type: Spectral
  url: rules/outbuild-rules.yml
- group: design
  href: https://artifacts.apis.io/outbuild/json-ld/outbuild-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outbuild-context.jsonld
- group: design
  href: https://artifacts.apis.io/outbuild/vocabulary/outbuild-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outbuild-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/outbuild/data-model/outbuild-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outbuild-data-model.yml
- group: design
  href: https://artifacts.apis.io/outbuild/conformance/outbuild-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outbuild-conformance.yml
- group: other
  href: https://artifacts.apis.io/outbuild/hosts/outbuild-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outbuild-hosts.yml
- group: other
  href: https://artifacts.apis.io/outbuild/vendors/outbuild-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outbuild-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outbuild.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outbuild.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.outbuild.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.outbuild.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.outbuild.com/
- group: auth
  href: https://artifacts.apis.io/outbuild/security/outbuild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outbuild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.outbuild.com/
coverage:
  checked: '2026-12-18'
  detail: Docs are served as JavaScript-rendered pages with no machine‑readable OpenAPI spec discovered despite probing common spec URLs.
  evidence:
  - status: 401
    url: https://api.outbuild.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Outbuild provides construction scheduling intelligence software that helps project teams coordinate, track, and optimize schedules across the building lifecycle. Their platform offers AI‑driven insights, field tracking, change management, and integration with tools like Autodesk, Procore, and Trimble, enabling better collaboration and on‑time project delivery.
image: https://cdn.prod.website-files.com/647776bde2faeeb44fb5ec67/6494b400483351e468948c16_Frame%2055.webp
json_schemas:
- name: PostProjectsRequest
  property_count: 3
  slug: outbuild-post-projects-request
- name: PostTagsProjectProjectidRequest
  property_count: 2
  slug: outbuild-post-tags-project-projectid-request
jsonld:
- class_count: 2
  name: Outbuild Context
  property_count: 4
  slug: outbuild-context
layout: provider
modified: '2026-12-18'
name: Outbuild
nav: Providers
network: true
overview: 'Outbuild is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Scheduling, Artificial Intelligence, Project Management, and Software.


  The Outbuild catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Outbuild''s developer surface includes pricing, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: Outbuild Plans Pricing
  plan_count: 2
  slug: outbuild-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Outbuild API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: outbuild-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 24.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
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
  name: Outbuild Domain Security
  slug: outbuild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: outbuild
tags:
- Construction
- Scheduling
- Artificial Intelligence
- Project Management
- Software
website: https://www.outbuild.com/
---
