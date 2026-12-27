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
  href: https://artifacts.apis.io/skillz/llms/skillz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillz-llms.txt
- group: other
  href: https://artifacts.apis.io/skillz/hosts/skillz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skillz-hosts.yml
- group: other
  href: https://artifacts.apis.io/skillz/vendors/skillz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skillz-vendors.yml
- group: build
  href: https://artifacts.apis.io/skillz/packages/skillz-packages.yml
  title: ''
  type: SDKs
  url: packages/skillz-packages.yml
- group: build
  href: https://artifacts.apis.io/skillz/packages/skillz-packages.yml
  title: ''
  type: Packages
  url: packages/skillz-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skillz.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.skillz.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.skillz.com/docs/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.skillz.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skillz.com/docs/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://developer.skillz.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skillz
- group: auth
  href: https://artifacts.apis.io/skillz/security/skillz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skillz.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://docs.skillz.com/mcp
  - status: 200
    url: https://www.skillz.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Skillz is a mobile gaming platform founded in 2012 that enables developers to integrate competitive esports experiences into their games. The company provides APIs for player onboarding, matchmaking, leaderboards, in‑game tournaments, and monetization tools, allowing developers to launch skill‑based multiplayer titles across iOS, Android, and web. Skillz also offers a developer portal, documentation, SDKs, and support resources to help creators build and scale competitive gaming experiences.
image: https://www.skillz.com/wp-content/uploads/Skillz_Logo_Horizontal-01-2-e1705712943861.png
layout: provider
modified: '2026-12-21'
name: Skillz
nav: Providers
network: true
overview: 'Skillz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Esports, Mobile, Developer Platform, and Competitions.


  Skillz''s developer surface includes changelog, engineering blog, API reference, documentation, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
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
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skillz Domain Security
  slug: skillz-domain-security
  summary_line: TLSv1.2 · DMARC
slug: skillz
tags:
- Gaming
- Esports
- Mobile
- Developer Platform
- Competitions
website: https://www.skillz.com
---
