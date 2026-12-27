---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: 'OpenHIM API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: OpenHIM API
  slug: openhim-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/openhim/rules/openhim-rules.yml
  title: ''
  type: Spectral
  url: rules/openhim-rules.yml
- group: design
  href: https://artifacts.apis.io/openhim/json-ld/openhim-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openhim-context.jsonld
- group: design
  href: https://artifacts.apis.io/openhim/vocabulary/openhim-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openhim-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openhim/data-model/openhim-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openhim-data-model.yml
- group: auth
  href: https://artifacts.apis.io/openhim/authentication/openhim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openhim-authentication.yml
- group: design
  href: https://artifacts.apis.io/openhim/conformance/openhim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openhim-conformance.yml
- group: other
  href: https://artifacts.apis.io/openhim/hosts/openhim-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openhim-hosts.yml
- group: other
  href: https://artifacts.apis.io/openhim/vendors/openhim-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openhim-vendors.yml
- group: build
  href: https://artifacts.apis.io/openhim/packages/openhim-packages.yml
  title: ''
  type: SDKs
  url: packages/openhim-packages.yml
- group: build
  href: https://artifacts.apis.io/openhim/packages/openhim-packages.yml
  title: ''
  type: Packages
  url: packages/openhim-packages.yml
- group: auth
  href: https://artifacts.apis.io/openhim/security/openhim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openhim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openhim.org/
- group: docs
  title: ''
  type: Documentation
  url: https://openhim.org/docs/introduction/about
- group: docs
  title: ''
  type: APIReference
  url: https://openhim.org/docs/api/introduction/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://openhim.org/docs/getting-started/prerequisites
- group: operate
  title: ''
  type: Support
  url: https://openhim.org/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jembi/openhim-core-js
- group: operate
  title: ''
  type: Roadmap
  url: https://openhim.org/docs/introduction/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openhim.org/docs/introduction/privacy-disclaimer
coverage:
  checked: '2026-11-15'
  detail: The OpenHIM documentation provides HTML pages but no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://openhim.org/docs/api/introduction/welcome
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: OpenHIM is an open-source health integration middleware platform that enables secure, scalable, and interoperable exchange of health data between disparate health information systems. It provides a central hub for routing, transforming, and orchestrating messages, supporting multi‑server clusters, audit logging, and robust error handling. Built with Node.js and MongoDB, OpenHIM facilitates real‑time health data integration for hospitals, labs, and public health programs, fostering better health outcomes through seamless connectivity.
json_schemas:
- name: PostTestRequest
  property_count: 1
  slug: openhim-post-test-request
- name: PutClientsClientidResponse
  property_count: 7
  slug: openhim-put-clients-clientid-response
- name: PutUsersUseremailResponse
  property_count: 10
  slug: openhim-put-users-useremail-response
jsonld:
- class_count: 3
  name: Openhim Context
  property_count: 14
  slug: openhim-context
layout: provider
modified: '2026-11-15'
name: OpenHIM
nav: Providers
network: true
overview: 'OpenHIM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Integration, Middleware, and Open Source.


  The OpenHIM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenHIM''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 14 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: OpenHIM API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: openhim-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 12.1
      score: 11.2
      weight: 0.15
    base: 26.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 51.2
    discoverability: 44.6
    operational_transparency: 9.5
  previous_composite: 26.3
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenHIM Authentication
  slug: openhim-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: OpenHIM Domain Security
  slug: openhim-domain-security
  summary_line: TLSv1.3
slug: openhim
tags:
- Health
- Integration
- Middleware
- Open Source
website: https://openhim.org/
---
