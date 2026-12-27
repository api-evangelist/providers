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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/connectedcars-io/vendors/connectedcars-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/connectedcars-io-vendors.yml
- group: agent
  href: https://artifacts.apis.io/connectedcars-io/llms/connectedcars-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connectedcars-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/connectedcars-io/well-known/connectedcars-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/connectedcars-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/connectedcars-io/hosts/connectedcars-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connectedcars-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/connectedcars-io/packages/connectedcars-io-packages.yml
  title: ''
  type: SDKs
  url: packages/connectedcars-io-packages.yml
- group: build
  href: https://artifacts.apis.io/connectedcars-io/packages/connectedcars-io-packages.yml
  title: ''
  type: Packages
  url: packages/connectedcars-io-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.connectedcars.io/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://connectedcars.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://connectedcars.io/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.connectedcars.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/connectedcars
- group: auth
  href: https://artifacts.apis.io/connectedcars-io/security/connectedcars-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectedcars-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://connectedcars.io/
created: '2026-10-27'
description: Connected Cars provides a connected car platform that delivers real-time vehicle data and digital solutions to original equipment manufacturers (OEMs), importers, and dealers. The platform includes products such as ConnectedWorkshop, CC-Link retrofit hardware, and CC-DataStream analytics to enable predictive maintenance, lead generation, and customer engagement. It aims to improve profitability, operational efficiency, and customer loyalty across automotive operations.
image: https://connectedcars.io/wp-content/uploads/2026/02/hero-image-2026.webp
layout: provider
modified: '2026-10-27'
name: Connected Cars
nav: Providers
network: true
overview: 'Connected Cars is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Connected Car Platform, Real-time Vehicle Data, OEM APIs, Dealers, and Importers.


  Connected Cars'' developer surface includes support, pricing, engineering blog, documentation, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/connectedcars-io/connectedcars-io-2026-11-03T125115.png
security:
- kind: domain-security
  name: Connected Cars Domain Security
  slug: connectedcars-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: connectedcars-io
tags:
- Connected Car Platform
- Real-time Vehicle Data
- OEM APIs
- Dealers
- Importers
- Automotive Data
- Predictive Analytics
- Workshop Solutions
website: https://connectedcars.io/
---
