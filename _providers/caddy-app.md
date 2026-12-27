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
- group: agent
  href: https://artifacts.apis.io/caddy-app/llms/caddy-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caddy-app-llms.txt
- group: other
  href: https://artifacts.apis.io/caddy-app/hosts/caddy-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caddy-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/caddy-app/packages/caddy-app-packages.yml
  title: ''
  type: SDKs
  url: packages/caddy-app-packages.yml
- group: build
  href: https://artifacts.apis.io/caddy-app/packages/caddy-app-packages.yml
  title: ''
  type: Packages
  url: packages/caddy-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caddy.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caddy.app/privacy
- group: start
  title: ''
  type: Login
  url: https://caddy.app/login
- group: company
  title: ''
  type: Blog
  url: https://caddy.app/blog
- group: auth
  href: https://artifacts.apis.io/caddy-app/security/caddy-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caddy-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caddy.app/
coverage:
  checked: '2026-12-13'
  detail: Documentation provides API details but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://caddyserver.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Caddy is a modern web server and reverse proxy that provides automatic HTTPS, robust configuration, and extensible plugins. Founded as a startup backed by Y Combinator, Caddy offers a user-friendly interface and powerful features for developers and enterprises. It powers many websites with its secure, high-performance architecture and continues to evolve with an active open-source community.
layout: provider
modified: '2026-12-13'
name: Caddy
nav: Providers
network: true
overview: 'Caddy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Caddy''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Caddy Domain Security
  slug: caddy-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caddy-app
tags:
- Company
website: https://caddy.app/
---
