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
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/honk-technologies/hosts/honk-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honk-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/honk-technologies/vendors/honk-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honk-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/honk-technologies/security/honk-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honk-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-03'
description: 'Honk Technologies is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: DeleteV3JobsAbcdefg1234IntermediateLocations2Response
  property_count: 4
  slug: honk-technologies-delete-v3-jobs-abcdefg1234-intermediate-locations2-response
- name: GetApiV3JobsJ1Gdadbpaty15A6SDocumentsResponse
  property_count: 6
  slug: honk-technologies-get-api-v3-jobs-j1-gdadbpaty15-a6-sdocuments-response
- name: PatchV3DestinationsFea23AefxResponse
  property_count: 10
  slug: honk-technologies-patch-v3-destinations-fea23-aefx-response
- name: PatchV3JobsAbcdefg1234IntermediateLocations3Response
  property_count: 4
  slug: honk-technologies-patch-v3-jobs-abcdefg1234-intermediate-locations3-response
- name: PostV3DestinationsResponse
  property_count: 10
  slug: honk-technologies-post-v3-destinations-response
- name: PostV3JobsAbcdefg1234IntermediateLocationsResponse
  property_count: 4
  slug: honk-technologies-post-v3-jobs-abcdefg1234-intermediate-locations-response
jsonld:
- class_count: 21
  name: Honk Technologies Context
  property_count: 36
  slug: honk-technologies-context
layout: provider
modified: '2026-12-03'
name: Honk Technologies
nav: Providers
network: true
overview: 'Honk Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Honk Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Honk Technologies API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: honk-technologies-rules
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.65
  coverage:
    artifact_dirs: 18
    catalog_earned: 30.5
    catalog_earned_first_party: 0.0
    catalog_gap: 84.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 19.4
    developer_ergonomics: 0.0
    discoverability: 26.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 8.6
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honk-technologies/honk-technologies-2026-12-08T215017.png
security:
- kind: domain-security
  name: Honk Technologies Domain Security
  slug: honk-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: honk-technologies
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
