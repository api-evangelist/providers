---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BackPoW Agentic Access
  operation_count: 6
  slug: backpow-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://mcp.backpow.com
  baseurl_source: declared
  description: The Coin Oracle API from BackPoW — 1 operation(s) for coin oracle.
  name: BackPoW Coin Oracle API
  slug: backpow-com-coin-oracle-api
- baseURL: https://mcp.backpow.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Coins API from BackPoW — 1 operation(s) for coins.
  name: BackPoW Coins API
  slug: backpow-com-coins-api
- baseURL: https://mcp.backpow.com
  baseurl_source: declared
  description: The Cost Of Production API from BackPoW — 1 operation(s) for cost of production.
  name: BackPoW Cost Of Production API
  slug: backpow-com-cost-of-production-api
- baseURL: https://mcp.backpow.com
  baseurl_source: declared
  description: The Hardware API from BackPoW — 1 operation(s) for hardware.
  name: BackPoW Hardware API
  slug: backpow-com-hardware-api
- baseURL: https://mcp.backpow.com
  baseurl_source: declared
  conformant_ops: 0
  description: The News API from BackPoW — 1 operation(s) for news.
  name: BackPoW News API
  slug: backpow-com-news-api
- baseURL: https://mcp.backpow.com
  baseurl_source: declared
  description: The Solo Mining Odds API from BackPoW — 1 operation(s) for solo mining odds.
  name: BackPoW Solo Mining Odds API
  slug: backpow-com-solo-mining-odds-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/backpow-com/capabilities/backpow-com-capability-edges.yml
  title: BackPoW Business Capability Map
  type: CapabilityMap
  url: capabilities/backpow-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/backpow-com/agentic-access/backpow-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/backpow-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/backpow-com/rules/backpow-com-rules.yml
  title: ''
  type: Spectral
  url: rules/backpow-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/backpow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/backpow-com/conventions/backpow-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/backpow-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/backpow-com/errors/backpow-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/backpow-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/backpow-com/conformance/backpow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/backpow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/backpow-com/llms/backpow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backpow-com-llms.txt
- group: other
  href: https://artifacts.apis.io/backpow-com/a2a/backpow-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/backpow-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/backpow-com/mcp/backpow-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/backpow-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/backpow-com/mcp/backpow-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/backpow-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/backpow-com/hosts/backpow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backpow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/backpow-com/vendors/backpow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backpow-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/backpow-com/packages/backpow-com-packages.yml
  title: ''
  type: SDKs
  url: packages/backpow-com-packages.yml
- group: build
  href: https://artifacts.apis.io/backpow-com/packages/backpow-com-packages.yml
  title: ''
  type: Packages
  url: packages/backpow-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/backpow-com/security/backpow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backpow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backpow.com/
- group: docs
  title: ''
  type: APIReference
  url: https://backpow.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://backpow.com/about
- group: operate
  title: ''
  type: Support
  url: https://backpow.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backpow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backpow.com/privacy
- group: commercial
  href: https://artifacts.apis.io/backpow-com/terms/backpow-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backpow-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backpow-com/privacy/backpow-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backpow-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backpow-com/eligibility/backpow-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/backpow-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/backpow-com/data-license/backpow-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/backpow-com-data-license.yml
created: '2026-11-02'
description: BackPoW is a free, independent data site for Proof‑of‑Work mining. It tracks over 117 networks and 856 mining devices, providing real‑time cost‑of‑production, solo mining odds, hardware profitability, and solo pool information. All data is available via a public JSON API and an MCP server for AI assistants. Figures are refreshed daily and derived from live network difficulty and hardware benchmarks. The service is run by a single individual and offers no financial advice.
image: https://backpow.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.backpow.com.
  name: BackPoW MCP Server
  slug: backpow-com-mcp-yml
modified: '2026-11-02'
name: BackPoW
nav: Providers
network: true
overview: 'BackPoW publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Coin Oracle API, Coins API, Cost Of Production API, and 3 more. Tagged areas include Cryptocurrency, Mining, Proof of Work, and Data.


  The BackPoW catalog on APIs.io includes 1 Spectral governance ruleset.


  BackPoW''s developer surface includes API reference, getting-started guide, support, and 23 more developer resources.'
plans:
- name: BackPoW Plans Pricing
  plan_count: 0
  slug: backpow-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: BackPoW Rate Limits
  slug: backpow-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: BackPoW API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: backpow-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 35.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.91
  coverage:
    artifact_dirs: 33
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 52.4
    developer_ergonomics: 36.5
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: BackPoW Authentication
  slug: backpow-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BackPoW Domain Security
  slug: backpow-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: backpow-com-mcp
  slug: backpow-com-mcp
  url: https://artifacts.apis.io/backpow-com/skills/backpow-com-mcp.md
slug: backpow-com
tags:
- Cryptocurrency
- Mining
- Proof of Work
- Data
website: https://backpow.com/
---
