---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public HTTP API for Antpool, Bitmain's Bitcoin mining pool. Account operators can read account balance, account and worker hashrate, worker lists, payment history, and pool statistics. All private int
  name: Antpool API
  slug: antpool-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bitmain.com/news/
- group: company
  title: ''
  type: Website
  url: https://bitmain.com
- group: operate
  title: ''
  type: Support
  url: https://support.bitmain.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitmaintech
- group: docs
  title: ''
  type: Documentation
  url: https://www.antpool.com/userApiGuide
- group: docs
  title: ''
  type: APIReference
  url: https://www.antpool.com/userApiGuide
- group: auth
  href: https://artifacts.apis.io/bitmain/authentication/bitmain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitmain-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitmain/conventions/bitmain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitmain-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bitmain/rate-limits/bitmain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitmain-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/bitmain/security/bitmain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitmain-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bitmain/llms/bitmain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitmain-llms.txt
created: '2026-07-17'
description: Bitmain Technologies is a Beijing-based designer and manufacturer of ASIC cryptocurrency-mining hardware, best known for its Antminer line of Bitcoin (SHA-256) and other proof-of-work miners. Bitmain also operates Antpool, one of the world's largest Bitcoin mining pools, which exposes a public HTTP API that lets account operators programmatically read account balances, account and worker hashrate, worker lists, payment history, and pool-wide statistics. The Antpool API authenticates each request with an HMAC-SHA256 signature computed from the operator's user id, API key, and an incrementing nonce, and rate-limits clients to 600 requests per 10 minutes per IP. This company was surfaced as a portfolio company of Hongshan and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitmain.png
layout: provider
modified: '2026-10-06'
name: Bitmain
nav: Providers
network: true
overview: 'Bitmain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Cryptocurrency, Bitcoin, and Mining.


  Bitmain''s developer surface includes engineering blog, support, documentation, API reference, authentication, and 6 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 1
  name: Bitmain Rate Limits
  slug: bitmain-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitmain/bitmain-2026-07-25T203159.png
security:
- kind: authentication
  name: Bitmain Authentication
  slug: bitmain-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bitmain Domain Security
  slug: bitmain-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitmain
tags:
- Company
- Technology
- Cryptocurrency
- Bitcoin
- Mining
- Mining Pool
- Hardware
- Blockchain
website: https://bitmain.com
---
