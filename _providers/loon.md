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
- description: API reference for Loon platform (no public machine‑readable spec found).
  name: Loon API
  slug: loon-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/loon/packages/loon-packages.yml
  title: ''
  type: SDKs
  url: packages/loon-packages.yml
- group: build
  href: https://artifacts.apis.io/loon/packages/loon-packages.yml
  title: ''
  type: Packages
  url: packages/loon-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: auth
  href: https://artifacts.apis.io/loon/well-known/loon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loon-security.txt
- group: agent
  href: https://artifacts.apis.io/loon/well-known/loon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loon-well-known.yml
- group: other
  href: https://artifacts.apis.io/loon/hosts/loon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loon-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://x.company/press/
- group: company
  title: ''
  type: Blog
  url: https://x.company/blog/
- group: auth
  href: https://artifacts.apis.io/loon/security/loon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loon/security/loon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x.company/projects/loon/
- group: other
  title: ''
  type: Image
  url: https://lh3.googleusercontent.com/EiFMMH8jmdWlrYbXTNavuhzKp8kGp5N-_3I2VcD1GhC9e13KV9K415xixdI8vF2x1JwVZNoAaN5xdqZk4WHIrWxiEP5ksDTOUJnTzQ=e365-pa-nu-w1200
coverage:
  checked: '2026-12-06'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract discovered on the provider's documented site.
  evidence:
  - status: 404
    url: https://x.company/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Loon was Google X’s moonshot project aimed at delivering internet connectivity to billions of people using stratospheric balloons. The initiative explored high‑altitude balloon networks to provide broadband service in remote and underserved regions, advancing research in atmospheric engineering, networking, and sustainable connectivity solutions.
image: https://lh3.googleusercontent.com/EiFMMH8jmdWlrYbXTNavuhzKp8kGp5N-_3I2VcD1GhC9e13KV9K415xixdI8vF2x1JwVZNoAaN5xdqZk4WHIrWxiEP5ksDTOUJnTzQ=e365-pa-nu-w1200
layout: provider
modified: '2026-12-06'
name: Loon
nav: Providers
network: true
overview: 'Loon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Moonshot, Connectivity, Balloon, and Internet.


  Loon''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 10.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.13
  coverage:
    artifact_dirs: 8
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
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loon/loon-2026-12-08T225305.png
security:
- kind: domain-security
  name: Loon Domain Security
  slug: loon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Loon Vulnerability Disclosure
  slug: loon-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loon
tags:
- Company
- Moonshot
- Connectivity
- Balloon
- Internet
website: https://x.company/projects/loon/
---
