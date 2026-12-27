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
- description: API documentation not publicly available; no machine-readable contract discovered.
  name: Pour Picks API
  slug: pour-picks-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pourpicks-app/llms/pourpicks-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pourpicks-app-llms.txt
- group: other
  href: https://artifacts.apis.io/pourpicks-app/hosts/pourpicks-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pourpicks-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pourpicks-app/vendors/pourpicks-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pourpicks-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pourpicks-app/security/pourpicks-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pourpicks-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pourpicks.app/
- group: operate
  title: ''
  type: Support
  url: https://pourpicks.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pourpicks.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pourpicks.app/terms
- group: company
  title: ''
  type: Press
  url: https://pourpicks.app/press
- group: company
  title: ''
  type: About
  url: https://pourpicks.app/about
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec found on api.pourpicks.app despite probing known paths.
  evidence:
  - status: 0
    url: https://api.pourpicks.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pour Picks is an iOS app for adult bourbon collectors that lets users catalog their bottle collection, scan labels with AI, track the value of their cellar, and keep a private tasting journal. Operated by Timberline Ventures LLC, the app emphasizes privacy, no ads, and user‑controlled data, offering a free tier and a paid Cask Club subscription for advanced features.
image: https://pourpicks.app/icon.png
layout: provider
modified: '2026-11-21'
name: Pour Picks
nav: Providers
network: true
overview: 'Pour Picks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bourbon, iOS, Collectibles, Artificial Intelligence, and Privacy.


  Pour Picks'' developer surface includes support and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pour Picks Domain Security
  slug: pourpicks-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pourpicks-app
tags:
- Bourbon
- iOS
- Collectibles
- Artificial Intelligence
- Privacy
website: https://pourpicks.app/
---
