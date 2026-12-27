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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ultra.tech/
- group: other
  href: https://artifacts.apis.io/ultra/hosts/ultra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ultra-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ultra/security/ultra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ultra.tech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ultra.tech/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ultraroboticsco
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Ultraroboticsco
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ultrarobotics/videos
coverage:
  checked: '2026-12-24'
  detail: Ultra Robotics sells a warehouse robot (OP1) and its Framer site carries no developer, docs or API pages, while every probed subdomain (docs., api., developer.) 302s to /auth/google, a Google sign-in for its own app.ultra.tech.
  evidence:
  - status: 200
    url: https://ultra.tech/
  - status: 200
    url: https://ultra.tech/sitemap.xml
  - status: 302
    url: https://docs.ultra.tech/
  - status: 302
    url: https://api.ultra.tech/
  - status: 404
    url: https://ultra.tech/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Ultra Robotics (Ultra Robotics Corp.) is a Y Combinator-backed applied robotics company based in Brooklyn, New York, established in 2024. It builds Operator (OP1), a stationary multi-purpose industrial AI robot that automates repetitive warehouse work such as order packaging, polybagging, sorting and kitting, installed by plugging into a standard outlet. Ultra publishes no public developer program, API documentation or machine-readable contract; its subdomains route to a Google sign-in for its own app.
image: https://framerusercontent.com/assets/V7vdI2gnDOyd5eP7Nn1oxvczQY.png
layout: provider
modified: '2026-12-24'
name: Ultra Robotics
nav: Providers
network: true
overview: 'Ultra Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse Automation, Industrial AI, and Logistics.


  Ultra Robotics'' developer surface includes documentation, YouTube channel, and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ultra Robotics Domain Security
  slug: ultra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ultra
tags:
- Company
- Robotics
- Warehouse Automation
- Industrial AI
- Logistics
- Hardware
website: https://ultra.tech
---
