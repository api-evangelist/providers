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
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Nogogo API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nogogo API
  slug: nogogo-fr-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/nogogo-fr/capabilities/nogogo-fr-capability-edges.yml
  title: Nogogo Business Capability Map
  type: CapabilityMap
  url: capabilities/nogogo-fr-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nogogo-fr/vendors/nogogo-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nogogo-fr-vendors.yml
- group: design
  href: https://artifacts.apis.io/nogogo-fr/rules/nogogo-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/nogogo-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/nogogo-fr/json-ld/nogogo-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nogogo-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/nogogo-fr/vocabulary/nogogo-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nogogo-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nogogo-fr/data-model/nogogo-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nogogo-fr-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nogogo-fr/authentication/nogogo-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nogogo-fr-authentication.yml
- group: design
  href: https://artifacts.apis.io/nogogo-fr/conformance/nogogo-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nogogo-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nogogo-fr/llms/nogogo-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nogogo-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/nogogo-fr/well-known/nogogo-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nogogo-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/nogogo-fr/hosts/nogogo-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nogogo-fr-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nogogo.fr/llms.txt
- group: auth
  href: https://artifacts.apis.io/nogogo-fr/security/nogogo-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nogogo-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nogogo.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://nogogo.fr/api/documentation
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nogogo.fr/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nogogo.fr/politique-confidentialite
created: '2026-11-19'
description: Nogogo is a French platform that consolidates public data about companies to provide a structured reliability and risk score. It aggregates information from sources such as SIRENE, BODACC, INPI and other public registries, producing indicators like risk index (IRN) and weak signal index (ISF) to help professionals evaluate businesses before partnerships or integrations.
json_schemas:
- name: GetApiV1BarometerLatestResponse
  property_count: 4
  slug: nogogo-fr-get-api-v1-barometer-latest-response
- name: GetCompaniesSirenResponse
  property_count: 20
  slug: nogogo-fr-get-companies-siren-response
- name: PostCompaniesBulkRequest
  property_count: 1
  slug: nogogo-fr-post-companies-bulk-request
- name: PostCompaniesBulkResponse
  property_count: 2
  slug: nogogo-fr-post-companies-bulk-response
- name: PostHttpsCompaniesBulkRequest
  property_count: 1
  slug: nogogo-fr-post-https-companies-bulk-request
- name: PostHttpsCompaniesBulkResponse
  property_count: 3
  slug: nogogo-fr-post-https-companies-bulk-response
jsonld:
- class_count: 6
  name: Nogogo Fr Context
  property_count: 27
  slug: nogogo-fr-context
layout: provider
modified: '2026-11-19'
name: Nogogo
nav: Providers
network: true
overview: 'Nogogo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include French, Data, Risk Management, Analytics, and Platform.


  The Nogogo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nogogo''s developer surface includes authentication, API reference, documentation, and 14 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Nogogo API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 3
  slug: nogogo-fr-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.62
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 24.4
    discoverability: 71.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
- kind: authentication
  name: Nogogo Authentication
  slug: nogogo-fr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nogogo Domain Security
  slug: nogogo-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nogogo-fr
tags:
- French
- Data
- Risk Management
- Analytics
- Platform
website: https://nogogo.fr/
---
