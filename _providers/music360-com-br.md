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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Music360 provides a SaaS platform for music industry operations, but no public machine‑readable API contract was found.
  name: Music360 API
  slug: music360-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/music360-com-br/security/music360-com-br-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/music360-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/music360-com-br/well-known/music360-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/music360-com-br-security.txt
- group: auth
  href: https://artifacts.apis.io/music360-com-br/well-known/music360-com-br-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/music360-com-br-app-security.txt
- group: agent
  href: https://artifacts.apis.io/music360-com-br/well-known/music360-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/music360-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/music360-com-br/hosts/music360-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/music360-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/music360-com-br/vendors/music360-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/music360-com-br-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://music360.com.br/terms
- group: operate
  title: ''
  type: Support
  url: https://music360.com.br/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://music360.com.br/privacy
- group: start
  title: ''
  type: Login
  url: https://app.music360.com.br/login
- group: auth
  href: https://artifacts.apis.io/music360-com-br/security/music360-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/music360-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/music360-com-br/security/music360-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/music360-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://music360.com.br/
coverage:
  checked: '2026-11-20'
  detail: Documentation pages return HTML shells and no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC contracts were found.
  evidence:
  - status: 200
    url: https://music360.com.br/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Music360 is a Brazilian SaaS platform that centralizes musical operations in a single base. It connects musical catalogs, releases, shows, and integrates with Outlook and Google calendars. The service offers AI-powered contract management, digital presence tools, fanbase engagement, and operational workflow automation for artists, labels, and venues, aiming to streamline the entire music industry workflow.
layout: provider
modified: '2026-11-18'
name: Music360
nav: Providers
network: true
overview: 'Music360 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Software-as-a-Service, Entertainment, and Brazil.


  Music360''s developer surface includes support and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Music360 Domain Security
  slug: music360-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Music360 Vulnerability Disclosure
  slug: music360-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: music360-com-br
tags:
- Company
- Music
- Software-as-a-Service
- Entertainment
- Brazil
website: https://music360.com.br/
---
