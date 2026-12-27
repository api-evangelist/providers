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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lbpharma-com/well-known/lbpharma-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lbpharma-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lbpharma-com/hosts/lbpharma-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lbpharma-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lbpharma-com/vendors/lbpharma-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lbpharma-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lbpharma.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://ir.lbpharma.com/investors/news/
- group: auth
  href: https://artifacts.apis.io/lbpharma-com/security/lbpharma-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lbpharma-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lbpharma.com
coverage:
  checked: '2026-12-14'
  detail: 'Identity guard (roadmap#1203): the record names Lbpharma Com, but the body the pass wrote describes a different business -- the recorded name ''Lbpharma Com'' was replaced with ''LB Pharmaceuticals'', which shares nothing with it'
  evidence:
  - status: null
    url: https://lbpharma.com
  reason: domain-reassigned
  state: none
created: '2026-12-14'
description: 'Lbpharma Com is a company surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight) and added to the network as a stub for full-pipeline profiling.'
image: https://lbpharma.com/wp-content/uploads/2026/09/star.png
layout: provider
modified: '2026-12-14'
name: Lbpharma Com
nav: Providers
network: true
overview: Lbpharma Com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 3
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 4.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
  coverage:
    artifact_dirs: 5
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 32.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lbpharma Com Domain Security
  slug: lbpharma-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lbpharma-com
tags:
- Company
website: https://lbpharma.com
---
