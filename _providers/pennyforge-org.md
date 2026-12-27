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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pre‑send verification for EVM addresses across multiple chains.
  name: SendCheck
  slug: sendcheck
- baseURL: https://api.pennyforge.org
  baseurl_source: declared
  description: 'Pre-send verification for EVM addresses. One paid HTTP call (x402, USDC on Base, no account, no API key) tells your agent whether an address is safe to send to: EIP-55 checksum, wallet-vs-contract, ou'
  name: SendCheck Api API
  slug: sendcheck-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/pennyforge-org/rules/pennyforge-org-rules.yml
  title: ''
  type: Spectral
  url: rules/pennyforge-org-rules.yml
- group: design
  href: https://artifacts.apis.io/pennyforge-org/vocabulary/pennyforge-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pennyforge-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pennyforge-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pennyforge-org/errors/pennyforge-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pennyforge-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pennyforge-org/conformance/pennyforge-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pennyforge-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pennyforge-org/llms/pennyforge-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pennyforge-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/pennyforge-org/mcp/pennyforge-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pennyforge-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/pennyforge-org/hosts/pennyforge-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pennyforge-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/pennyforge-org/vendors/pennyforge-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pennyforge-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pennyforge-org/security/pennyforge-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pennyforge-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pennyforge.org/
- group: docs
  title: ''
  type: APIReference
  url: https://api.pennyforge.org/
created: '2026-11-20'
description: Pennyforge is a one‑person studio offering free, browser‑based tools that verify EVM crypto addresses before sending funds. The flagship SendCheck service checks checksum, network compatibility, token type (USDC vs USDT), contract status and balances across five major chains (Base, Ethereum, Arbitrum, Optimism, Polygon). It runs entirely client‑side, uses public RPC nodes, stores no data, and offers optional paid Pro features via on‑chain USDC payments.
image: https://sendcheck.surge.sh/og-sendcheck-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.pennyforge.org.
  name: Pennyforge MCP Server
  slug: pennyforge-org-mcp-yml
modified: '2026-11-20'
name: Pennyforge
nav: Providers
network: true
overview: 'Pennyforge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including SendCheck Api API, and 1 more. Tagged areas include Company, Cryptocurrency, Tools, EVM, and Address Verification.


  The Pennyforge catalog on APIs.io includes 1 Spectral governance ruleset.


  Pennyforge''s developer surface includes API reference and 11 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Pennyforge API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: pennyforge-org-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 47.7
    developer_ergonomics: 13.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Pennyforge Domain Security
  slug: pennyforge-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: pennyforge-org-getting_started
  url: https://artifacts.apis.io/pennyforge-org/skills/pennyforge-org-getting_started.md
slug: pennyforge-org
tags:
- Company
- Cryptocurrency
- Tools
- EVM
- Address Verification
website: https://pennyforge.org/
---
