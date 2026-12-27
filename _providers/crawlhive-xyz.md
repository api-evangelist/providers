---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CrawlHive Agentic Access
  operation_count: 6
  slug: crawlhive-xyz-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://crawlhive.xyz/api/brain/v1
  baseurl_source: declared
  description: The Dev API from CrawlHive — 1 operation(s) for dev.
  name: CrawlHive Dev API
  slug: crawlhive-xyz-dev-api
- baseURL: https://crawlhive.xyz/api/brain/v1
  baseurl_source: declared
  description: The Operator API from CrawlHive — 1 operation(s) for operator.
  name: CrawlHive Operator API
  slug: crawlhive-xyz-operator-api
- baseURL: https://crawlhive.xyz/api/brain/v1
  baseurl_source: declared
  description: The Token API from CrawlHive — 1 operation(s) for token.
  name: CrawlHive Token API
  slug: crawlhive-xyz-token-api
- baseURL: https://crawlhive.xyz/api/brain/v1
  baseurl_source: declared
  description: The Track API from CrawlHive — 1 operation(s) for track.
  name: CrawlHive Track API
  slug: crawlhive-xyz-track-api
- baseURL: https://crawlhive.xyz/api/brain/v1
  baseurl_source: declared
  description: The Wallet API from CrawlHive — 1 operation(s) for wallet.
  name: CrawlHive Wallet API
  slug: crawlhive-xyz-wallet-api
- baseURL: https://crawlhive.xyz/api/brain/v1
  baseurl_source: declared
  description: The Wallets API from CrawlHive — 1 operation(s) for wallets.
  name: CrawlHive Wallets API
  slug: crawlhive-xyz-wallets-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/crawlhive-xyz/capabilities/crawlhive-xyz-capability-edges.yml
  title: CrawlHive Business Capability Map
  type: CapabilityMap
  url: capabilities/crawlhive-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crawlhive-xyz/agentic-access/crawlhive-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crawlhive-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/crawlhive-xyz/rate-limits/crawlhive-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlhive-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlhive-xyz/plans/crawlhive-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlhive-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawlhive-xyz/rules/crawlhive-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/crawlhive-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/crawlhive-xyz/json-ld/crawlhive-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crawlhive-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/crawlhive-xyz/vocabulary/crawlhive-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crawlhive-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crawlhive-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crawlhive-xyz/data-model/crawlhive-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crawlhive-xyz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/crawlhive-xyz/changelog/crawlhive-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawlhive-xyz-changelog.yml
- group: design
  href: https://artifacts.apis.io/crawlhive-xyz/conventions/crawlhive-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawlhive-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/crawlhive-xyz/lifecycle/crawlhive-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawlhive-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlhive-xyz/errors/crawlhive-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlhive-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crawlhive-xyz/conformance/crawlhive-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlhive-xyz-conformance.yml
- group: other
  href: https://artifacts.apis.io/crawlhive-xyz/overlays/crawlhive-xyz-brain-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crawlhive-xyz-brain-overlay.yaml
- group: build
  href: https://artifacts.apis.io/crawlhive-xyz/mcp/crawlhive-xyz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crawlhive-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crawlhive-xyz/mcp/crawlhive-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawlhive-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/crawlhive-xyz/hosts/crawlhive-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawlhive-xyz-hosts.yml
- group: build
  href: https://artifacts.apis.io/crawlhive-xyz/integrations/crawlhive-xyz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crawlhive-xyz-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/crawlhive-xyz/authentication/crawlhive-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlhive-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crawlhive-xyz/security/crawlhive-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlhive-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlhive.xyz/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/h100envy/crawl-hive
- group: docs
  title: ''
  type: Documentation
  url: https://crawlhive.xyz/brain
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/h100envy/crawlhive-brain
- group: commercial
  title: ''
  type: Pricing
  url: https://crawlhive.xyz/pricing
- group: operate
  title: ''
  type: Support
  url: https://t.me/crawlhive
- group: other
  title: ''
  type: X
  url: https://x.com/crawlhivexyz
- group: build
  title: ''
  type: BrowserExtension
  url: https://chromewebstore.google.com/detail/crawlhive-memecoin-safety/fockphbbbdmefepkngelchjnhnfdkmnm
created: '2026-11-04'
description: CrawlHive is an open-source (MIT) memecoin safety scanner and 'swarm' of user-owned crawlers for Solana, BNB Chain, Base and Robinhood Chain. It scans tokens for bundles, snipers, linked operators, bubble maps, LP locks and dev history, keeps an onchain track record of its verdicts, and adds a Larpcheck second opinion. It is delivered as a website, a Telegram bot (@crawlhivebot), a Chrome extension, a remote MCP server (https://crawlhive.xyz/mcp), an A2A agent, x402 pay-per-call scans and the CrawlHive Brain wallet/dev/token reputation API. Scanning is free; the $CRAWLHIVE token unlocks higher tiers.
image: https://raw.githubusercontent.com/h100envy/crawl-hive/HEAD/docs/images/banner.png
json_schemas:
- name: BatchReport
  property_count: 6
  slug: crawlhive-xyz-batch-report
- name: DevReport
  property_count: 8
  slug: crawlhive-xyz-dev-report
- name: OperatorReport
  property_count: 14
  slug: crawlhive-xyz-operator-report
- name: TokenReport
  property_count: 8
  slug: crawlhive-xyz-token-report
- name: TrackReport
  property_count: 6
  slug: crawlhive-xyz-track-report
- name: WalletReport
  property_count: 13
  slug: crawlhive-xyz-wallet-report
jsonld:
- class_count: 12
  name: Crawlhive Xyz Context
  property_count: 60
  slug: crawlhive-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at crawlhive.xyz over streamable HTTP requiring OAuth; 11 tools listed.
  name: CrawlHive MCP Server
  slug: crawlhive
modified: '2026-11-04'
name: CrawlHive
nav: Providers
network: true
overview: 'CrawlHive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Dev API, Operator API, Token API, and 3 more. Tagged areas include Company, Cryptocurrency, Memecoin, Solana, and Security Scanning.


  The CrawlHive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CrawlHive''s developer surface includes changelog, authentication, documentation, pricing, support, and 24 more developer resources.'
plans:
- name: CrawlHive Plans Pricing
  plan_count: 6
  slug: crawlhive-xyz-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 12
  name: CrawlHive Rate Limits
  slug: crawlhive-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CrawlHive API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: crawlhive-xyz-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.89
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 68.5
    developer_ergonomics: 22.7
    discoverability: 68.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CrawlHive Authentication
  slug: crawlhive-xyz-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: CrawlHive Domain Security
  slug: crawlhive-xyz-domain-security
  summary_line: no transport/DNS hardening detected
skill_count: 2
skills:
- name: investigate-a-wallet
  slug: crawlhive-xyz-investigate-a-wallet
  url: https://artifacts.apis.io/crawlhive-xyz/skills/crawlhive-xyz-investigate-a-wallet.md
- name: vet-a-memecoin
  slug: crawlhive-xyz-vet-a-memecoin
  url: https://artifacts.apis.io/crawlhive-xyz/skills/crawlhive-xyz-vet-a-memecoin.md
slug: crawlhive-xyz
tags:
- Company
- Cryptocurrency
- Memecoin
- Solana
- Security Scanning
- Web3
- MCP
- x402
- Telegram Bot
- Blockchain
website: https://crawlhive.xyz/
---
