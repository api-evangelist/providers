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
- description: API documentation is provided at the Help Center but no machine‑readable contract was found.
  name: Salonkee API
  slug: salonkee-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/salonkee/well-known/salonkee-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/salonkee-help-security.txt
- group: agent
  href: https://artifacts.apis.io/salonkee/well-known/salonkee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salonkee-well-known.yml
- group: other
  href: https://artifacts.apis.io/salonkee/hosts/salonkee-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salonkee-hosts.yml
- group: other
  href: https://artifacts.apis.io/salonkee/vendors/salonkee-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salonkee-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salonkee.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.salonkee.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://help.salonkee.com/
- group: auth
  href: https://artifacts.apis.io/salonkee/security/salonkee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salonkee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salonkee.com
created: '2026-12-20'
description: 'Salonkee is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-20'
name: Salonkee
nav: Providers
network: true
overview: 'Salonkee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Salon Software, Beauty Platform, and Hair & Beauty.


  Salonkee''s developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 10.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salonkee Domain Security
  slug: salonkee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salonkee
tags:
- Salon Software
- Beauty Platform
- Hair & Beauty
website: https://salonkee.com
---
