---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The CyberConnect GraphQL Indexer API provides precise and flexible queries for social graph data. Developers can query address identities, follower and following lists, social connections between addr
  name: CyberConnect GraphQL API
  slug: cyberconnect-graphql-api
- description: The CyberConnect JavaScript SDK provides connect and disconnect (follow and unfollow) functions for writing social graph connection data. It encapsulates complex authentication logic with Ceramic Netw
  name: CyberConnect JavaScript SDK
  slug: cyberconnect-javascript-sdk
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/cyberconnect/security/cyberconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cyber.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cyber.co/
- group: docs
  title: ''
  type: LegacyDocumentation
  url: https://cyberconnect-docs-v2.vercel.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cyberconnecthq
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/cyberconnect
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/CyberConnectHQ
- group: company
  title: ''
  type: Blog
  url: https://cyber.co/blog
- group: other
  title: ''
  type: StarterRepository
  url: https://github.com/cyberconnecthq/cyberconnect-starter
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyber.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyber.co/privacy
- group: operate
  title: ''
  type: Forums
  url: https://forum.cyberconnect.me
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/cyberconnect/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/cyberconnect/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/cyberconnect/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: CyberConnect is a Web3 social graph protocol that enables developers to build decentralized social applications. It provides GraphQL and SDK-based APIs for accessing social graphs, profiles, followers, connections, and recommendation data across Ethereum and Solana networks. The protocol stores user-generated social data in a decentralized manner, allowing users to truly own their identities, content, and connections.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: The CyberConnect GraphQL API is the primary interface for the CyberConnect Web3 social graph protocol. It exposes a comprehensive set of queries and mutations for interacting with decentralized social
  name: CyberConnect GraphQL API
  slug: cyberconnect-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cyberconnect.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: CyberConnect
nav: Providers
network: true
overview: 'CyberConnect is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including GraphQL API, and 1 more. Tagged areas include Web3, Social Graph, Decentralized, GraphQL, and Blockchain.


  The CyberConnect catalog on APIs.io includes 1 JSON-LD context.


  CyberConnect''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 39
rate_limits:
- limit_count: 3
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 25.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 46.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 24.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyberconnect/cyberconnect-2026-06-20T175407.png
security:
- kind: domain-security
  name: CyberConnect Domain Security
  slug: cyberconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cyberconnect
tags:
- Web3
- Social Graph
- Decentralized
- GraphQL
- Blockchain
- Social Network
- Identity
website: https://cyber.co/
---
