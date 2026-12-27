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
- description: API for Windframe visual builder
  name: Windframe API
  slug: windframe-api
- description: Windframe API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Windframe API
  slug: windframe-dev-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/windframe-dev/capabilities/windframe-dev-capability-edges.yml
  title: Windframe Business Capability Map
  type: CapabilityMap
  url: capabilities/windframe-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/windframe-dev/plans/windframe-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/windframe-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/windframe-dev/rules/windframe-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/windframe-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/windframe-dev/json-ld/windframe-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/windframe-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/windframe-dev/vocabulary/windframe-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/windframe-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/windframe-dev/data-model/windframe-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/windframe-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/windframe-dev/conformance/windframe-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/windframe-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/windframe-dev/llms/windframe-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/windframe-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/windframe-dev/hosts/windframe-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/windframe-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/windframe-dev/vendors/windframe-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/windframe-dev-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://windframe.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://windframe.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://windframe.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://windframe.dev/docs
- group: auth
  href: https://artifacts.apis.io/windframe-dev/security/windframe-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/windframe-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://windframe.dev/
coverage:
  checked: '2026-11-29'
  detail: Documentation page provides HTML only with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://windframe.dev/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Windframe provides an AI‑powered visual builder for Tailwind CSS, enabling developers to create responsive web interfaces quickly using templates, AI‑generated designs, and a drag‑and‑drop editor. The platform offers features such as block templates, style imports, pricing plans, and a documentation portal, targeting front‑end engineers and designers seeking rapid UI development.
image: https://devwares-pull-zone.b-cdn.net/windframe-poster-image-1jj.png
json_schemas:
- name: GetExportsResponse
  property_count: 1
  slug: windframe-dev-get-exports-response
- name: GetProjectsResponse
  property_count: 1
  slug: windframe-dev-get-projects-response
- name: GetTemplatesResponse
  property_count: 1
  slug: windframe-dev-get-templates-response
- name: GetUiLibrariesResponse
  property_count: 1
  slug: windframe-dev-get-ui-libraries-response
- name: PostLoginResponse
  property_count: 2
  slug: windframe-dev-post-login-response
- name: PostTokenRequest
  property_count: 1
  slug: windframe-dev-post-token-request
jsonld:
- class_count: 8
  name: Windframe Dev Context
  property_count: 7
  slug: windframe-dev-context
layout: provider
modified: '2026-11-28'
name: Windframe
nav: Providers
network: true
overview: 'Windframe is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Visual Builder, Tailwind CSS, Frontend, and Developer Tools.


  The Windframe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Windframe''s developer surface includes pricing, changelog, engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: Windframe Plans Pricing
  plan_count: 7
  slug: windframe-dev-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Windframe API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: windframe-dev-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 26.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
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
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Windframe Domain Security
  slug: windframe-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: windframe-dev
tags:
- Artificial Intelligence
- Visual Builder
- Tailwind CSS
- Frontend
- Developer Tools
website: https://windframe.dev/
---
