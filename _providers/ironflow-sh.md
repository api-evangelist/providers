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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ironflow Agentic Access
  operation_count: 14
  slug: ironflow-sh-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.ironflow.sh
  baseurl_source: declared
  description: The hyperliquid API from Ironflow — 14 operation(s) for hyperliquid.
  name: Ironflow Hyperliquid API
  slug: ironflow-sh-hyperliquid-api
artifact_total: 10
asyncapis:
- description: ''
  name: Ironflow Sh Webhooks
  slug: ironflow-sh-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/ironflow-sh/agentic-access/ironflow-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ironflow-sh-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ironflow-sh/rate-limits/ironflow-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ironflow-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ironflow-sh/plans/ironflow-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ironflow-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ironflow-sh/rules/ironflow-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/ironflow-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/ironflow-sh/vocabulary/ironflow-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ironflow-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ironflow-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ironflow-sh/asyncapi/ironflow-sh-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ironflow-sh-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ironflow-sh/conventions/ironflow-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ironflow-sh-conventions.yml
- group: start
  href: https://artifacts.apis.io/ironflow-sh/sandbox/ironflow-sh-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ironflow-sh-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ironflow-sh/security/ironflow-sh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ironflow-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ironflow-sh/authentication/ironflow-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ironflow-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/ironflow-sh/errors/ironflow-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ironflow-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ironflow-sh/conformance/ironflow-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ironflow-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ironflow-sh/llms/ironflow-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ironflow-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/ironflow-sh/a2a/ironflow-sh-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ironflow-sh-a2a.yml
- group: auth
  href: https://artifacts.apis.io/ironflow-sh/well-known/ironflow-sh-terminal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ironflow-sh-terminal-security.txt
- group: auth
  href: https://artifacts.apis.io/ironflow-sh/well-known/ironflow-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ironflow-sh-security.txt
- group: auth
  href: https://artifacts.apis.io/ironflow-sh/well-known/ironflow-sh-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ironflow-sh-api-security.txt
- group: agent
  href: https://artifacts.apis.io/ironflow-sh/well-known/ironflow-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ironflow-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/ironflow-sh/hosts/ironflow-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ironflow-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironflow-sh/vendors/ironflow-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ironflow-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ironflow.sh/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ironflow.sh
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ironflow.sh/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ironflow.sh/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ironflowsh
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ironflow.sh/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ironflow.sh/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ironflow.sh`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ironflow.sh/llms.txt
- group: auth
  href: https://artifacts.apis.io/ironflow-sh/security/ironflow-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ironflow-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ironflow-sh/security/ironflow-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironflow-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ironflow.sh/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ironflowsh/hyperliquid-history-liquidations-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.ironflow.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.ironflow.sh/.well-known/skills/index.json
created: '2026-11-12'
description: Ironflow provides a sandboxed data API, streams, RPC and MCP for Hyperliquid trading data. Users can test trading ideas in a free sandbox without signup, access real-time trade, liquidation and order data, and upgrade to paid plans for higher limits and dedicated nodes. The platform offers REST, SQL, live streams, and RPC endpoints, with clear pricing, documentation, and open-source tools. Ironflow is not a broker and does not hold user funds.
image: https://ironflow.sh/opengraph-image?e1710fbbf23d6f1b
layout: provider
modified: '2026-11-12'
name: Ironflow
nav: Providers
network: true
overview: 'Ironflow publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Hyperliquid API. Tagged areas include Company, Data API, Trading, Sandbox, and Hyperliquid.


  The Ironflow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ironflow''s developer surface includes sandbox, authentication, pricing, getting-started guide, documentation, API reference, and 30 more developer resources.'
plans:
- name: Ironflow Plans Pricing
  plan_count: 5
  slug: ironflow-sh-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 15
  name: Ironflow Rate Limits
  slug: ironflow-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Ironflow API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: ironflow-sh-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    base: 54.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.99
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 64.3
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ironflow-sh/ironflow-sh-2026-12-08T221313.png
security:
- kind: authentication
  name: Ironflow Authentication
  slug: ironflow-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ironflow Domain Security
  slug: ironflow-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ironflow Vulnerability Disclosure
  slug: ironflow-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: ironflow-sh-fetch-market-data
  slug: ironflow-sh-fetch-market-data
  url: https://artifacts.apis.io/ironflow-sh/skills/ironflow-sh-fetch-market-data.md
slug: ironflow-sh
tags:
- Company
- Data API
- Trading
- Sandbox
- Hyperliquid
- MCP
website: https://ironflow.sh/
---
