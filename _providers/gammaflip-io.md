---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GammaFlip.io Agentic Access
  operation_count: 13
  slug: gammaflip-io-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.gammaflip.io/api/v1
  baseurl_source: declared
  description: The Data API from GammaFlip.io — 3 operation(s) for data.
  name: GammaFlip.io Data API
  slug: gammaflip-io-data-api
- baseURL: https://api.gammaflip.io/api/v1
  baseurl_source: declared
  description: The Discovery API from GammaFlip.io — 4 operation(s) for discovery.
  name: GammaFlip.io Discovery API
  slug: gammaflip-io-discovery-api
- baseURL: https://api.gammaflip.io/api/v1
  baseurl_source: declared
  description: The History API from GammaFlip.io — 6 operation(s) for history.
  name: GammaFlip.io History API
  slug: gammaflip-io-history-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/gammaflip-io/capabilities/gammaflip-io-capability-edges.yml
  title: GammaFlip.io Business Capability Map
  type: CapabilityMap
  url: capabilities/gammaflip-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gammaflip-io/vendors/gammaflip-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gammaflip-io-vendors.yml
- group: agent
  href: https://artifacts.apis.io/gammaflip-io/agentic-access/gammaflip-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gammaflip-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gammaflip-io/rate-limits/gammaflip-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gammaflip-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gammaflip-io/plans/gammaflip-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gammaflip-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gammaflip-io/rules/gammaflip-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gammaflip-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gammaflip-io/json-ld/gammaflip-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gammaflip-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gammaflip-io/vocabulary/gammaflip-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gammaflip-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gammaflip-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gammaflip-io/data-model/gammaflip-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gammaflip-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gammaflip-io/authentication/gammaflip-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gammaflip-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/gammaflip-io/errors/gammaflip-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gammaflip-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gammaflip-io/conformance/gammaflip-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gammaflip-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gammaflip-io/llms/gammaflip-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gammaflip-io-llms.txt
- group: other
  href: https://artifacts.apis.io/gammaflip-io/a2a/gammaflip-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gammaflip-io-a2a.yml
- group: other
  href: https://artifacts.apis.io/gammaflip-io/hosts/gammaflip-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gammaflip-io-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://gammaflip.io/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://gammaflip.io/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gammaflip.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gammaflip.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gammaflip.io/api-reference/exchanges
- group: auth
  href: https://artifacts.apis.io/gammaflip-io/security/gammaflip-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gammaflip-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gammaflip.io/
- group: company
  title: ''
  type: Blog
  url: https://gammaflip.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://gammaflip.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gammaflip.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gammaflip.io/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gammaflip.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gammaflip.io/.well-known/skills/index.json
created: '2026-11-09'
description: GammaFlip.io provides live gamma exposure (GEX) and gamma flip detection charts for cryptocurrency markets (BTC, ETH, SOL, XRP, HYPE) and US equity markets (indices, ETFs, mega‑cap stocks). It offers real‑time data, historical replay, alerts, and API access for traders, with subscription plans starting at $39 per month.
image: https://gammaflip.io/static/assets/hero-desktop-full.webp
json_schemas:
- name: DataMeta
  property_count: 17
  slug: gammaflip-io-data-meta
- name: Envelope
  property_count: 2
  slug: gammaflip-io-envelope
- name: ExpirationDetail
  property_count: 5
  slug: gammaflip-io-expiration-detail
- name: HistoryCoverageRow
  property_count: 7
  slug: gammaflip-io-history-coverage-row
- name: HistoryLevelsRow
  property_count: 35
  slug: gammaflip-io-history-levels-row
- name: HistoryMeta
  property_count: 15
  slug: gammaflip-io-history-meta
- name: HistorySnapshot
  property_count: 38
  slug: gammaflip-io-history-snapshot
- name: Levels
  property_count: 28
  slug: gammaflip-io-levels
- name: Markets
  property_count: 2
  slug: gammaflip-io-markets
jsonld:
- class_count: 11
  name: Gammaflip Io Context
  property_count: 88
  slug: gammaflip-io-context
layout: provider
modified: '2026-11-09'
name: GammaFlip.io
nav: Providers
network: true
overview: 'GammaFlip.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Data API, Discovery API, and History API. Tagged areas include Company, Finance, Cryptocurrency, Market Data, and Trading.


  The GammaFlip.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GammaFlip.io''s developer surface includes authentication, support, changelog, getting-started guide, documentation, API reference, engineering blog, and 22 more developer resources.'
plans:
- name: GammaFlip.io Plans Pricing
  plan_count: 3
  slug: gammaflip-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: GammaFlip.io Rate Limits
  slug: gammaflip-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: GammaFlip.io API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: gammaflip-io-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 53.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.63
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gammaflip-io/gammaflip-io-2026-12-08T211350.png
security:
- kind: authentication
  name: GammaFlip.io Authentication
  slug: gammaflip-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GammaFlip.io Domain Security
  slug: gammaflip-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-data
  slug: gammaflip-io-get-data
  url: https://artifacts.apis.io/gammaflip-io/skills/gammaflip-io-get-data.md
slug: gammaflip-io
tags:
- Company
- Finance
- Cryptocurrency
- Market Data
- Trading
website: https://gammaflip.io/
---
