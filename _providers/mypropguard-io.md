---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MyPropEdge Agentic Access
  operation_count: 21
  slug: mypropguard-io-agentic-access
  summary_line: 21 operations
api_count: 2
apis:
- baseURL: https://edge.mypropguard.io
  baseurl_source: declared
  description: Public prop-firm research datasets
  name: MyPropEdge Datasets API
  slug: mypropguard-io-datasets-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/mypropguard-io/well-known/mypropguard-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mypropguard-io-www-security.txt
- group: agent
  href: https://artifacts.apis.io/mypropguard-io/agentic-access/mypropguard-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mypropguard-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mypropguard-io/plans/mypropguard-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mypropguard-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mypropguard-io/rules/mypropguard-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mypropguard-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mypropguard-io/vocabulary/mypropguard-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mypropguard-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mypropguard-io/data-model/mypropguard-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mypropguard-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mypropguard.io/security
- group: auth
  href: https://artifacts.apis.io/mypropguard-io/authentication/mypropguard-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mypropguard-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/mypropguard-io/errors/mypropguard-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mypropguard-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mypropguard-io/conformance/mypropguard-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mypropguard-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mypropguard-io/llms/mypropguard-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mypropguard-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mypropguard-io/mcp/mypropguard-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mypropguard-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mypropguard-io/well-known/mypropguard-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mypropguard-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mypropguard-io/hosts/mypropguard-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mypropguard-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edge.mypropguard.io/terms
- group: operate
  title: ''
  type: Support
  url: https://edge.mypropguard.io/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edge.mypropguard.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://edge.mypropguard.io/pricing
- group: start
  title: ''
  type: Login
  url: https://edge.mypropguard.io/sign-in
- group: company
  title: ''
  type: Blog
  url: https://edge.mypropguard.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://edge.mypropguard.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/mypropguard-io/security/mypropguard-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mypropguard-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mypropguard-io/security/mypropguard-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mypropguard-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edge.mypropguard.io/
- group: docs
  title: ''
  type: Documentation
  url: https://edge.mypropguard.io/ai
created: '2026-12-23'
description: MyPropEdge is a web‑based research platform that helps retail traders evaluate prop‑firm challenge rules before paying entry fees. It offers free and paid plans allowing users to upload MT4, MT5, or TradingView trade histories, estimate pass probabilities, compare rule profiles, and connect AI assistants via a read‑only MCP server. Operated by Tickwire Labs, the service emphasizes transparent, data‑driven analysis of prop‑firm strategies, providing pricing details, offers, and extensive documentation.
image: https://edge.mypropguard.io/api/og/study
json_schemas:
- name: Dataset
  property_count: 0
  slug: mypropguard-io-dataset
layout: provider
mcp_servers:
- description: Remote MCP server at edge.mypropguard.io.
  name: MyPropEdge MCP Server
  slug: mypropguard-io-mcp-yml
modified: '2026-12-23'
name: MyPropEdge
nav: Providers
network: true
overview: 'MyPropEdge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Datasets API. Tagged areas include Company, Finance, Prop Firm, Research, and Artificial Intelligence.


  The MyPropEdge catalog on APIs.io includes 1 Spectral governance ruleset.


  MyPropEdge''s developer surface includes authentication, support, pricing, engineering blog, API reference, documentation, and 19 more developer resources.'
plans:
- name: MyPropEdge Plans Pricing
  plan_count: 4
  slug: mypropguard-io-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: MyPropEdge API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: mypropguard-io-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.9
      facet: regulatory
      mean: 20.6
      score: 33.3
      weight: 0.15
    base: 45.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.1
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 54.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: MyPropEdge Authentication
  slug: mypropguard-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MyPropEdge Domain Security
  slug: mypropguard-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MyPropEdge Vulnerability Disclosure
  slug: mypropguard-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mypropguard-io
tags:
- Company
- Finance
- Prop Firm
- Research
- Artificial Intelligence
- Trading
website: https://edge.mypropguard.io/
---
