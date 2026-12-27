---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DexTrading Agentic Access
  operation_count: 1
  slug: dextrading-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'Free, read-only remote MCP server for AI assistants (no sign-in): traders worth copying, wallet report cards, wallet comparisons, copy squads, smart-money buys and meme coin narratives, with a stdio b'
  name: DexTrading MCP Server
  slug: mcp-server
- baseURL: https://dextrading.com
  baseurl_source: declared
  description: Coin stories from DexTrading's narratives tracker
  name: DexTrading Stories API
  slug: dextrading-com-stories-api
artifact_total: 14
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://dextrading.com/perps/aster/TRUST
- group: agent
  href: https://artifacts.apis.io/dextrading-com/agentic-access/dextrading-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dextrading-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dextrading-com/rate-limits/dextrading-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dextrading-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dextrading-com/plans/dextrading-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dextrading-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/rules/dextrading-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dextrading-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/json-ld/dextrading-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dextrading-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dextrading-com/vocabulary/dextrading-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dextrading-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dextrading-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/data-model/dextrading-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dextrading-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/components/dextrading-com-components.yml
  title: ''
  type: Components
  url: components/dextrading-com-components.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/conventions/dextrading-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dextrading-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dextrading-com/authentication/dextrading-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dextrading-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/lifecycle/dextrading-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dextrading-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/errors/dextrading-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dextrading-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/errors/dextrading-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dextrading-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dextrading-com/conformance/dextrading-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dextrading-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dextrading-com/llms/dextrading-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dextrading-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dextrading-com/mcp/dextrading-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dextrading-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/dextrading-com/hosts/dextrading-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dextrading-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/dextrading-com/integrations/dextrading-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dextrading-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/dextrading-com/packages/dextrading-com-packages.yml
  title: ''
  type: SDKs
  url: packages/dextrading-com-packages.yml
- group: build
  href: https://artifacts.apis.io/dextrading-com/packages/dextrading-com-packages.yml
  title: ''
  type: Packages
  url: packages/dextrading-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/dextrading-com/security/dextrading-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dextrading-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dextrading.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dextrading.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dextrading.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://dextrading.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dextrading.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dextrading.com/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DexTradingApp
- group: operate
  title: ''
  type: Support
  url: https://dextrading.com/faq
- group: company
  title: ''
  type: About
  url: https://dextrading.com/about-us
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dextrading.com/privacy-policy
created: '2026-12-24'
description: 'DexTrading (dextrading.com) is an on-chain analytics and DEX trading platform for crypto traders: smart-money and wallet tracking, trader rankings and report cards, copy trading on Solana, BNB Chain, Base and Robinhood Chain plus Hyperliquid and Aster perps, and a narratives tracker that explains why coins trend. For developers it publishes the free Story API (coin stories as JSON in many languages, keyed by a registered website domain that links back to DexTrading), an embeddable story box, a free read-only remote MCP server for AI assistants, provider-published agent skills and an llms.txt.'
image: https://raw.githubusercontent.com/DexTradingApp/dextrading-skills/main/assets/logo.svg
json_schemas:
- name: StoryAnswer
  property_count: 9
  slug: dextrading-com-story-answer
jsonld:
- class_count: 2
  name: Dextrading Com Context
  property_count: 12
  slug: dextrading-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at dextrading.com; 7 tools listed.
  name: DexTrading MCP Server
  slug: dextrading
modified: '2026-12-24'
name: DexTrading
nav: Providers
network: true
overview: 'DexTrading publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Stories API, and 1 more. Tagged areas include Company, Cryptocurrency, Decentralized Exchanges, Blockchain Analytics, and Copy Trading.


  The DexTrading catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DexTrading''s developer surface includes authentication, documentation, pricing, support, and 29 more developer resources.'
plans:
- name: DexTrading Plans Pricing
  plan_count: 4
  slug: dextrading-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: DexTrading Rate Limits
  slug: dextrading-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: DexTrading API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: dextrading-com-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 20.6
      score: 33.0
      weight: 0.15
    base: 52.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: DexTrading Authentication
  slug: dextrading-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DexTrading Domain Security
  slug: dextrading-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: dextrading-copy-trading
  slug: dextrading-com-copy-trading
  url: https://artifacts.apis.io/dextrading-com/skills/dextrading-com-copy-trading.md
- name: dextrading-perps-copy-trading
  slug: dextrading-com-perps-copy-trading
  url: https://artifacts.apis.io/dextrading-com/skills/dextrading-com-perps-copy-trading.md
- name: dextrading-solana-narratives
  slug: dextrading-com-solana-narratives
  url: https://artifacts.apis.io/dextrading-com/skills/dextrading-com-solana-narratives.md
slug: dextrading-com
tags:
- Company
- Cryptocurrency
- Decentralized Exchanges
- Blockchain Analytics
- Copy Trading
- MCP
- Trading
website: https://dextrading.com/
---
