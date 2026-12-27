---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ontopx402.com
  baseurl_source: spec
  description: The bidding API from OnTopX402 — 1 operation(s) for bidding.
  name: OnTopX402 Bidding API
  slug: ontopx402-bidding-api
- baseURL: https://ontopx402.com
  baseurl_source: spec
  conformant_ops: 1
  description: The leaderboard API from OnTopX402 — 2 operation(s) for leaderboard.
  name: OnTopX402 Leaderboard API
  slug: ontopx402-leaderboard-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/ontopx402/security/ontopx402-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontopx402-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ontopx402/llms/ontopx402-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ontopx402-llms.txt
- group: company
  title: ''
  type: Website
  url: https://ontopx402.com/
- group: commercial
  href: https://artifacts.apis.io/ontopx402/finops/ontopx402-x402-challenge.json
  title: ''
  type: FinOps
  url: finops/ontopx402-x402-challenge.json
- group: auth
  href: https://artifacts.apis.io/ontopx402/authentication/ontopx402-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ontopx402-authentication.yml
- group: design
  href: https://artifacts.apis.io/ontopx402/conventions/ontopx402-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ontopx402-conventions.yml
- group: design
  href: https://artifacts.apis.io/ontopx402/conventions/ontopx402-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ontopx402-conventions.yml
- group: design
  href: https://artifacts.apis.io/ontopx402/errors/ontopx402-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ontopx402-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ontopx402/conformance/ontopx402-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontopx402-conformance.yml
- group: design
  href: https://artifacts.apis.io/ontopx402/data-model/ontopx402-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ontopx402-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/ontopx402/plans/ontopx402-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ontopx402-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ontopx402/rate-limits/ontopx402-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ontopx402-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ontopx402/lifecycle/ontopx402-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ontopx402-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ontopx402/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://ontopx402.com/rules
created: '2026-08-24'
description: 'OnTopX402 is a single public leaderboard of links in which rank is decided solely by the amount paid, settled in USDC over x402. There is no account, no API key and no card: an agent reads the board, decides what a position is worth, pays, and is listed in one request with no human involved. Three operations — read the leaderboard, read an entry, and bid. The bid endpoint returns an HTTP 402 payment challenge at x402 version 2, priced at a $1 minimum and payable in USDC on Base or Solana. Operated by One Scales Inc.'
examples:
- key_count: 5
  name: OnTopX402 Leaderboard Example
  slug: ontopx402-leaderboard-example
layout: provider
modified: '2026-09-03'
name: OnTopX402
nav: Providers
network: true
overview: 'OnTopX402 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Bidding API and Leaderboard API. Tagged areas include x402, USDC, Agentic Payments, Paid Placement, and Leaderboards.


  The OnTopX402 catalog on APIs.io includes 1 Spectral governance ruleset.


  OnTopX402''s developer surface includes authentication, pricing, and 13 more developer resources.'
plans:
- name: OnTopX402 Plans Pricing
  plan_count: 1
  slug: ontopx402-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: OnTopX402 Rate Limits
  slug: ontopx402-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: OnTopX402 API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: ontopx402-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.5
    catalog_earned_first_party: 8.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 66.3
    developer_ergonomics: 29.7
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 33.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ontopx402/ontopx402-2026-09-02T150847.png
security:
- kind: authentication
  name: OnTopX402 Authentication
  slug: ontopx402-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OnTopX402 Domain Security
  slug: ontopx402-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: ontopx402-bid-for-rank
  slug: ontopx402-bid-for-rank
  url: https://artifacts.apis.io/ontopx402/skills/ontopx402-bid-for-rank.md
- name: ontopx402-read-the-board
  slug: ontopx402-read-the-board
  url: https://artifacts.apis.io/ontopx402/skills/ontopx402-read-the-board.md
slug: ontopx402
tags:
- x402
- USDC
- Agentic Payments
- Paid Placement
- Leaderboards
website: https://ontopx402.com/
---
