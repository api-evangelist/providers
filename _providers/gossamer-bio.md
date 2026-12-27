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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gossamer-bio/llms/gossamer-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gossamer-bio-llms.txt
- group: agent
  href: https://artifacts.apis.io/gossamer-bio/well-known/gossamer-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gossamer-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/gossamer-bio/hosts/gossamer-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gossamer-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/gossamer-bio/vendors/gossamer-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gossamer-bio-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://shop.gossamer.co/account/login
- group: auth
  href: https://artifacts.apis.io/gossamer-bio/security/gossamer-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gossamer-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gossamer.co
created: '2026-10-22'
description: 'Gossamer Bio is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by nea) and added to the network as a stub for full-pipeline profiling.'
image: http://gossamer.co/cdn/shop/files/Hero.001.png?v=1762686496
layout: provider
modified: '2026-10-22'
name: Gossamer Bio
nav: Providers
network: true
overview: Gossamer Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, Edibles, Beverages, Pre‑Rolls, and Magazine.
random_paper: 24
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gossamer-bio/gossamer-bio-2026-11-03T132945.png
security:
- kind: domain-security
  name: Gossamer Bio Domain Security
  slug: gossamer-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gossamer-bio
tags:
- Cannabis
- Edibles
- Beverages
- Pre‑Rolls
- Magazine
- Lifestyle
website: https://gossamer.co
---
