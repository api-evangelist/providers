---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.formdesigner.pro
  baseurl_source: declared
  description: 'FormDesigner API as documented publicly: 80 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FormDesigner API
  slug: formdesigner-pro-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/formdesigner-pro/plans/formdesigner-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formdesigner-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formdesigner-pro/rules/formdesigner-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/formdesigner-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/formdesigner-pro/json-ld/formdesigner-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formdesigner-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/formdesigner-pro/vocabulary/formdesigner-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formdesigner-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/formdesigner-pro/data-model/formdesigner-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formdesigner-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/formdesigner-pro/conformance/formdesigner-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formdesigner-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formdesigner-pro/well-known/formdesigner-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formdesigner-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/formdesigner-pro/hosts/formdesigner-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formdesigner-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/formdesigner-pro/vendors/formdesigner-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formdesigner-pro-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://formdesigner.pro/help
- group: company
  title: ''
  type: Newsroom
  url: https://formdesigner.pro/news
- group: other
  title: ''
  type: Leadership
  url: https://formdesigner.pro/solutions/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://formdesigner.pro/developers
- group: company
  title: ''
  type: Blog
  url: https://formdesigner.pro/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://formdesigner.pro/help/mcp/oauth-setup.html
- group: auth
  href: https://artifacts.apis.io/formdesigner-pro/security/formdesigner-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formdesigner-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formdesigner.pro/
coverage:
  checked: '2026-11-08'
  detail: The developer portal provides HTML docs but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://formdesigner.pro/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FormDesigner offers an online form builder that lets users create forms, quizzes, surveys, booking forms and calculators with drag‑and‑drop fields, conditional logic, payment steps and integrations. The service is designed for websites and can be used by teams or solo creators to publish forms via direct links, embedded pages or pop‑ups without writing code. It also provides a REST API and native Model Context Protocol for developers to manage forms programmatically.
image: https://st.formdesigner.pro/images/themes/new/og_en.jpg
json_schemas:
- name: GetV1FormsIdPagesPageidItemsResponse
  property_count: 28
  slug: formdesigner-pro-get-v1-forms-id-pages-pageid-items-response
- name: GetV1FormsIdResponse
  property_count: 40
  slug: formdesigner-pro-get-v1-forms-id-response
- name: PostV1FormsRequest
  property_count: 25
  slug: formdesigner-pro-post-v1-forms-request
- name: PutFormsIdRequest
  property_count: 26
  slug: formdesigner-pro-put-forms-id-request
- name: PutV1FormsIdPagesPageidItemsItemidRequest
  property_count: 17
  slug: formdesigner-pro-put-v1-forms-id-pages-pageid-items-itemid-request
- name: PutV1FormsIdRequest
  property_count: 26
  slug: formdesigner-pro-put-v1-forms-id-request
jsonld:
- class_count: 89
  name: Formdesigner Pro Context
  property_count: 142
  slug: formdesigner-pro-context
layout: provider
modified: '2026-11-08'
name: FormDesigner
nav: Providers
network: true
overview: 'FormDesigner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Form Builder, Online Forms, Quizzes, Calculators, and Payments.


  The FormDesigner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FormDesigner''s developer surface includes support, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: FormDesigner Plans Pricing
  plan_count: 8
  slug: formdesigner-pro-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: FormDesigner API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 4
  slug: formdesigner-pro-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    base: 27.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formdesigner-pro/formdesigner-pro-2026-12-08T210456.png
security:
- kind: domain-security
  name: FormDesigner Domain Security
  slug: formdesigner-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formdesigner-pro
tags:
- Form Builder
- Online Forms
- Quizzes
- Calculators
- Payments
- Integration
website: https://formdesigner.pro/
---
