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
- description: Public API documentation for Gains.com, a social casino platform.
  name: Gains.com API
  slug: gainscom-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gainscom/llms/gainscom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gainscom-llms.txt
- group: auth
  href: https://artifacts.apis.io/gainscom/well-known/gainscom-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gainscom-help-security.txt
- group: agent
  href: https://artifacts.apis.io/gainscom/well-known/gainscom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gainscom-well-known.yml
- group: other
  href: https://artifacts.apis.io/gainscom/hosts/gainscom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gainscom-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.gains.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://help.gains.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/gainscom/security/gainscom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gainscom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gains.com/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://help.gains.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gains.com is a social casino platform offering a variety of casino games in a virtual environment. Users can play slots, table games, and other gambling experiences, earning virtual currency and participating in social features such as leaderboards and friend challenges. The service emphasizes responsible gaming, providing tools for users to set limits and manage their activity. Gains.com operates as a publicly accessible web application, integrating modern web technologies and offering a mobile-friendly experience.
image: https://storage.googleapis.com/cdn.ripabet.com/seo/lobby.webp
layout: provider
modified: '2026-12-02'
name: Gains.com
nav: Providers
network: true
overview: 'Gains.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Social Casino, Entertainment, Online Gaming, and Virtual Currency.


  Gains.com''s developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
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
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gainscom/gainscom-2026-12-08T211253.png
security:
- kind: domain-security
  name: Gains.com Domain Security
  slug: gainscom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gainscom
tags:
- Gaming
- Social Casino
- Entertainment
- Online Gaming
- Virtual Currency
website: https://gains.com/
---
