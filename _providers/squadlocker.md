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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint for SquadLocker services
  name: SquadLocker GraphQL API
  slug: squadlocker-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/squadlocker/llms/squadlocker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/squadlocker-llms.txt
- group: agent
  href: https://artifacts.apis.io/squadlocker/well-known/squadlocker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/squadlocker-well-known.yml
- group: other
  href: https://artifacts.apis.io/squadlocker/hosts/squadlocker-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/squadlocker-hosts.yml
- group: other
  href: https://artifacts.apis.io/squadlocker/vendors/squadlocker-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/squadlocker-vendors.yml
- group: build
  href: https://artifacts.apis.io/squadlocker/packages/squadlocker-packages.yml
  title: ''
  type: SDKs
  url: packages/squadlocker-packages.yml
- group: build
  href: https://artifacts.apis.io/squadlocker/packages/squadlocker-packages.yml
  title: ''
  type: Packages
  url: packages/squadlocker-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.squadlocker.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.squadlocker.com/privacy-policy-sl?hsLang=hi
- group: docs
  title: ''
  type: Documentation
  url: https://www.squadlocker.com/guides/holiday-gift-guide
- group: company
  title: ''
  type: Blog
  url: https://www.squadlocker.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/squadlocker
- group: auth
  href: https://artifacts.apis.io/squadlocker/security/squadlocker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squadlocker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.squadlocker.com/
coverage:
  checked: '2026-12-22'
  detail: GraphQL endpoint returns JSON errors without providing a machine‑readable schema and no OpenAPI spec is published.
  evidence:
  - status: 200
    url: https://squadstudio.squadlocker.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: SquadLocker provides team uniform and spirit wear solutions for sports organizations, schools, and leagues across the United States. Their platform offers custom design, quick turnaround, and logistics support, enabling teams to outfit players and fans efficiently. With a focus on quality, customer service, and a wide product range, SquadLocker serves as a leading supplier in the team apparel market.
layout: provider
modified: '2026-12-22'
name: SquadLocker
nav: Providers
network: true
overview: 'SquadLocker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Uniforms, Sports, E-Commerce, Custom Apparel, and Team Gear.


  SquadLocker''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SquadLocker Domain Security
  slug: squadlocker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: squadlocker
tags:
- Uniforms
- Sports
- E-Commerce
- Custom Apparel
- Team Gear
website: https://www.squadlocker.com/
---
