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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/flynn-group/hosts/flynn-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flynn-group-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flynn.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://flynn.com/news/
- group: auth
  href: https://artifacts.apis.io/flynn-group/security/flynn-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flynn-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flynn-group/security/flynn-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flynn-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flynn.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI or other machine‑readable contract found at the provider's API host.
  evidence:
  - status: 0
    url: https://api.flynn.com/openapi.json
  - status: 0
    url: https://api.flynn.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Flynn Group is a premier franchise operator managing a portfolio of well‑known restaurant and fitness brands, including Applebee’s, Taco Bell, Panera, Arby’s, Pizza Hut, Wendy’s, Planet Fitness, and 7Brew. Operating across 44 U.S. states and three countries, the company supports thousands of locations, delivering billions in annual revenue while focusing on people, customers, and sustainable growth.
layout: provider
modified: '2026-12-01'
name: Flynn Group
nav: Providers
network: true
overview: Flynn Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Franchise, Restaurant, Fitness, and Brands.
random_paper: 33
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 7.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.7
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flynn-group/flynn-group-2026-12-08T210236.png
security:
- kind: domain-security
  name: Flynn Group Domain Security
  slug: flynn-group-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Flynn Group Vulnerability Disclosure
  slug: flynn-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flynn-group
tags:
- Company
- Franchise
- Restaurant
- Fitness
- Brands
website: https://flynn.com
---
