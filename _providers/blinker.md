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
- group: other
  href: https://artifacts.apis.io/blinker/hosts/blinker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blinker-hosts.yml
- group: other
  href: https://artifacts.apis.io/blinker/vendors/blinker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blinker-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blinker/security/blinker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blinker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgeglobal.com/blinker_stock/
coverage:
  checked: '2026-09-29'
  detail: The Blinker website provides no machine‑readable API specification or developer documentation.
  evidence:
  - status: 200
    url: https://www.blinker.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-29'
description: Blinker provides a platform for auto warranty call centers to quote, fulfill, bill, and retain protection‑plan customers. It offers a connected workflow that includes quoting protection plans, collecting down payments, setting up recurring billing, capturing e‑signatures, delivering agreements in real time, and tracking customers from prospect through retention. The solution aims to streamline revenue capture and improve customer experience for D2C auto warranty businesses.
layout: provider
modified: '2026-09-29'
name: Blinker
nav: Providers
network: true
overview: Blinker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Auto Warranty, Call Center, Software-as-a-Service, Platform, and Insurance.
random_paper: 23
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 16.6
      score: 1.0
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blinker Domain Security
  slug: blinker-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blinker
tags:
- Auto Warranty
- Call Center
- Software-as-a-Service
- Platform
- Insurance
website: https://forgeglobal.com/blinker_stock/
---
