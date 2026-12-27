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
- description: Qenta API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Qenta API
  slug: qenta-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/qenta/vendors/qenta-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qenta-vendors.yml
- group: design
  href: https://artifacts.apis.io/qenta/rules/qenta-rules.yml
  title: ''
  type: Spectral
  url: rules/qenta-rules.yml
- group: design
  href: https://artifacts.apis.io/qenta/json-ld/qenta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qenta-context.jsonld
- group: design
  href: https://artifacts.apis.io/qenta/vocabulary/qenta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qenta-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qenta/data-model/qenta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qenta-data-model.yml
- group: design
  href: https://artifacts.apis.io/qenta/conformance/qenta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qenta-conformance.yml
- group: other
  href: https://artifacts.apis.io/qenta/hosts/qenta-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qenta-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.qenta.com/
- group: auth
  href: https://artifacts.apis.io/qenta/security/qenta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qenta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qenta.com
created: '2026-12-20'
description: 'Qenta is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostOrgsOrgidRecipientsRequest
  property_count: 1
  slug: qenta-post-orgs-orgid-recipients-request
jsonld:
- class_count: 1
  name: Qenta Context
  property_count: 1
  slug: qenta-context
layout: provider
modified: '2026-12-20'
name: Qenta
nav: Providers
network: true
overview: 'Qenta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Qenta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qenta''s developer surface includes documentation and 9 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Qenta API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: qenta-rules
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.2
    catalog_earned_first_party: 0.0
    catalog_gap: 78.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 9.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qenta Domain Security
  slug: qenta-domain-security
  summary_line: DMARC
slug: qenta
tags:
- Company
website: https://qenta.com
---
