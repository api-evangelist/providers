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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read and change a project's tasks, requests and questions from a script, a CI job or another app, with an API token. Every endpoint, with examples.
  name: Hamloy REST API
  slug: hamloy-rest-api
- description: 'Hamloy API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hamloy API
  slug: hamloy-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/hamloy-com/capabilities/hamloy-com-capability-edges.yml
  title: Hamloy Business Capability Map
  type: CapabilityMap
  url: capabilities/hamloy-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hamloy-com/plans/hamloy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hamloy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hamloy-com/rules/hamloy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hamloy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hamloy-com/json-ld/hamloy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hamloy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hamloy-com/vocabulary/hamloy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hamloy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hamloy-com/data-model/hamloy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hamloy-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hamloy-com/authentication/hamloy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hamloy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hamloy-com/errors/hamloy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hamloy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hamloy-com/conformance/hamloy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hamloy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hamloy-com/llms/hamloy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hamloy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hamloy-com/well-known/hamloy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hamloy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hamloy-com/hosts/hamloy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hamloy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hamloy-com/vendors/hamloy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hamloy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hamloy.com/terms
- group: auth
  title: ''
  type: Security
  url: https://hamloy.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hamloy.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hamloy.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://hamloy.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hamloy.com/use-cases/developers
- group: company
  title: ''
  type: Blog
  url: https://hamloy.com/blog
- group: auth
  href: https://artifacts.apis.io/hamloy-com/security/hamloy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hamloy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hamloy.com/
coverage:
  checked: '2026-11-11'
  detail: API documentation is served as Markdown but the spec is not machine‑readable, and no OpenAPI/AsyncAPI/GraphQL contract was found.
  evidence:
  - status: 200
    url: https://hamloy.com/docs/api.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Hamloy provides a platform to coordinate coding agents, offering a unified overview and shared planning for teams. It enables collaborative workflow management, real‑time status tracking, and centralized control of multiple AI‑driven coding assistants, enhancing productivity and team alignment across projects.
image: https://hamloy.com/og-image.png?v=e6031b30
json_schemas:
- name: GetApiV1ProjectsProjectItemsBK3F9Response
  property_count: 25
  slug: hamloy-com-get-api-v1-projects-project-items-bk3-f9-response
- name: GetProjectsIdItemsResponse
  property_count: 5
  slug: hamloy-com-get-projects-id-items-response
- name: PatchApiV1ProjectsProjectItemsBK3F9Request
  property_count: 3
  slug: hamloy-com-patch-api-v1-projects-project-items-bk3-f9-request
- name: PatchProjectsIdItemsKeyRequest
  property_count: 13
  slug: hamloy-com-patch-projects-id-items-key-request
- name: PostApiV1ProjectsProjectItemsRequest
  property_count: 6
  slug: hamloy-com-post-api-v1-projects-project-items-request
- name: PostProjectsIdItemsRequest
  property_count: 11
  slug: hamloy-com-post-projects-id-items-request
jsonld:
- class_count: 17
  name: Hamloy Com Context
  property_count: 27
  slug: hamloy-com-context
layout: provider
modified: '2026-11-10'
name: Hamloy
nav: Providers
network: true
overview: 'Hamloy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Hamloy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hamloy''s developer surface includes authentication, pricing, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Hamloy Plans Pricing
  plan_count: 3
  slug: hamloy-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Hamloy API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hamloy-com-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 33.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.72
  coverage:
    artifact_dirs: 24
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 34.7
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hamloy-com/hamloy-com-2026-12-08T213810.png
security:
- kind: authentication
  name: Hamloy Authentication
  slug: hamloy-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hamloy Domain Security
  slug: hamloy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hamloy-com
tags:
- Company
website: https://hamloy.com/
---
