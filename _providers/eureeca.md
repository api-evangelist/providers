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
api_count: 1
apis:
- description: Eureeca provides a private equity crowdfunding platform API, documented behind a login portal.
  name: Eureeca API
  slug: eureeca-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/eureeca/well-known/eureeca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eureeca-well-known.yml
- group: other
  href: https://artifacts.apis.io/eureeca/hosts/eureeca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eureeca-hosts.yml
- group: other
  href: https://artifacts.apis.io/eureeca/vendors/eureeca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eureeca-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.eureeca.com/
- group: auth
  href: https://artifacts.apis.io/eureeca/security/eureeca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eureeca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eureeca.com
coverage:
  checked: '2026-12-01'
  detail: Documentation requires login to access API details, no public contract found.
  evidence:
  - status: 200
    url: https://portal.eureeca.com/login
  reason: auth-required
  state: gated
created: '2026-12-01'
description: Eureeca is a regulated equity crowdfunding platform that connects growth-stage companies with institutional and individual investors worldwide. It enables businesses to raise capital through pre-IPO and growth rounds, offering investors access to diversified private market opportunities across multiple regions, including the UK, Southeast Asia, and the UAE.
image: https://www.eureeca.com/static/logo.png
layout: provider
modified: '2026-12-01'
name: Eureeca
nav: Providers
network: true
overview: Eureeca is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Crowdfunding, Equity, Investment, and Platform.
random_paper: 10
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance: null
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
  name: Eureeca Domain Security
  slug: eureeca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eureeca
tags:
- Finance
- Crowdfunding
- Equity
- Investment
- Platform
website: https://www.eureeca.com
---
