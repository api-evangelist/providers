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
api_count: 1
apis:
- description: 'HomeNet (Cox Automotive) API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: HomeNet (Cox Automotive) API
  slug: homenet-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/homenet/vendors/homenet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homenet-vendors.yml
- group: design
  href: https://artifacts.apis.io/homenet/rules/homenet-rules.yml
  title: ''
  type: Spectral
  url: rules/homenet-rules.yml
- group: design
  href: https://artifacts.apis.io/homenet/json-ld/homenet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/homenet-context.jsonld
- group: design
  href: https://artifacts.apis.io/homenet/vocabulary/homenet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/homenet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/homenet/data-model/homenet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homenet-data-model.yml
- group: design
  href: https://artifacts.apis.io/homenet/conformance/homenet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homenet-conformance.yml
- group: other
  href: https://artifacts.apis.io/homenet/hosts/homenet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homenet-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://www.homenetauto.com/privacy-statement.asp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.homenetauto.com/
- group: auth
  href: https://artifacts.apis.io/homenet/security/homenet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homenet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homenetauto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.homenetauto.com/learning-center/
- group: operate
  title: ''
  type: Support
  url: https://www.homenetauto.com/support/
created: '2026-11-16'
description: HomeNet, a division of Cox Automotive, provides digital merchandising platforms that enable automotive dealers to showcase inventory online, engage shoppers, and drive sales. Their solutions integrate dealership data with consumer-facing experiences, offering tools for online visibility, inventory management, and customer interaction across web and mobile channels. The company serves automotive retailers and manufacturers, focusing on improving the digital buying journey and supporting dealer success in a competitive market.
json_schemas:
- name: PostDeleteRequest
  property_count: 6
  slug: homenet-post-delete-request
- name: PostDeleteResponse
  property_count: 1
  slug: homenet-post-delete-response
- name: PostUpsertRequest
  property_count: 6
  slug: homenet-post-upsert-request
- name: PostUpsertResponse
  property_count: 1
  slug: homenet-post-upsert-response
jsonld:
- class_count: 4
  name: Homenet Context
  property_count: 4
  slug: homenet-context
layout: provider
modified: '2026-11-16'
name: HomeNet (Cox Automotive)
nav: Providers
network: true
overview: 'HomeNet (Cox Automotive) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Digital Merchandising, Dealer Solutions, and Cox Automotive.


  The HomeNet (Cox Automotive) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HomeNet (Cox Automotive)''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: HomeNet (Cox Automotive) API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: homenet-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 18.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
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
screenshot: https://apis.io/screenshots/homenet/homenet-2026-12-08T214907.png
security:
- kind: domain-security
  name: HomeNet (Cox Automotive) Domain Security
  slug: homenet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: homenet
tags:
- Company
- Automotive
- Digital Merchandising
- Dealer Solutions
- Cox Automotive
website: https://homenetauto.com/
---
