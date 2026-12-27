---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer APIs for the KGeN Esports and Loyalty protocols — sessions, tournaments, leaderboards, wallets (KCash), rewards, and rewardable events for game developers.
  name: KGeN Economy Protocols
  slug: kgen-economy-protocols
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://kgen.io/blog
- group: company
  title: ''
  type: Website
  url: https://www.kgen.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kgen.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kgen.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kgen.io/docs/Esport%20Protocol%20V1/Tech%20integration/api-usage
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kgen.io/docs/Esport%20Protocol%20V1/Introduction
- group: company
  title: ''
  type: Blog
  url: https://kgennewsletter.substack.com
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/kgen-904054419597955164
- group: auth
  href: https://artifacts.apis.io/kgen/authentication/kgen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kgen-authentication.yml
- group: design
  href: https://artifacts.apis.io/kgen/conventions/kgen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kgen-conventions.yml
- group: design
  href: https://artifacts.apis.io/kgen/errors/kgen-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kgen-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kgen/data-model/kgen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kgen-data-model.yml
- group: start
  href: https://artifacts.apis.io/kgen/sandbox/kgen-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kgen-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/kgen/mcp/kgen-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kgen-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kgen/llms/kgen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kgen-llms.txt
- group: auth
  href: https://artifacts.apis.io/kgen/security/kgen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kgen-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kgen/well-known/kgen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kgen-well-known.yml
created: '2026-07-17'
description: KGeN (Kratos Gamer Network) is a verified-human data network powering Physical AI and Large Language Models across the Global South, and the operator of the KGeN Economy Protocols — a suite of developer APIs (Esports and Loyalty) that let game studios add leaderboard-based competitions and customizable reward systems paid in KCash, redeemable for real-world items at the Kratos Store. Server-to-server and per-user (JWT/OTP) endpoints cover sessions, tournaments, wallets, rewards, and rewardable events. Company revenue feeds $KGEN tokenomics, where every AI-data contract permanently retires token supply on-chain. Backed by Accel and Prosus Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kgen.png
layout: provider
modified: '2026-10-06'
name: KGeN
nav: Providers
network: true
overview: 'KGeN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Gaming, Esports, and Loyalty.


  KGeN''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, sandbox, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kgen/kgen-2026-07-25T223702.png
security:
- kind: authentication
  name: KGeN Authentication
  slug: kgen-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: KGeN Domain Security
  slug: kgen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kgen
tags:
- Company
- Marketplace
- Gaming
- Esports
- Loyalty
- Rewards
- Web3
- Ai Data
- Developer API
website: https://www.kgen.io/
---
