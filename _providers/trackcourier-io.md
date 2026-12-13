---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://api.trackcourier.io
  baseurl_source: declared
  description: TrackCourier.io API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: TrackCourier.io API
  slug: trackcourier-io-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/trackcourier-io/plans/trackcourier-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trackcourier-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/rules/trackcourier-io-rules.yml
  title: ''
  type: Spectral
  url: rules/trackcourier-io-rules.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/vocabulary/trackcourier-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trackcourier-io-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/trackcourier-io/changelog/trackcourier-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trackcourier-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/conformance/trackcourier-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trackcourier-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trackcourier-io/llms/trackcourier-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackcourier-io-llms.txt
- group: other
  href: https://artifacts.apis.io/trackcourier-io/hosts/trackcourier-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trackcourier-io-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trackcourier.io/privacy
- group: start
  title: ''
  type: Login
  url: https://api.trackcourier.io/auth/login
- group: company
  title: ''
  type: Blog
  url: https://trackcourier.io/blog
- group: auth
  href: https://artifacts.apis.io/trackcourier-io/security/trackcourier-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackcourier-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trackcourier.io
- group: docs
  title: ''
  type: Documentation
  url: https://api.trackcourier.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://api.trackcourier.io/pricing
coverage:
  checked: '2026-12-08'
  detail: Documentation is provided as HTML pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://api.trackcourier.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-08'
description: TrackCourier.io provides an online parcel tracking service that aggregates tracking data from over 179 couriers worldwide. Users can enter tracking numbers to view real‑time shipment status, history, and delivery estimates across carriers such as DHL, FedEx, Aramex, and many regional services. The platform offers a public API allowing developers to integrate tracking functionality into applications, with endpoints for creating tracking requests, retrieving status updates, and accessing carrier‑specific details. Documentation and pricing information are publicly available.
layout: provider
modified: '2026-12-08'
name: TrackCourier.io
nav: Providers
network: true
overview: 'TrackCourier.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shipment Tracking, Tracking API, Logistics, and Tracking History.


  The TrackCourier.io catalog on APIs.io includes 1 Spectral governance ruleset.


  TrackCourier.io''s developer surface includes changelog, engineering blog, documentation, pricing, and 10 more developer resources.'
plans:
- name: TrackCourier.io Plans Pricing
  plan_count: 6
  slug: trackcourier-io-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: TrackCourier.io API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: trackcourier-io-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 26.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.96
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.8
    catalog_earned_first_party: 12.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 14.3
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
    score: 8.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrackCourier.io Domain Security
  slug: trackcourier-io-domain-security
  summary_line: TLSv1.3
slug: trackcourier-io
tags:
- Shipment Tracking
- Tracking API
- Logistics
- Tracking History
website: https://trackcourier.io
---
