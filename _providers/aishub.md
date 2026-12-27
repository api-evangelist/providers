---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AISHub Agentic Access
  operation_count: 2
  slug: aishub-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://data.aishub.net
  baseurl_source: declared
  description: Metadata about the receiving stations that make up the network.
  name: AISHub Stations API
  slug: aishub-stations-api
- baseURL: https://data.aishub.net
  baseurl_source: declared
  description: Latest known positions and voyage data for vessels tracked by the network.
  name: AISHub Vessel Positions API
  slug: aishub-vessel-positions-api
artifact_total: 13
collections:
- collection_type: open
  name: AISHub Web Service Stations API
  slug: open-aishub-stations-api
- collection_type: open
  name: AISHub Web Service Stations Vessel Positions API
  slug: open-aishub-vessel-positions-api
common:
- group: design
  href: https://artifacts.apis.io/aishub/rules/aishub-rules.yml
  title: ''
  type: Spectral
  url: rules/aishub-rules.yml
- group: design
  href: https://artifacts.apis.io/aishub/json-ld/aishub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aishub-context.jsonld
- group: design
  href: https://artifacts.apis.io/aishub/vocabulary/aishub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aishub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aishub/data-model/aishub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aishub-data-model.yml
- group: design
  href: https://artifacts.apis.io/aishub/conformance/aishub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aishub-conformance.yml
- group: other
  href: https://artifacts.apis.io/aishub/hosts/aishub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aishub-hosts.yml
- group: agent
  href: https://artifacts.apis.io/aishub/agentic-access/aishub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aishub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aishub/security/aishub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aishub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aishub.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aishub.net/api
- group: start
  title: ''
  type: SignUp
  url: https://www.aishub.net/join-us
- group: other
  title: ''
  type: Coverage
  url: https://www.aishub.net/coverage
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aishub.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aishub.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.aishub.net/contact
- group: commercial
  href: https://artifacts.apis.io/aishub/plans/aishub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aishub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aishub/rate-limits/aishub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aishub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aishub/finops/aishub-finops.yml
  title: ''
  type: FinOps
  url: finops/aishub-finops.yml
coverage:
  checked: '2026-12-06'
  detail: The provider's API documentation at https://www.aishub.net/api is rendered via JavaScript and no machine‑readable OpenAPI/AsyncAPI spec could be found.
  evidence:
  - status: 200
    url: https://www.aishub.net/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-11'
description: AISHub is a cooperative AIS (Automatic Identification System) data sharing network for vessel tracking. Members who contribute a raw NMEA AIS feed from their own receiver (via UDP) get free access in return - a real-time aggregated feed from 1,500+ stations across 80 countries, plus an HTTP web service that returns vessel positions and station metadata as XML, JSON, or CSV. There is no pay-for-access tier; API credentials are earned by sharing a feed that meets coverage and uptime quality thresholds.
finops:
- has_sources: true
  method: generated
  name: AISHub Finops
  primary_unit: ''
  service_category: Analytics and Data Streaming
  slug: aishub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aishub.png
json_schemas:
- name: Station
  property_count: 1
  slug: aishub-station
- name: VesselPosition
  property_count: 19
  slug: aishub-vessel-position
jsonld:
- class_count: 2
  name: Aishub Context
  property_count: 20
  slug: aishub-context
layout: provider
modified: '2026-07-11'
name: AISHub
nav: Providers
network: true
overview: 'AISHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Stations API and Vessel Positions API. Tagged areas include Vessel Tracking, Maritime, AIS, Shipping, and Geospatial.


  The AISHub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AISHub''s developer surface includes documentation, signup flow, support, and 15 more developer resources.'
plans:
- name: AISHub Plans Pricing
  plan_count: 1
  slug: aishub-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: AISHub Rate Limits
  slug: aishub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AISHub API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: aishub-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 35.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.46
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.2
    catalog_earned_first_party: 0.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aishub/aishub-2026-07-25T195448.png
security:
- kind: domain-security
  name: AISHub Domain Security
  slug: aishub-domain-security
  summary_line: TLSv1.3
slug: aishub
tags:
- Vessel Tracking
- Maritime
- AIS
- Shipping
- Geospatial
- Data Sharing
website: https://www.aishub.net/
---
