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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing projects, workspaces, and folders via Octopus.do.
  name: Octopus API
  slug: octopus-api
- baseURL: https://openapi.octopus.do
  baseurl_source: declared
  description: 'Octopus.do API as documented publicly: 69 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Octopus.do API
  slug: octopus-do-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/octopus-do/capabilities/octopus-do-capability-edges.yml
  title: Octopus.do Business Capability Map
  type: CapabilityMap
  url: capabilities/octopus-do-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/octopus-do/plans/octopus-do-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octopus-do-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/octopus-do/rules/octopus-do-rules.yml
  title: ''
  type: Spectral
  url: rules/octopus-do-rules.yml
- group: design
  href: https://artifacts.apis.io/octopus-do/json-ld/octopus-do-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/octopus-do-context.jsonld
- group: design
  href: https://artifacts.apis.io/octopus-do/vocabulary/octopus-do-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octopus-do-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/octopus-do/data-model/octopus-do-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octopus-do-data-model.yml
- group: operate
  href: https://artifacts.apis.io/octopus-do/changelog/octopus-do-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/octopus-do-changelog.yml
- group: design
  href: https://artifacts.apis.io/octopus-do/conventions/octopus-do-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/octopus-do-conventions.yml
- group: design
  href: https://artifacts.apis.io/octopus-do/conventions/octopus-do-conventions.yml
  title: ''
  type: Conventions
  url: conventions/octopus-do-conventions.yml
- group: design
  href: https://artifacts.apis.io/octopus-do/conformance/octopus-do-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octopus-do-conformance.yml
- group: agent
  href: https://artifacts.apis.io/octopus-do/well-known/octopus-do-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octopus-do-well-known.yml
- group: other
  href: https://artifacts.apis.io/octopus-do/hosts/octopus-do-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octopus-do-hosts.yml
- group: other
  href: https://artifacts.apis.io/octopus-do/vendors/octopus-do-vendors.yml
  title: ''
  type: Vendors
  url: vendors/octopus-do-vendors.yml
- group: auth
  href: https://artifacts.apis.io/octopus-do/security/octopus-do-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octopus-do-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octopus.do/
- group: docs
  title: ''
  type: Documentation
  url: https://octopus.do/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://octopus.do/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://octopus.do/docs/api#getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://octopus.do/sitemap/pricing
- group: company
  title: ''
  type: Blog
  url: https://octopus.do/sitemap/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octopus.do/sitemap/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octopus.do/sitemap/privacy
- group: operate
  title: ''
  type: Support
  url: https://octopus.do/sitemap/support
coverage:
  checked: '2026-11-19'
  detail: The API reference pages return HTML shells without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://octopus.do/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Octopus.do provides a visual sitemap and website planning tool that helps users map, organize, and publish website architecture. The platform offers AI‑generated content suggestions, a fast visual builder, and integrations for teams to collaborate on site structure. It includes features such as sitemap generation, content planning, sharing, and publishing, targeting personal sites, corporate websites, portfolios, and landing pages. The service is accessible via a web app and a public REST API for programmatic management of projects, workspaces, and folders.
image: https://octopus.do/static/og-image-03.png
json_schemas:
- name: PostV1ProjectsUuidArrowsCreateRequest
  property_count: 6
  slug: octopus-do-post-v1-projects-uuid-arrows-create-request
- name: PostV1ProjectsUuidSectionsCreateRequest
  property_count: 6
  slug: octopus-do-post-v1-projects-uuid-sections-create-request
- name: PostV1ProjectsUuidSettingsUpdateRequest
  property_count: 9
  slug: octopus-do-post-v1-projects-uuid-settings-update-request
- name: PostV1ProjectsUuidStickyNotesCreateRequest
  property_count: 12
  slug: octopus-do-post-v1-projects-uuid-sticky-notes-create-request
- name: PostV1ProjectsUuidStickyNotesUpdateRequest
  property_count: 10
  slug: octopus-do-post-v1-projects-uuid-sticky-notes-update-request
- name: PostV1ProjectsUuidSymbolsCreateRequest
  property_count: 6
  slug: octopus-do-post-v1-projects-uuid-symbols-create-request
jsonld:
- class_count: 59
  name: Octopus Do Context
  property_count: 64
  slug: octopus-do-context
layout: provider
modified: '2026-11-19'
name: Octopus.do
nav: Providers
network: true
overview: 'Octopus.do is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Visual Sitemap, Website Planning, and AI Tools.


  The Octopus.do catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Octopus.do''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Octopus.do Plans Pricing
  plan_count: 3
  slug: octopus-do-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Octopus.do API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 6
  slug: octopus-do-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 35.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Octopus.do Domain Security
  slug: octopus-do-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: octopus-do
tags:
- Company
- Visual Sitemap
- Website Planning
- AI Tools
website: https://octopus.do/
---
