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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.seedclub.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seedclub.xyz/seed-club-community-handbook
- group: company
  title: ''
  type: Blog
  url: https://paragraph.xyz/@seedclubhq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seedclub
- group: other
  title: ''
  type: X
  url: https://twitter.com/seedclubhq
- group: auth
  href: https://artifacts.apis.io/seedclub/security/seedclub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seedclub-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/seedclub/claude-plugin
created: '2026-07-17'
description: 'Seed Club is a web3 accelerator and community focused on consumer crypto, helping founders build "a dramatically more interesting internet" where the value created by online communities is captured by people rather than platforms. It runs a cohort-based accelerator (currently SC07: Consumer Crypto), a ventures/investment arm, and a portfolio program, alongside a broader community of builders, creators, and token communities. Seed Club operates as a community-owned organization and publishes a public Community Handbook, a blog, and open-source dApp code (Farcaster frames, crowdfunding smart contracts). It is a portfolio company of Kindred Ventures. Seed Club is a program and community brand rather than an API provider — it exposes no public developer platform, REST/GraphQL API, SDKs, or machine-readable discovery surface at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seedclub.png
layout: provider
modified: '2026-07-21'
name: Seed Club
nav: Providers
network: true
overview: 'Seed Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Cryptocurrency, Accelerator, and Community.


  Seed Club''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.76
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seedclub/seedclub-2026-09-02T154935.png
security:
- kind: domain-security
  name: Seed Club Domain Security
  slug: seedclub-domain-security
  summary_line: no transport/DNS hardening detected
slug: seedclub
tags:
- Company
- Web3
- Cryptocurrency
- Accelerator
- Community
- Venture Capital
- Consumer Crypto
- Farcaster
website: https://www.seedclub.xyz/
---
