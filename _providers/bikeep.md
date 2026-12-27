---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Bikeep provides a RESTful JSON API for managing locations, parking devices, sessions, and access lists.
  name: Bikeep Smart Parking API
  slug: bikeep-smart-parking-api
- baseURL: https://services.bikeep.com
  baseurl_source: declared
  description: 'Bikeep API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Bikeep API
  slug: bikeep-api
artifact_total: 10
asyncapis:
- description: ''
  name: Bikeep Webhooks
  slug: bikeep-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/bikeep/rate-limits/bikeep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bikeep-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bikeep/rules/bikeep-rules.yml
  title: ''
  type: Spectral
  url: rules/bikeep-rules.yml
- group: design
  href: https://artifacts.apis.io/bikeep/json-ld/bikeep-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bikeep-context.jsonld
- group: design
  href: https://artifacts.apis.io/bikeep/vocabulary/bikeep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bikeep-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bikeep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bikeep/asyncapi/bikeep-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bikeep-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bikeep/data-model/bikeep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bikeep-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bikeep/authentication/bikeep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bikeep-authentication.yml
- group: design
  href: https://artifacts.apis.io/bikeep/conformance/bikeep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bikeep-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bikeep/llms/bikeep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bikeep-llms.txt
- group: agent
  href: https://artifacts.apis.io/bikeep/well-known/bikeep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bikeep-well-known.yml
- group: other
  href: https://artifacts.apis.io/bikeep/hosts/bikeep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bikeep-hosts.yml
- group: other
  href: https://artifacts.apis.io/bikeep/vendors/bikeep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bikeep-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://bikeep.com/products/platform/console/
- group: auth
  href: https://artifacts.apis.io/bikeep/security/bikeep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bikeep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bikeep.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bikeep.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bikeep.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bikeep.com/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://bikeep.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://bikeep.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bikeep.com/privacy/
created: '2026-11-16'
description: Bikeep provides smart bike and scooter parking solutions, offering secure stations, charging infrastructure, and a management platform for cities, campuses, and transit hubs. Their products include bike lockers, scooter parking, charging stations, and an integrated app and console for operators to monitor usage, manage access, and generate insights. With deployments in over 30 countries and thousands of devices, Bikeep aims to reduce theft, improve urban mobility, and support sustainable transportation.
image: https://bikeep.com/assets/products/smart-station/smart-station-parking-station/Bikeep%20bike%20stations%20for%20smart%20cities%20easy%20and%20secure%20bike%20parking%20-%20kristjan%20lind%20in%20front%20of%20the%20station%20-%20station%20full%20-%20hero.jpg
json_schemas:
- name: GetWhitelistV1WhitelistsResponse
  property_count: 4
  slug: bikeep-get-whitelist-v1-whitelists-response
- name: PatchLocationV1LocationsIdRequest
  property_count: 36
  slug: bikeep-patch-location-v1-locations-id-request
jsonld:
- class_count: 2
  name: Bikeep Context
  property_count: 39
  slug: bikeep-context
layout: provider
modified: '2026-11-16'
name: Bikeep
nav: Providers
network: true
overview: 'Bikeep is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Parking, Mobility, IoT, and Sustainability.


  The Bikeep catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bikeep''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 15 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 3
  name: Bikeep Rate Limits
  slug: bikeep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Bikeep API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: bikeep-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 36.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.34
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 59.8
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bikeep Authentication
  slug: bikeep-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bikeep Domain Security
  slug: bikeep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bikeep
tags:
- Company
- Smart Parking
- Mobility
- IoT
- Sustainability
- Urban Infrastructure
website: https://bikeep.com/
---
