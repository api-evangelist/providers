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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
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
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GridPlus provides developer APIs for interacting with Lattice hardware wallets and SafeCards, documented in their knowledge base.
  name: GridPlus API
  slug: gridplus-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gridplus/llms/gridplus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridplus-llms.txt
- group: agent
  href: https://artifacts.apis.io/gridplus/well-known/gridplus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gridplus-well-known.yml
- group: other
  href: https://artifacts.apis.io/gridplus/hosts/gridplus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridplus-hosts.yml
- group: other
  href: https://artifacts.apis.io/gridplus/vendors/gridplus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gridplus-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gridplus.io/setup/lattice1
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gridplus.io\
- group: auth
  href: https://artifacts.apis.io/gridplus/security/gridplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridplus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridplus.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gridplus.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gridplus.io/
- group: company
  title: ''
  type: Blog
  url: https://gridplus.io/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GridPlus
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gridplus.io/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gridplus.io/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://gridplus.io/pages/faqs
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://gridplus.io/api/graphql
  - status: null
    url: https://gridplus.io/api/mcp
  - status: 401
    url: https://affiliate.gridplus.io/mcp
  - status: 200
    url: https://gridplus.io/
  reason: partner-login
  state: gated
created: '2026-11-16'
description: GridPlus designs and manufactures hardware wallets and crypto security solutions, including the Lattice1 hardware wallet and SafeCards. Their platform offers secure storage, transaction signing, and integration tools for developers, with extensive documentation and open-source resources. The company focuses on user-friendly security, supporting a wide range of digital assets and providing developer APIs for wallet interactions and blockchain integration.
image: http://gridplus.io/cdn/shop/files/gp_social.png?v=1694419940
layout: provider
modified: '2026-11-16'
name: GridPlus
nav: Providers
network: true
overview: 'GridPlus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware Wallet, Crypto Security, Developer Tools, and Blockchain.


  GridPlus'' developer surface includes getting-started guide, documentation, API reference, engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 18.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridplus/gridplus-2026-12-08T213319.png
security:
- kind: domain-security
  name: GridPlus Domain Security
  slug: gridplus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gridplus
tags:
- Company
- Hardware Wallet
- Crypto Security
- Developer Tools
- Blockchain
website: https://gridplus.io/
---
