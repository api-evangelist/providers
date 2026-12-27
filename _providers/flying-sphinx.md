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
- description: HTTP API for managing Sphinx indexes on Flying Sphinx. Provides asynchronous actions via a WebSocket and JSON responses.
  name: Flying Sphinx API
  slug: flying-sphinx-api-2
- baseURL: https://flying-sphinx.com
  baseurl_source: declared
  description: 'Flying Sphinx API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Flying Sphinx API
  slug: flying-sphinx-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/flying-sphinx/rules/flying-sphinx-rules.yml
  title: ''
  type: Spectral
  url: rules/flying-sphinx-rules.yml
- group: design
  href: https://artifacts.apis.io/flying-sphinx/json-ld/flying-sphinx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flying-sphinx-context.jsonld
- group: design
  href: https://artifacts.apis.io/flying-sphinx/vocabulary/flying-sphinx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flying-sphinx-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flying-sphinx/data-model/flying-sphinx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flying-sphinx-data-model.yml
- group: design
  href: https://artifacts.apis.io/flying-sphinx/conformance/flying-sphinx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flying-sphinx-conformance.yml
- group: other
  href: https://artifacts.apis.io/flying-sphinx/hosts/flying-sphinx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flying-sphinx-hosts.yml
- group: other
  href: https://artifacts.apis.io/flying-sphinx/vendors/flying-sphinx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flying-sphinx-vendors.yml
- group: build
  href: https://artifacts.apis.io/flying-sphinx/packages/flying-sphinx-packages.yml
  title: ''
  type: SDKs
  url: packages/flying-sphinx-packages.yml
- group: build
  href: https://artifacts.apis.io/flying-sphinx/packages/flying-sphinx-packages.yml
  title: ''
  type: Packages
  url: packages/flying-sphinx-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/mperham/sidekiq/wiki/Getting-Started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flying-sphinx
- group: auth
  href: https://artifacts.apis.io/flying-sphinx/security/flying-sphinx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flying-sphinx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flying-sphinx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://info.flying-sphinx.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://info.flying-sphinx.com/api
- group: operate
  title: ''
  type: Support
  url: http://support.flying-sphinx.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flying-sphinx.com
- group: company
  title: ''
  type: About
  url: https://info.flying-sphinx.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.flying-sphinx.com/privacy
coverage:
  checked: '2026-11-16'
  detail: The provider's API documentation page https://info.flying-sphinx.com/api does not expose an OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://info.flying-sphinx.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Flying Sphinx is a Heroku add‑on that provides full‑text search powered by Thinking Sphinx. It lets developers integrate Sphinx search into their Heroku apps without managing servers. The service offers documentation, support, pricing plans, and a status page, and is maintained by Pat Allan.
json_schemas:
- name: GetApiMyAppIndicesIdResponse
  property_count: 2
  slug: flying-sphinx-get-api-my-app-indices-id-response
- name: GetApiMyAppResponse
  property_count: 4
  slug: flying-sphinx-get-api-my-app-response
- name: GetApiMyV5PresignatureResponse
  property_count: 4
  slug: flying-sphinx-get-api-my-v5-presignature-response
- name: PostApiMyAppAddFileRequest
  property_count: 3
  slug: flying-sphinx-post-api-my-app-add-file-request
- name: PostApiMyV5PerformRequest
  property_count: 6
  slug: flying-sphinx-post-api-my-v5-perform-request
- name: PutApiMyAppRequest
  property_count: 2
  slug: flying-sphinx-put-api-my-app-request
jsonld:
- class_count: 14
  name: Flying Sphinx Context
  property_count: 20
  slug: flying-sphinx-context
layout: provider
modified: '2026-11-16'
name: Flying Sphinx
nav: Providers
network: true
overview: 'Flying Sphinx is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Search, Heroku, Addon, Sphinx, and Ruby.


  The Flying Sphinx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flying Sphinx''s developer surface includes getting-started guide, documentation, API reference, support, and 15 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Flying Sphinx API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: flying-sphinx-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 29.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flying-sphinx/flying-sphinx-2026-12-08T210226.png
security:
- kind: domain-security
  name: Flying Sphinx Domain Security
  slug: flying-sphinx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flying-sphinx
tags:
- Search
- Heroku
- Addon
- Sphinx
- Ruby
website: https://flying-sphinx.com/
---
