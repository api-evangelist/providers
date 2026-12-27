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
  href: https://artifacts.apis.io/vibrantmedia/hosts/vibrantmedia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vibrantmedia-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibrantmedia/vendors/vibrantmedia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vibrantmedia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vibrantmedia/security/vibrantmedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibrantmedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/vibrantmedia
coverage:
  checked: '2026-12-24'
  detail: 'The secondary-market listing refers to Vibrant Media, the IntelliTXT in-text advertising network. The live vibrantmedia.com is a different business: its /about/ page says it is an AI marketing subscription product created in 2026 by Dmitri Allikvee, that it bought the vibrantmedia.com domain, and that it is not affiliated with the earlier advertising company. Name, description and Website were therefore left unchanged. No owned host for the listed company was found.'
  evidence:
  - status: 403
    url: https://equityzen.com/company/vibrantmedia
  - status: 200
    url: https://www.vibrantmedia.com/
  - status: 200
    url: https://www.vibrantmedia.com/about/
  reason: domain-reregistered
  state: none
created: '2026-12-24'
description: 'Vibrantmedia is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-24'
name: Vibrantmedia
nav: Providers
network: true
overview: Vibrantmedia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 30
score:
  band: minimal
  composite: 0.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 2.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 26.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vibrantmedia Domain Security
  slug: vibrantmedia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vibrantmedia
tags:
- Company
website: https://equityzen.com/company/vibrantmedia
---
