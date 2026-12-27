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
- group: auth
  href: https://artifacts.apis.io/ratchetgate-com/well-known/ratchetgate-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ratchetgate-com-www-security.txt
- group: agent
  href: https://artifacts.apis.io/ratchetgate-com/well-known/ratchetgate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ratchetgate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ratchetgate-com/hosts/ratchetgate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ratchetgate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ratchetgate-com/vendors/ratchetgate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ratchetgate-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ratchetgate-com/security/ratchetgate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ratchetgate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ratchetgate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ratchetgate.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ratchetgate.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.deimoscore.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deimos-hq
created: '2026-11-22'
description: Deimos AI LLC operates the Ratchet platform, an effect gate for AI agents that mediates actions such as charging cards, deploying code, or sending emails. The service ensures each real‑world operation is attempted only once by requiring agents to ask for a durable decision before execution. The company announced its platform in November 2026 and provides open‑source code via GitHub (deimos‑hq/ratchet). The public site currently shows a maintenance notice while the service is being updated.
layout: provider
modified: '2026-11-22'
name: Deimos AI LLC
nav: Providers
network: true
overview: 'Deimos AI LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, and Platform.


  Deimos AI LLC''s developer surface includes documentation, pricing, support, and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 9.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.03
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deimos AI LLC Domain Security
  slug: ratchetgate-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ratchetgate-com
tags:
- Company
- Artificial Intelligence
- Automation
- Platform
website: https://ratchetgate.com/
---
