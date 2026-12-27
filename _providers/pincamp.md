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
- description: Public website provides campsite booking but no machine‑readable API discovered.
  name: Pincamp API
  slug: pincamp-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/pincamp/well-known/pincamp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pincamp-security.txt
- group: agent
  href: https://artifacts.apis.io/pincamp/well-known/pincamp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pincamp-well-known.yml
- group: other
  href: https://artifacts.apis.io/pincamp/hosts/pincamp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pincamp-hosts.yml
- group: other
  href: https://artifacts.apis.io/pincamp/vendors/pincamp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pincamp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pincamp/security/pincamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pincamp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/pincamp
coverage:
  checked: '2026-12-19'
  detail: Website provides a public booking UI but no machine‑readable API spec was found despite probing common spec URLs and documentation pages.
  evidence:
  - status: 404
    url: https://www.pincamp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: 'Pincamp is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-19'
name: Pincamp
nav: Providers
network: true
overview: Pincamp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 24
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
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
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
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pincamp Domain Security
  slug: pincamp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pincamp
tags:
- Company
website: https://equityzen.com/company/pincamp
---
