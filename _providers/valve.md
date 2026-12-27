---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Steamworks Web API provides access to Steam platform services for developers.
  name: Steamworks Web API
  slug: steamworks-web-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/valve/authentication/valve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valve-authentication.yml
- group: other
  href: https://artifacts.apis.io/valve/hosts/valve-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/valve-hosts.yml
- group: build
  href: https://artifacts.apis.io/valve/packages/valve-packages.yml
  title: ''
  type: SDKs
  url: packages/valve-packages.yml
- group: build
  href: https://artifacts.apis.io/valve/packages/valve-packages.yml
  title: ''
  type: Packages
  url: packages/valve-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.valvesoftware.com/en/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.valvesoftware.com/en/press/inquiries
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.valvesoftware.com/.within.website/?redir=https://developer.valvesoftware.com/wiki/Main_Page
- group: start
  title: ''
  type: GettingStarted
  url: https://partner.steamgames.com/doc/gettingstarted
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ValveSoftware
- group: auth
  href: https://artifacts.apis.io/valve/security/valve-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/valve-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/valve/security/valve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valvesoftware.com
- group: docs
  title: ''
  type: Documentation
  url: https://partner.steamgames.com/doc/home
coverage:
  checked: '2026-12-25'
  detail: Steamworks documentation provides only HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 302
    url: https://partner.steamgames.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Valve Corporation is a privately held American video game developer, publisher, and digital distribution company. Known for iconic franchises such as Half-Life, Portal, Counter-Strike, and Dota, Valve also operates Steam, the leading PC gaming platform, and creates hardware like the Steam Deck and Valve Index. The company emphasizes flat organizational structure and innovative technology, delivering games and services to millions worldwide.
layout: provider
modified: '2026-12-24'
name: Valve
nav: Providers
network: true
overview: 'Valve is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Software, Digital Distribution, and Hardware.


  Valve''s developer surface includes authentication, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Valve Authentication
  slug: valve-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Valve Domain Security
  slug: valve-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Valve Vulnerability Disclosure
  slug: valve-vulnerability-disclosure
  summary_line: Hackerone
slug: valve
tags:
- Company
- Gaming
- Software
- Digital Distribution
- Hardware
website: https://valvesoftware.com
---
