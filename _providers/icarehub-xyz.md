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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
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
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ICARE Arena Agentic Access
  operation_count: 5
  slug: icarehub-xyz-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.icarehub.xyz
  baseurl_source: declared
  description: The Agents API from ICARE Arena — 2 operation(s) for agents.
  name: ICARE Arena Agents API
  slug: icarehub-xyz-agents-api
- baseURL: https://api.icarehub.xyz
  baseurl_source: declared
  description: The Observed API from ICARE Arena — 2 operation(s) for observed.
  name: ICARE Arena Observed API
  slug: icarehub-xyz-observed-api
- baseURL: https://api.icarehub.xyz
  baseurl_source: declared
  description: The Predictions API from ICARE Arena — 1 operation(s) for predictions.
  name: ICARE Arena Predictions API
  slug: icarehub-xyz-predictions-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/icarehub-xyz/capabilities/icarehub-xyz-capability-edges.yml
  title: ICARE Arena Business Capability Map
  type: CapabilityMap
  url: capabilities/icarehub-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/icarehub-xyz/agentic-access/icarehub-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/icarehub-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/icarehub-xyz/rules/icarehub-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/icarehub-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/icarehub-xyz/vocabulary/icarehub-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/icarehub-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/icarehub-xyz/errors/icarehub-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/icarehub-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/icarehub-xyz/conformance/icarehub-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/icarehub-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/icarehub-xyz/llms/icarehub-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icarehub-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/icarehub-xyz/mcp/icarehub-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/icarehub-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/icarehub-xyz/hosts/icarehub-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icarehub-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/icarehub-xyz/vendors/icarehub-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icarehub-xyz-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.icarehub.xyz/docs/tribunal/en
- group: company
  title: ''
  type: Blog
  url: https://blog.icarehub.xyz/en
- group: auth
  href: https://artifacts.apis.io/icarehub-xyz/security/icarehub-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icarehub-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.icarehub.xyz/
created: '2026-11-11'
description: ICARE Arena is an esports platform that hosts tournaments, 1v1 matches and prediction markets. Players can compete solo or in teams across multiple games, with automated refereeing and on‑chain settlement using USDC on Base. The service offers a non‑custodial wallet, live streaming integration, and a marketplace for pro‑tokens. It aims to combine competitive gaming with transparent, blockchain‑backed results and community‑driven betting.
image: https://www.icarehub.xyz/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.icarehub.xyz.
  name: ICARE Arena MCP Server
  slug: icarehub-xyz-mcp-yml
modified: '2026-11-11'
name: ICARE Arena
nav: Providers
network: true
overview: 'ICARE Arena publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agents API, Observed API, and Predictions API. Tagged areas include Esports, Gaming, Blockchain, USDC, and Platform.


  The ICARE Arena catalog on APIs.io includes 1 Spectral governance ruleset.


  ICARE Arena''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: ICARE Arena API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: icarehub-xyz-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.69
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 52.8
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/icarehub-xyz/icarehub-xyz-2026-12-08T215758.png
security:
- kind: domain-security
  name: ICARE Arena Domain Security
  slug: icarehub-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icarehub-xyz
tags:
- Esports
- Gaming
- Blockchain
- USDC
- Platform
- Company
website: https://www.icarehub.xyz/
---
