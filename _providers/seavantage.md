---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 2
apis:
- description: API documented at the developer portal but no machine‑readable contract found.
  name: SeaVantage API
  slug: seavantage-api-2
- baseURL: https://svmp.seavantage.com
  baseurl_source: declared
  description: 'SeaVantage API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: SeaVantage API
  slug: seavantage-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/seavantage/capabilities/seavantage-capability-edges.yml
  title: SeaVantage Business Capability Map
  type: CapabilityMap
  url: capabilities/seavantage-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/seavantage/plans/seavantage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seavantage-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seavantage/rules/seavantage-rules.yml
  title: ''
  type: Spectral
  url: rules/seavantage-rules.yml
- group: design
  href: https://artifacts.apis.io/seavantage/json-ld/seavantage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seavantage-context.jsonld
- group: design
  href: https://artifacts.apis.io/seavantage/vocabulary/seavantage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seavantage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seavantage/data-model/seavantage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seavantage-data-model.yml
- group: design
  href: https://artifacts.apis.io/seavantage/conformance/seavantage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seavantage-conformance.yml
- group: other
  href: https://artifacts.apis.io/seavantage/hosts/seavantage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seavantage-hosts.yml
- group: other
  href: https://artifacts.apis.io/seavantage/vendors/seavantage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seavantage-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seavantage.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seavantage.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.seavantage.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.seavantage.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.seavantage.com/
- group: company
  title: ''
  type: Blog
  url: https://www.seavantage.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.seavantage.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SeaVantage
- group: auth
  href: https://artifacts.apis.io/seavantage/security/seavantage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seavantage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seavantage.com/
created: '2026-11-09'
description: SeaVantage provides ocean freight visibility solutions, offering real‑time container tracking, shipment updates, vessel and port monitoring. Their platform enables shippers and logistics providers to gain actionable insights, improve supply‑chain efficiency, and reduce uncertainty across global maritime routes.
image: https://cdn.prod.website-files.com/649bc60a5baf71dfbdca9f99/649bc60a5baf71dfbdcaa05d_OGTag_1200x630.webp
json_schemas:
- name: GetApiV1AlarmCargoResponse
  property_count: 6
  slug: seavantage-get-api-v1-alarm-cargo-response
- name: GetApiV1AlarmPortResponse
  property_count: 6
  slug: seavantage-get-api-v1-alarm-port-response
- name: GetApiV1AlarmShipResponse
  property_count: 6
  slug: seavantage-get-api-v1-alarm-ship-response
- name: GetApiV2AlarmShipResponse
  property_count: 6
  slug: seavantage-get-api-v2-alarm-ship-response
jsonld:
- class_count: 4
  name: Seavantage Context
  property_count: 6
  slug: seavantage-context
layout: provider
modified: '2026-11-09'
name: SeaVantage
nav: Providers
network: true
overview: 'SeaVantage is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Ocean Freight Visibility, Cargo Tracking, Port Congestion, Ship AIS, and Predictive ETA.


  The SeaVantage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SeaVantage''s developer surface includes pricing, engineering blog, documentation, and 16 more developer resources.'
plans:
- name: SeaVantage Plans Pricing
  plan_count: 4
  slug: seavantage-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: SeaVantage API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: seavantage-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 29.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SeaVantage Domain Security
  slug: seavantage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seavantage
tags:
- Ocean Freight Visibility
- Cargo Tracking
- Port Congestion
- Ship AIS
- Predictive ETA
- Maritime Data
- API Integration
- Supply Chain
website: https://www.seavantage.com/
---
