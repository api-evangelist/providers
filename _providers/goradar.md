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
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/goradar/well-known/goradar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goradar-well-known.yml
- group: other
  href: https://artifacts.apis.io/goradar/hosts/goradar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goradar-hosts.yml
- group: other
  href: https://artifacts.apis.io/goradar/vendors/goradar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goradar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goradar.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goradar.com/privacy
- group: auth
  href: https://artifacts.apis.io/goradar/security/goradar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goradar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goradar.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://goradar.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Goradar provides advanced RFID-based retail solutions that enable real‑time inventory tracking, autonomous checkout, and precise item location within stores. Their technology delivers unprecedented speed and accuracy, allowing retailers to automatically restock, reduce checkout lines, and gain deep insights into customer‑product interactions. By leveraging radar‑grade RFID, Goradar helps businesses improve operational efficiency, reduce costs, and enhance the shopping experience.
image: https://goradar.com/wp-content/uploads/2017/11/RADAR_LOGO_ORANGE_MASTER_4X.png
layout: provider
modified: '2026-12-02'
name: Goradar
nav: Providers
network: true
overview: Goradar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, RFID, Inventory, Autonomous Checkout, and Real-Time-Tracking.
random_paper: 16
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goradar/goradar-2026-12-08T212934.png
security:
- kind: domain-security
  name: Goradar Domain Security
  slug: goradar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goradar
tags:
- Retail
- RFID
- Inventory
- Autonomous Checkout
- Real-Time-Tracking
website: https://goradar.com
---
