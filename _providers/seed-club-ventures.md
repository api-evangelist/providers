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
  href: https://artifacts.apis.io/seed-club-ventures/hosts/seed-club-ventures-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seed-club-ventures-hosts.yml
- group: other
  href: https://artifacts.apis.io/seed-club-ventures/vendors/seed-club-ventures-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seed-club-ventures-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seed-club-ventures/security/seed-club-ventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seed-club-ventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seedclub.ventures
- group: company
  title: ''
  type: Blog
  url: https://seedclub.ventures/weblog
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/seedclubvc
coverage:
  checked: '2026-12-23'
  detail: seedclub.ventures describes Seed Club Ventures as a Venture DAO investing in web3/community founders; its site serves only Home, Network (portfolio) and Weblog pages, and /docs, /api, robots.txt, sitemap.xml and llms.txt all return 404, with no contract found on seedclub.ventures or api.seedclub.ventures.
  evidence:
  - status: 200
    url: https://seedclub.ventures
  - status: 200
    url: https://seedclub.ventures/network
  - status: 404
    url: https://seedclub.ventures/docs
  - status: 404
    url: https://seedclub.ventures/api
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Seed Club Ventures is a Venture DAO backing early-stage founders building at the intersection of web3 and community. Launched in partnership with Seed Club, a network for builders at the intersection of crypto, culture and community, it pools a membership of innovators and investors in crypto to support portfolio projects (including Guild.xyz, Coordinape, Metalabel, Molecule and Stability AI) with community, product, partnership and user-acquisition guidance, with a stated mission to build a community-owned internet. It is an investment fund and publishes no public API.
image: https://scv-seed-club.vercel.app/seedling-square.png
layout: provider
modified: '2026-12-23'
name: Seed Club Ventures
nav: Providers
network: true
overview: 'Seed Club Ventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, DAO, Web3, and Cryptocurrency.


  Seed Club Ventures'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seed Club Ventures Domain Security
  slug: seed-club-ventures-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seed-club-ventures
tags:
- Company
- Venture Capital
- DAO
- Web3
- Cryptocurrency
- Community
website: https://seedclub.ventures
---
