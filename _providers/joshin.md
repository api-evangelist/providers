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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides the RethinkCare platform for disability and neurodiverse support
  name: Joshin API
  slug: joshin-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/joshin/well-known/joshin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joshin-well-known.yml
- group: other
  href: https://artifacts.apis.io/joshin/hosts/joshin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joshin-hosts.yml
- group: other
  href: https://artifacts.apis.io/joshin/vendors/joshin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joshin-vendors.yml
- group: auth
  href: https://artifacts.apis.io/joshin/security/joshin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joshin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-04'
  detail: Main site loads content via JavaScript, preventing machine‑readable discovery of API specifications.
  evidence:
  - status: 200
    url: https://joshin.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: 'Joshin is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-04'
name: Joshin
nav: Providers
network: true
overview: Joshin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 11
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.48
  coverage:
    artifact_dirs: 7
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
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.5
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/joshin/joshin-2026-12-08T222014.png
security:
- kind: domain-security
  name: Joshin Domain Security
  slug: joshin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: joshin
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
