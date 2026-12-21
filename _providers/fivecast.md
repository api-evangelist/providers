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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Fivecast provides an open-source intelligence platform suite. Documentation is at the company website.
  name: Fivecast Platform
  slug: fivecast-platform
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/fivecast/well-known/fivecast-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fivecast-security.txt
- group: agent
  href: https://artifacts.apis.io/fivecast/well-known/fivecast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fivecast-well-known.yml
- group: other
  href: https://artifacts.apis.io/fivecast/hosts/fivecast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fivecast-hosts.yml
- group: other
  href: https://artifacts.apis.io/fivecast/vendors/fivecast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fivecast-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fivecast/security/fivecast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fivecast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/fivecast
coverage:
  checked: '2026-12-02'
  detail: Company site renders documentation via JavaScript, no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.fivecast.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: 'Fivecast is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-02'
name: Fivecast
nav: Providers
network: true
overview: Fivecast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 13
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 5.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 4.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fivecast Domain Security
  slug: fivecast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fivecast Vulnerability Disclosure
  slug: fivecast-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fivecast Trust Center
  slug: fivecast-trust-center
  summary_line: GDPR
slug: fivecast
tags:
- Company
website: https://equityzen.com/company/fivecast
---
