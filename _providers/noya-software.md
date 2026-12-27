---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: three_quarters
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL schema published by Noya's own open-source noya-graphql-server package in the noya-app/noya SDK monorepo (noya-app is linked as the GitHub organization from www.noya.io). The schema exposes qu
  name: Noya GraphQL Server
  slug: noya-graphql-server
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/noya-software/plans/noya-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noya-software-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/noya-software/cli/noya-software-cli.yml
  title: ''
  type: CLI
  url: cli/noya-software-cli.yml
- group: auth
  href: https://artifacts.apis.io/noya-software/authentication/noya-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noya-software-authentication.yml
- group: other
  href: https://artifacts.apis.io/noya-software/hosts/noya-software-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noya-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/noya-software/vendors/noya-software-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/noya-software-vendors.yml
- group: build
  href: https://artifacts.apis.io/noya-software/packages/noya-software-packages.yml
  title: ''
  type: SDKs
  url: packages/noya-software-packages.yml
- group: build
  href: https://artifacts.apis.io/noya-software/packages/noya-software-packages.yml
  title: ''
  type: Packages
  url: packages/noya-software-packages.yml
- group: auth
  href: https://artifacts.apis.io/noya-software/security/noya-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noya-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.noya.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.noya.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.noya.io/posts
- group: commercial
  title: ''
  type: Pricing
  url: https://www.noya.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.noya.io/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noya.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noya.io/legal/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/noya-app
created: '2026-12-23'
description: Noya Software, Inc. is a Y Combinator-backed startup building an open platform of connected creative apps for design and development teams. Its workspace bundles modular tools such as Page, Drive, Pattern, Design tokens, Whiteboard, Pipeline, Web editor and Component, with real-time collaboration, embedded file editing, an in-product AI assistant, one-click site publishing and third-party sync, aimed at letting domain-expert tool creators compose their own software without rebuilding backend infrastructure.
image: https://www.noya.io/homepage-card.png
layout: provider
modified: '2026-12-25'
name: Noya Software
nav: Providers
network: true
overview: 'Noya Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design Tools, Collaboration, Design Tokens, and Design Systems.


  Noya Software''s developer surface includes CLI, authentication, documentation, engineering blog, pricing, signup flow, and 10 more developer resources.'
plans:
- name: Noya Software Plans Pricing
  plan_count: 3
  slug: noya-software-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 35.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Noya Software Authentication
  slug: noya-software-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Noya Software Domain Security
  slug: noya-software-domain-security
  summary_line: TLSv1.3
slug: noya-software
tags:
- Company
- Design Tools
- Collaboration
- Design Tokens
- Design Systems
- Creative Software
- Composable Apps
- Workspace
- Y Combinator
website: https://www.noya.io
---
