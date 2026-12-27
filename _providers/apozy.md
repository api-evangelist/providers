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
  href: https://artifacts.apis.io/apozy/hosts/apozy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apozy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/apozy/security/apozy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apozy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apozy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apozy
coverage:
  checked: '2026-12-09'
  detail: www.apozy.com and api.apozy.com serve only a GoDaddy parked-domain lander (a script redirect to /lander), and the apozy GitHub org was renamed to Airlock, whose airlock.security domain now redirects to Ergon Informatik's unrelated airlock.com.
  evidence:
  - status: 200
    url: https://www.apozy.com/
  - status: 200
    url: https://www.apozy.com/lander
  - status: 200
    url: https://github.com/apozy
  reason: defunct
  state: none
created: '2026-12-09'
description: Apozy was a Y Combinator (Winter 2017) browser-security startup whose product, built on what it called Native Browser Isolation, aimed to make every website safe to browse by blocking phishing and other online threats in the browser. Its domain apozy.com now serves a GoDaddy parked-domain lander, and its GitHub organization was renamed to Airlock, pointing at airlock.security, which now redirects to an unrelated company. No public API, developer documentation or machine-readable contract was found.
layout: provider
modified: '2026-12-09'
name: Apozy
nav: Providers
network: true
overview: Apozy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Browser Security, Phishing Protection, and Browser Isolation.
random_paper: 3
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 3.7
  provenance: null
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
security:
- kind: domain-security
  name: Apozy Domain Security
  slug: apozy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: apozy
tags:
- Company
- Security
- Browser Security
- Phishing Protection
- Browser Isolation
- Y Combinator
website: https://www.apozy.com/
---
