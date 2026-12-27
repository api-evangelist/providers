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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: OctoPerf provides a REST API for managing load testing projects, virtual users, and results. Documentation is available at the Getting Started page.
  name: OctoPerf API
  slug: octoperf-api
- description: 'OctoPerf Overview API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: OctoPerf Overview API
  slug: administration-api
- description: 'OctoPerf core API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: OctoPerf core API
  slug: core-api
- description: 'OctoPerf Runtime API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: OctoPerf Runtime API
  slug: runtime-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/octoperf-com/capabilities/octoperf-com-capability-edges.yml
  title: OctoPerf Business Capability Map
  type: CapabilityMap
  url: capabilities/octoperf-com-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.octoperf.com/doc/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.octoperf.com/doc/privacy/
- group: design
  href: https://artifacts.apis.io/octoperf-com/rules/octoperf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/octoperf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/octoperf-com/json-ld/octoperf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/octoperf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/octoperf-com/vocabulary/octoperf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octoperf-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/octoperf-com/data-model/octoperf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octoperf-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/octoperf-com/conformance/octoperf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octoperf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/octoperf-com/llms/octoperf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octoperf-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/octoperf-com/well-known/octoperf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octoperf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/octoperf-com/hosts/octoperf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octoperf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/octoperf-com/vendors/octoperf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/octoperf-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.octoperf.com/doc/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.octoperf.com/doc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OctoPerf
- group: auth
  href: https://artifacts.apis.io/octoperf-com/security/octoperf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octoperf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octoperf.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.octoperf.com/doc/
- group: company
  title: ''
  type: Blog
  url: https://blog.octoperf.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://octoperf.com/pricing/saas-and-on-premise-load-testing/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI/GraphQL spec could be retrieved.
  evidence:
  - status: 200
    url: https://api.octoperf.com/doc/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OctoPerf is an enterprise‑grade performance and load testing platform offered as SaaS and on‑premise. It enables engineering teams to simulate realistic traffic, identify bottlenecks, and validate application scalability while reducing costs. With over 10 years in business, serving 1000+ customers across 32 countries, OctoPerf provides a user‑friendly interface for JMeter™ and k6 tests, AI‑enhanced load testing, and extensive integrations.
image: https://octoperf.com/img/octoperf-og.png
json_schemas:
- name: GetRuntimeScenariosSanityCheckScenarioidResponse
  property_count: 5
  slug: octoperf-com-get-runtime-scenarios-sanity-check-scenarioid-response
- name: PostAdminMaintenanceNameRunRequest
  property_count: 4
  slug: octoperf-com-post-admin-maintenance-name-run-request
- name: PostAuthConnectRegisterRequest
  property_count: 4
  slug: octoperf-com-post-auth-connect-register-request
- name: PostRequest
  property_count: 2
  slug: octoperf-com-post-request
jsonld:
- class_count: 4
  name: Octoperf Com Context
  property_count: 13
  slug: octoperf-com-context
layout: provider
modified: '2026-11-19'
name: OctoPerf
nav: Providers
network: true
overview: 'OctoPerf is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Overview API, core API, Runtime API, and 1 more. Tagged areas include Performance Testing, Software-as-a-Service, On-Premises, Load Testing, and JMeter.


  The OctoPerf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OctoPerf''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, and 15 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: OctoPerf API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: octoperf-com-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.69
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 23.3
    discoverability: 69.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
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
  name: OctoPerf Domain Security
  slug: octoperf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: octoperf-com
tags:
- Performance Testing
- Software-as-a-Service
- On-Premises
- Load Testing
- JMeter
- k6
website: https://octoperf.com/
---
