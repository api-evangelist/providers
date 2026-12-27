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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Patrons API from Koha — 2 operation(s) for patrons.
  name: Koha Patrons API
  slug: koha-patrons-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/koha/rules/koha-rules.yml
  title: ''
  type: Spectral
  url: rules/koha-rules.yml
- group: design
  href: https://artifacts.apis.io/koha/json-ld/koha-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/koha-context.jsonld
- group: design
  href: https://artifacts.apis.io/koha/vocabulary/koha-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/koha-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/koha/data-model/koha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koha-data-model.yml
- group: design
  href: https://artifacts.apis.io/koha/conformance/koha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koha-conformance.yml
- group: auth
  href: https://artifacts.apis.io/koha/well-known/koha-git-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koha-git-security.txt
- group: agent
  href: https://artifacts.apis.io/koha/well-known/koha-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koha-well-known.yml
- group: other
  href: https://artifacts.apis.io/koha/hosts/koha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koha-hosts.yml
- group: build
  href: https://artifacts.apis.io/koha/packages/koha-packages.yml
  title: ''
  type: SDKs
  url: packages/koha-packages.yml
- group: build
  href: https://artifacts.apis.io/koha/packages/koha-packages.yml
  title: ''
  type: Packages
  url: packages/koha-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Koha-Community
- group: auth
  href: https://artifacts.apis.io/koha/security/koha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koha-community.org
- group: docs
  title: ''
  type: Documentation
  url: https://koha-community.org/documentation/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://koha-community.org/get-involved/for-developers/
- group: operate
  title: ''
  type: Support
  url: https://koha-community.org/get-involved/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://koha-community.org
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Koha is an open-source integrated library system (ILS) used worldwide by libraries to manage cataloging, circulation, acquisitions, and public access. The Koha community provides extensive documentation, support, and development resources, making it a robust platform for library automation and digital services.
json_schemas:
- name: GetApiV1PatronsResponse
  property_count: 11
  slug: koha-get-api-v1-patrons-response
- name: GetApiV1PatronsResponse2
  property_count: 45
  slug: koha-get-api-v1-patrons-response2
jsonld:
- class_count: 2
  name: Koha Context
  property_count: 53
  slug: koha-context
layout: provider
modified: '2026-10-14'
name: Koha
nav: Providers
network: true
overview: 'Koha is listed with 1 API on the [APIs.io](https://apis.io/) network: Patrons API. Tagged areas include Library, Open Source, ILS, Community, and Software.


  The Koha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Koha''s developer surface includes documentation, support, and 14 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Koha API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: koha-rules
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 18.4
      score: 16.9
      weight: 0.15
    base: 18.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.18
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 18.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/koha/koha-2026-11-03T134501.png
security:
- kind: domain-security
  name: Koha Domain Security
  slug: koha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koha
tags:
- Library
- Open Source
- ILS
- Community
- Software
website: https://koha-community.org
---
