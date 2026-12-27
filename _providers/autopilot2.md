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
  href: https://artifacts.apis.io/autopilot2/hosts/autopilot2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autopilot2-hosts.yml
- group: other
  href: https://artifacts.apis.io/autopilot2/vendors/autopilot2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autopilot2-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autopilot2/security/autopilot2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autopilot2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/autopilot2
coverage:
  checked: 2026-09-26
  detail: The provider’s documentation redirects to a JavaScript‑rendered site (ortto.com) with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.autopilothq.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Autopilot2 is a placeholder entry created by the API Evangelist harvest process to represent a company identified in secondary-market data sources. The entry serves as a starting point for a full profiling pipeline, which will gather detailed information about the company’s API offerings, documentation, and operational characteristics. As of now, the company’s public website and API endpoints have not been verified, and further investigation is required to confirm ownership, domain, and available developer resources.
layout: provider
modified: '2026-09-26'
name: Autopilot2
nav: Providers
network: true
overview: Autopilot2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Workflows, Integration, and Software-as-a-Service.
random_paper: 3
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 5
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
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autopilot2/autopilot2-2026-10-11T101002.png
security:
- kind: domain-security
  name: Autopilot2 Domain Security
  slug: autopilot2-domain-security
  summary_line: TLSv1.3 · DMARC
slug: autopilot2
tags:
- Company
- Automation
- Workflows
- Integration
- Software-as-a-Service
website: https://equityzen.com/company/autopilot2
---
