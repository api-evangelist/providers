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
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/fleetpulse/hosts/fleetpulse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetpulse-hosts.yml
- group: other
  href: https://artifacts.apis.io/fleetpulse/vendors/fleetpulse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fleetpulse-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fleetpulse/security/fleetpulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetpulse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-02'
description: 'FleetPulse is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetAuthV1Loginv2Response
  property_count: 1
  slug: fleetpulse-get-auth-v1-loginv2-response
- name: PostGraphqlResponse
  property_count: 1
  slug: fleetpulse-post-graphql-response
jsonld:
- class_count: 2
  name: Fleetpulse Context
  property_count: 2
  slug: fleetpulse-context
layout: provider
modified: '2026-12-02'
name: FleetPulse
nav: Providers
network: true
overview: 'FleetPulse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The FleetPulse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: FleetPulse API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: fleetpulse-rules
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 8.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 24.5
    catalog_earned_first_party: 0.0
    catalog_gap: 90.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 9.9
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 7.0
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleetpulse/fleetpulse-2026-12-08T205847.png
security:
- kind: domain-security
  name: FleetPulse Domain Security
  slug: fleetpulse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fleetpulse
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
