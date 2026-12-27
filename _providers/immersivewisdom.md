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
  href: https://artifacts.apis.io/immersivewisdom/hosts/immersivewisdom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immersivewisdom-hosts.yml
- group: other
  href: https://artifacts.apis.io/immersivewisdom/vendors/immersivewisdom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immersivewisdom-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.immersivewisdom.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.immersivewisdom.com/news
- group: auth
  href: https://artifacts.apis.io/immersivewisdom/security/immersivewisdom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immersivewisdom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immersivewisdom.com
- group: other
  title: ''
  type: x-coverage
  url: https://api.immersivewisdom.com/openapi.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://immersivewisdom.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Immersive Wisdom provides a remote communications and collaboration platform that enables geographically dispersed personnel to meet, brief, and work together using live data. The software runs in web browsers, virtual desktop infrastructure, and commodity laptops, and can operate offline or in ultra‑low‑bandwidth environments. It is used by commercial and government customers, including U.S. Army and Missile Defense Agency programs.
layout: provider
modified: '2026-12-13'
name: Immersivewisdom
nav: Providers
network: true
overview: Immersivewisdom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Remote Communications, Distributed Operations, Live‑data Briefings, and Government Software.
random_paper: 36
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 13.3
      score: 7.9
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Immersivewisdom Domain Security
  slug: immersivewisdom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: immersivewisdom
tags:
- Collaboration
- Remote Communications
- Distributed Operations
- Live‑data Briefings
- Government Software
- Defense
website: https://immersivewisdom.com
---
