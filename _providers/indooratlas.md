---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic venue management and positioning APIs as documented in the developer portal.
  name: IndoorAtlas API
  slug: indooratlas-api-2
- baseURL: https://positioning-api.indooratlas.com
  baseurl_source: declared
  description: IndoorAtlas API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: IndoorAtlas API
  slug: indooratlas-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/indooratlas/capabilities/indooratlas-capability-edges.yml
  title: IndoorAtlas Business Capability Map
  type: CapabilityMap
  url: capabilities/indooratlas-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/indooratlas/plans/indooratlas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indooratlas-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/indooratlas/rules/indooratlas-rules.yml
  title: ''
  type: Spectral
  url: rules/indooratlas-rules.yml
- group: design
  href: https://artifacts.apis.io/indooratlas/json-ld/indooratlas-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indooratlas-context.jsonld
- group: design
  href: https://artifacts.apis.io/indooratlas/vocabulary/indooratlas-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indooratlas-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/indooratlas/data-model/indooratlas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indooratlas-data-model.yml
- group: operate
  href: https://artifacts.apis.io/indooratlas/changelog/indooratlas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/indooratlas-changelog.yml
- group: design
  href: https://artifacts.apis.io/indooratlas/conformance/indooratlas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indooratlas-conformance.yml
- group: other
  href: https://artifacts.apis.io/indooratlas/hosts/indooratlas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indooratlas-hosts.yml
- group: other
  href: https://artifacts.apis.io/indooratlas/vendors/indooratlas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indooratlas-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.indooratlas.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.indooratlas.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.indooratlas.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.indooratlas.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indooratlas
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.indooratlas.com/technical/release-notes/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.indooratlas.com/apidocs/
- group: auth
  href: https://artifacts.apis.io/indooratlas/security/indooratlas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indooratlas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.indooratlas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.indooratlas.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.indooratlas.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.indooratlas.com/get-started/
- group: operate
  title: ''
  type: Support
  url: https://support.indooratlas.com/
- group: company
  title: ''
  type: Blog
  url: https://www.indooratlas.com/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.indooratlas.com/pricing/
coverage:
  checked: '2026-12-04'
  detail: Documentation pages are HTML without published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.indooratlas.com/apidocs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: IndoorAtlas provides indoor positioning solutions through a sensor‑fusion SDK that enables turn‑by‑turn wayfinding, asset tracking, analytics, and augmented‑reality navigation inside buildings. It offers REST APIs and a Mapping API for programmatic venue management, supporting developers with documentation, code samples, and support resources. The platform serves enterprises across retail, healthcare, transportation, and events, delivering real‑time location data for phones and IoT devices.
image: https://www.indooratlas.com/wp-content/uploads/2026-11-24_hero_magnetic-field-floor-v2.jpg
json_schemas:
- name: GetFloorPlansFloorplanidResponse
  property_count: 1
  slug: indooratlas-get-floor-plans-floorplanid-response
- name: GetVenuesVenueidResponse
  property_count: 1
  slug: indooratlas-get-venues-venueid-response
- name: PostLocateRequest
  property_count: 1
  slug: indooratlas-post-locate-request
- name: PostLocateResponse
  property_count: 1
  slug: indooratlas-post-locate-response
jsonld:
- class_count: 4
  name: Indooratlas Context
  property_count: 1
  slug: indooratlas-context
layout: provider
modified: '2026-12-04'
name: IndoorAtlas
nav: Providers
network: true
overview: 'IndoorAtlas is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Indoor, Positioning, SDK, Mapping, and IoT.


  The IndoorAtlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IndoorAtlas'' developer surface includes changelog, API reference, documentation, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: IndoorAtlas Plans Pricing
  plan_count: 5
  slug: indooratlas-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: IndoorAtlas API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: indooratlas-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 37.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.77
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 44.2
    discoverability: 58.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indooratlas/indooratlas-2026-12-08T220415.png
security:
- kind: domain-security
  name: IndoorAtlas Domain Security
  slug: indooratlas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: indooratlas
tags:
- Indoor
- Positioning
- SDK
- Mapping
- IoT
website: https://www.indooratlas.com/
---
