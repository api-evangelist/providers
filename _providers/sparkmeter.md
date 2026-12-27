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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/sparkmeter/well-known/sparkmeter-get-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sparkmeter-get-security.txt
- group: agent
  href: https://artifacts.apis.io/sparkmeter/well-known/sparkmeter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sparkmeter-well-known.yml
- group: other
  href: https://artifacts.apis.io/sparkmeter/hosts/sparkmeter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sparkmeter-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkmeter/vendors/sparkmeter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sparkmeter-vendors.yml
- group: build
  href: https://artifacts.apis.io/sparkmeter/packages/sparkmeter-packages.yml
  title: ''
  type: SDKs
  url: packages/sparkmeter-packages.yml
- group: build
  href: https://artifacts.apis.io/sparkmeter/packages/sparkmeter-packages.yml
  title: ''
  type: Packages
  url: packages/sparkmeter-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sparkmeter.io/news/update-on-sparkmeter-encryption-key-escrow
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sparkmeter
- group: auth
  href: https://artifacts.apis.io/sparkmeter/security/sparkmeter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkmeter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sparkmeter.io/
coverage:
  checked: '2026-12-22'
  detail: OpenAPI spec endpoints such as https://api.sparkmeter.io/openapi.json returned 404, and no other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.sparkmeter.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: SparkMeter provides a cloud‑based platform for utilities and energy‑service companies to monitor, analyze, and manage electricity consumption in real‑time. Their solution offers smart‑meter data aggregation, analytics dashboards, automated alerts, and integration APIs that enable developers to embed energy‑usage insights into applications, billing systems, and IoT devices. The company focuses on sustainability, helping customers reduce waste and optimize grid performance through actionable data.
image: https://www.sparkmeter.io/uploads/1/3/4/4/13442473/sparkmeter-les-anglais_orig.jpg
layout: provider
modified: '2026-12-22'
name: SparkMeter
nav: Providers
network: true
overview: SparkMeter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include minigrid, Utility, Metering, Grid Management, and Hardware.
random_paper: 6
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    base: 9.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SparkMeter Domain Security
  slug: sparkmeter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sparkmeter
tags:
- minigrid
- Utility
- Metering
- Grid Management
- Hardware
- Software
- energy access
website: https://www.sparkmeter.io/
---
