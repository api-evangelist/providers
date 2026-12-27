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
- baseURL: https://ciphero.ai
  baseurl_source: declared
  description: Ciphero API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Ciphero API
  slug: ciphero-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/ciphero/rules/ciphero-rules.yml
  title: ''
  type: Spectral
  url: rules/ciphero-rules.yml
- group: design
  href: https://artifacts.apis.io/ciphero/json-ld/ciphero-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ciphero-context.jsonld
- group: design
  href: https://artifacts.apis.io/ciphero/vocabulary/ciphero-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ciphero-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ciphero/data-model/ciphero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ciphero-data-model.yml
- group: design
  href: https://artifacts.apis.io/ciphero/conformance/ciphero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ciphero-conformance.yml
- group: other
  href: https://artifacts.apis.io/ciphero/hosts/ciphero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ciphero-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ciphero.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ciphero.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://ciphero.ai/blog
- group: auth
  href: https://artifacts.apis.io/ciphero/security/ciphero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciphero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ciphero.ai
created: '2026-12-14'
description: Ciphero is the Verification Layer for enterprise AI, providing AI agent security (Orpheus), AI red teaming (Achilles), and AI supply‑chain security (Cassandra). It verifies AI actions before execution, records outcomes, and offers a platform for protecting enterprise AI deployments.
image: https://ciphero.ai/assets/logo_ciphero_2-74a2c77a.png
json_schemas:
- name: GetCassandraApiV1CheckNpmLodash41721Response
  property_count: 1
  slug: ciphero-get-cassandra-api-v1-check-npm-lodash41721-response
- name: PostCassandraApiV1ChecksRequest
  property_count: 1
  slug: ciphero-post-cassandra-api-v1-checks-request
- name: PostCassandraApiV1ChecksResponse
  property_count: 1
  slug: ciphero-post-cassandra-api-v1-checks-response
jsonld:
- class_count: 3
  name: Ciphero Context
  property_count: 2
  slug: ciphero-context
layout: provider
modified: '2026-12-14'
name: Ciphero
nav: Providers
network: true
overview: 'Ciphero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Enterprise, Platform, and Verification.


  The Ciphero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ciphero''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Ciphero API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: ciphero-rules
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 19.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ciphero Domain Security
  slug: ciphero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ciphero
tags:
- Artificial Intelligence
- Security
- Enterprise
- Platform
- Verification
website: https://ciphero.ai
---
