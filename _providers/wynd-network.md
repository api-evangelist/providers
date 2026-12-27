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
- group: auth
  href: https://artifacts.apis.io/wynd-network/security/wynd-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wynd-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wyndlabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://grass-foundation.gitbook.io/grass-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://grass-foundation.gitbook.io/grass-docs/introduction/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.grass.io/learn
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/getgrass
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wynd-Network
- group: start
  title: ''
  type: SignUp
  url: https://app.grass.io/register
- group: start
  title: ''
  type: Login
  url: https://app.grass.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grass.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grass.io/privacy-policy
- group: agent
  href: https://artifacts.apis.io/wynd-network/llms/wynd-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wynd-network-llms.txt
- group: build
  href: https://artifacts.apis.io/wynd-network/packages/wynd-network-packages.yml
  title: ''
  type: Packages
  url: packages/wynd-network-packages.yml
- group: design
  href: https://artifacts.apis.io/wynd-network/components/wynd-network-components.yml
  title: ''
  type: Components
  url: components/wynd-network-components.yml
- group: commercial
  href: https://artifacts.apis.io/wynd-network/terms/wynd-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wynd-network-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wynd-network/privacy/wynd-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wynd-network-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wynd-network/eligibility/wynd-network-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wynd-network-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wynd-network/data-license/wynd-network-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wynd-network-data-license.yml
created: '2026-07-17'
description: Wynd Network (now operating as Wynd Labs) is the company behind Grass, a decentralized physical infrastructure network (DePIN) on Solana that rewards users for sharing their unused internet bandwidth. The Grass Network routes and verifies web traffic through a network of nodes, routers, and validators to collect and structure public web data for AI training and business intelligence. Grass ships consumer apps and a node network rather than a public developer API; its documentation covers network architecture, the GRASS token, staking, and points.
image: https://www.grass.io/favicon/android-chrome-512x512.png
layout: provider
modified: '2026-07-21'
name: Wynd Network
nav: Providers
network: true
overview: 'Wynd Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DePIN, Bandwidth, Web Scraping, and AI Training Data.


  Wynd Network''s developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wynd-network/wynd-network-2026-09-02T171030.png
security:
- kind: domain-security
  name: Wynd Network Domain Security
  slug: wynd-network-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wynd-network
tags:
- Company
- DePIN
- Bandwidth
- Web Scraping
- AI Training Data
- Cryptocurrency
- Solana
website: https://wyndlabs.ai/
---
