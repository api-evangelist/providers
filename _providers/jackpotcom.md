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
  href: https://artifacts.apis.io/jackpotcom/hosts/jackpotcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jackpotcom-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jackpot.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jackpot.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.jackpot.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.jackpot.com/blog
- group: auth
  href: https://artifacts.apis.io/jackpotcom/security/jackpotcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jackpotcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jackpot.com
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.jackpot.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Jackpot.com is a licensed lottery courier service that enables players to order official lottery tickets and scratch‑off games online. The platform digitizes the lottery experience, offering Powerball, Mega Millions, state games, and instant tickets through a mobile app and website, delivering tickets securely and providing scanned copies for winners. It partners with state lotteries to fund education and public programs while ensuring safe, responsible gaming.
image: https://jackpotcom-res.cloudinary.com/image/upload/v1740174620/US/acquisition/mobile-preview-image.webp
layout: provider
modified: '2026-12-04'
name: Jackpot.com
nav: Providers
network: true
overview: 'Jackpot.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lottery, Gaming, Mobile App, and Online Service.


  Jackpot.com''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jackpotcom/jackpotcom-2026-12-08T221526.png
security:
- kind: domain-security
  name: Jackpot.com Domain Security
  slug: jackpotcom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jackpotcom
tags:
- Company
- Lottery
- Gaming
- Mobile App
- Online Service
website: https://www.jackpot.com
---
