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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Web3.TV platform, providing endpoints for video content and metadata.
  name: Web3.TV API
  slug: web3tv-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/web3-tv/llms/web3-tv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/web3-tv-llms.txt
- group: agent
  href: https://artifacts.apis.io/web3-tv/well-known/web3-tv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/web3-tv-well-known.yml
- group: other
  href: https://artifacts.apis.io/web3-tv/hosts/web3-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/web3-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/web3-tv/vendors/web3-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/web3-tv-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://web3.tv/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://web3.tv/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://web3.tv/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://web3.tv/developer
- group: auth
  href: https://artifacts.apis.io/web3-tv/security/web3-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/web3-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://web3.tv/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.web3.tv/mcp
  - status: 200
    url: https://web3.tv/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Web3.TV is a media platform focused on blockchain, AI, cryptocurrency and decentralized video content. It hosts a variety of shows, interviews and educational videos featuring industry experts, creators and enthusiasts. The site provides streaming of original series, short clips, and community-driven channels covering topics such as crypto investing, blockchain technology, AI developments, and the future of decentralized media.
image: https://web3.tv/web3tv-og-image.jpg
layout: provider
modified: '2026-11-28'
name: Web3.TV
nav: Providers
network: true
overview: Web3.TV is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Blockchain, Cryptocurrency, Decentralized, and Video.
random_paper: 8
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Web3.TV Domain Security
  slug: web3-tv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: web3-tv
tags:
- Media
- Blockchain
- Cryptocurrency
- Decentralized
- Video
website: https://web3.tv/
---
