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
api_count: 1
apis:
- description: Falkonry provides a Time Series AI Platform with APIs documented on their website.
  name: Falkonry API
  slug: falkonry-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/falkonry/well-known/falkonry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/falkonry-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.falkonry.com/
- group: other
  href: https://artifacts.apis.io/falkonry/hosts/falkonry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/falkonry-hosts.yml
- group: other
  href: https://artifacts.apis.io/falkonry/vendors/falkonry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/falkonry-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.falkonry.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.falkonry.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Falkonry
- group: auth
  href: https://artifacts.apis.io/falkonry/security/falkonry-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/falkonry-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/falkonry/security/falkonry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falkonry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.falkonry.com/
created: '2026-12-01'
description: Falkonry provides a Time Series AI Platform that ingests, normalizes, aligns, enriches, analyzes and visualizes time‑series data for resilient, mission‑critical operations. The platform supports edge, cloud, on‑premises and air‑gap deployments across industries such as defense, manufacturing and IT observability. It offers pattern recognition, anomaly detection and actionable alerts, enabling organizations to improve asset availability, accelerate incident recovery and automate high‑speed field data analysis.
image: https://falkonry.com/opengraph.jpeg
json_schemas:
- name: GetApi12AccountsXxxxxxxxxxxxxxLayoutnodesResponse
  property_count: 22
  slug: falkonry-get-api12-accounts-xxxxxxxxxxxxxx-layoutnodes-response
- name: GetApi12AccountsXxxxxxxxxxxxxxxConnectedsourcesResponse
  property_count: 11
  slug: falkonry-get-api12-accounts-xxxxxxxxxxxxxxx-connectedsources-response
- name: GetApi12AccountsXxxxxxxxxxxxxxxConnectedsourcesYyyyyyyyyyyyR
  property_count: 11
  slug: falkonry-get-api12-accounts-xxxxxxxxxxxxxxx-connectedsources-yyyyyyyyyyyy-r
- name: GetApi12AccountsXxxxxxxxxxxxxxxLayoutsLayoutidResponse
  property_count: 15
  slug: falkonry-get-api12-accounts-xxxxxxxxxxxxxxx-layouts-layoutid-response
- name: GetApi12AccountsXxxxxxxxxxxxxxxLayoutsYyyyyyyyyyyyyLayoutnod
  property_count: 19
  slug: falkonry-get-api12-accounts-xxxxxxxxxxxxxxx-layouts-yyyyyyyyyyyyy-layoutnod
- name: PostApi12AccountsXxxxxxxxxxxxxxxLayoutnodesResponse
  property_count: 22
  slug: falkonry-post-api12-accounts-xxxxxxxxxxxxxxx-layoutnodes-response
jsonld:
- class_count: 20
  name: Falkonry Context
  property_count: 51
  slug: falkonry-context
layout: provider
modified: '2026-12-01'
name: Falkonry
nav: Providers
network: true
overview: 'Falkonry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include TimeSeriesAI, Analytics, Anomaly Detection, Industrial IoT, and ITObservability.


  The Falkonry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Falkonry API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: falkonry-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 19.4
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 17.8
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Falkonry Domain Security
  slug: falkonry-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Falkonry Trust Center
  slug: falkonry-trust-center
  summary_line: SOC 2
slug: falkonry
tags:
- TimeSeriesAI
- Analytics
- Anomaly Detection
- Industrial IoT
- ITObservability
website: https://www.falkonry.com/
---
