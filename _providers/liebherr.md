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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/liebherr/well-known/liebherr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liebherr-well-known.yml
- group: other
  href: https://artifacts.apis.io/liebherr/hosts/liebherr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liebherr-hosts.yml
- group: other
  href: https://artifacts.apis.io/liebherr/vendors/liebherr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liebherr-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://login.liebherr.com/profile/signup
- group: docs
  title: ''
  type: Documentation
  url: https://developer.liebherr.com/
- group: auth
  href: https://artifacts.apis.io/liebherr/security/liebherr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liebherr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liebherr.com/
coverage:
  checked: '2026-11-15'
  detail: Developer portal redirects to login, blocking unauthenticated access to API docs.
  evidence:
  - status: 302
    url: https://developer.liebherr.com
  reason: auth-required
  state: gated
created: '2026-11-15'
description: Liebherr is a multinational engineering and manufacturing company, founded in 1949, offering a wide range of products including refrigeration, earthmoving equipment, cranes, mining machinery, and aerospace systems. The company emphasizes high-quality engineering, sustainability, and global service, operating in numerous countries with a focus on innovative technology and customer solutions.
layout: provider
modified: '2026-11-15'
name: Liebherr
nav: Providers
network: true
overview: 'Liebherr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering, Manufacturing, Heavy Equipment, and Global.


  Liebherr''s developer surface includes signup flow, documentation, and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 6.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liebherr/liebherr-2026-12-08T224612.png
security:
- kind: domain-security
  name: Liebherr Domain Security
  slug: liebherr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liebherr
tags:
- Company
- Engineering
- Manufacturing
- Heavy Equipment
- Global
website: https://liebherr.com/
---
