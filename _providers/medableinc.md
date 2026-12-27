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
    operation_distinctiveness: na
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Medable API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Medable API
  slug: medableinc-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/medableinc/rules/medableinc-rules.yml
  title: ''
  type: Spectral
  url: rules/medableinc-rules.yml
- group: design
  href: https://artifacts.apis.io/medableinc/json-ld/medableinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medableinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/medableinc/vocabulary/medableinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medableinc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/medableinc/data-model/medableinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medableinc-data-model.yml
- group: auth
  href: https://artifacts.apis.io/medableinc/authentication/medableinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medableinc-authentication.yml
- group: design
  href: https://artifacts.apis.io/medableinc/conformance/medableinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medableinc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/medableinc/llms/medableinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medableinc-llms.txt
- group: agent
  href: https://artifacts.apis.io/medableinc/well-known/medableinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medableinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/medableinc/hosts/medableinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medableinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/medableinc/vendors/medableinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medableinc-vendors.yml
- group: build
  href: https://artifacts.apis.io/medableinc/packages/medableinc-packages.yml
  title: ''
  type: SDKs
  url: packages/medableinc-packages.yml
- group: build
  href: https://artifacts.apis.io/medableinc/packages/medableinc-packages.yml
  title: ''
  type: Packages
  url: packages/medableinc-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medable.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.medable.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.medable.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medable.com/legal/privacy-center
- group: company
  title: ''
  type: Newsroom
  url: https://www.medable.com/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.medable.com/tags/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.medable.com/releases/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.medable.com/getting-started/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.medable.com/
- group: auth
  href: https://artifacts.apis.io/medableinc/security/medableinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medableinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medable.com
created: '2026-12-15'
description: Medable provides a decentralized clinical trial platform leveraging agentic AI, eCOA, and digital tools to accelerate study start-up, improve data quality, and enhance participant engagement across the drug development lifecycle.
image: https://cdn.prod.website-files.com/63da4ae4359b4b2bffd2a3b6/64677a1c8fad4c624f57af3c_medable-open-graph-image.png
json_schemas:
- name: GetObjects5951719D514Ef101000216CfResponse
  property_count: 21
  slug: medableinc-get-objects5951719-d514-ef101000216-cf-response
- name: GetPatientfilesResponse
  property_count: 8
  slug: medableinc-get-patientfiles-response
- name: PostCAssessmentsResponse
  property_count: 11
  slug: medableinc-post-cassessments-response
- name: PostObjectDbBulkRequest
  property_count: 7
  slug: medableinc-post-object-db-bulk-request
- name: PostObjectDbCountRequest
  property_count: 6
  slug: medableinc-post-object-db-count-request
- name: PostObjectDbCursorRequest
  property_count: 15
  slug: medableinc-post-object-db-cursor-request
jsonld:
- class_count: 28
  name: Medableinc Context
  property_count: 70
  slug: medableinc-context
layout: provider
modified: '2026-12-15'
name: Medable
nav: Providers
network: true
overview: 'Medable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Trials, eCOA, Decentralized Clinical Trials, Pharma, and Biotechnology.


  The Medable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Medable''s developer surface includes authentication, support, changelog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Medable API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 1
  slug: medableinc-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 12.1
      score: 16.4
      weight: 0.15
    base: 32.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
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
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Medable Authentication
  slug: medableinc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Medable Domain Security
  slug: medableinc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: medableinc
tags:
- Clinical Trials
- eCOA
- Decentralized Clinical Trials
- Pharma
- Biotechnology
- CRO
website: https://www.medable.com
---
