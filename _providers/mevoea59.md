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
  href: https://artifacts.apis.io/mevoea59/well-known/mevoea59-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mevoea59-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mevo.com/pages/terms
- group: operate
  title: ''
  type: Support
  url: http://help.mevo.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.mevo.com/
- group: other
  href: https://artifacts.apis.io/mevoea59/hosts/mevoea59-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mevoea59-hosts.yml
- group: other
  href: https://artifacts.apis.io/mevoea59/vendors/mevoea59-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mevoea59-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mevoea59/security/mevoea59-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mevoea59-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mevo.com
coverage:
  checked: '2026-12-23'
  detail: Help site provides documentation but no spec files were discovered.
  evidence:
  - status: 200
    url: https://help.mevo.com/hc/en-us
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: 'Mevoea59 is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://www.mevo.com/images/social/new/mevo-legal.png
layout: provider
modified: '2026-12-15'
name: Mevoea59
nav: Providers
network: true
overview: 'Mevoea59 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Mevoea59''s developer surface includes support, documentation, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 7.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.2
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 30.4
    operational_transparency: 0.0
  previous_composite: 0.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mevoea59 Domain Security
  slug: mevoea59-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mevoea59
tags:
- Company
website: https://mevo.com
---
