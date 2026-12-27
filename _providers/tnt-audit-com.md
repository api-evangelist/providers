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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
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
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: TNT House Agentic Access
  operation_count: 8
  slug: tnt-audit-com-agentic-access
  summary_line: 8 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.tnt-audit.com
  baseurl_source: declared
  description: The Signup API from TNT House — 1 operation(s) for signup.
  name: TNT House Signup API
  slug: tnt-audit-com-signup-api
- baseURL: https://www.tnt-audit.com
  baseurl_source: declared
  description: The Token Risk API from TNT House — 4 operation(s) for token risk.
  name: TNT House Token Risk API
  slug: tnt-audit-com-token-risk-api
- baseURL: https://www.tnt-audit.com
  baseurl_source: declared
  description: The Trial API from TNT House — 1 operation(s) for trial.
  name: TNT House Trial API
  slug: tnt-audit-com-trial-api
- baseURL: https://www.tnt-audit.com
  baseurl_source: declared
  description: The Webhooks API from TNT House — 1 operation(s) for webhooks.
  name: TNT House Webhooks API
  slug: tnt-audit-com-webhooks-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/tnt-audit-com/capabilities/tnt-audit-com-capability-edges.yml
  title: TNT House Business Capability Map
  type: CapabilityMap
  url: capabilities/tnt-audit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tnt-audit-com/agentic-access/tnt-audit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tnt-audit-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tnt-audit-com/rules/tnt-audit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tnt-audit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tnt-audit-com/errors/tnt-audit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tnt-audit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tnt-audit-com/conformance/tnt-audit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tnt-audit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tnt-audit-com/llms/tnt-audit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tnt-audit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tnt-audit-com/mcp/tnt-audit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tnt-audit-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tnt-audit-com/well-known/tnt-audit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tnt-audit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tnt-audit-com/hosts/tnt-audit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tnt-audit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tnt-audit-com/vendors/tnt-audit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tnt-audit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tnt-audit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tnt-audit.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://tnt-audit.com/risk-api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tnt-audit.com/risk-api/docs
- group: auth
  href: https://artifacts.apis.io/tnt-audit-com/authentication/tnt-audit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tnt-audit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tnt-audit-com/security/tnt-audit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tnt-audit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tnt-audit.com/
created: '2026-11-26'
description: 'tnt-audit-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.tnt-audit.com/tnt-shield-green.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.tnt-audit.com.
  name: TNT House MCP Server
  slug: tnt-audit-com-mcp-yml
modified: '2026-11-26'
name: TNT House
nav: Providers
network: true
overview: 'TNT House publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Signup API, Token Risk API, Trial API, and 1 more. Tagged areas include AI Audits, Token Audits, Solana, and DAO.


  The TNT House catalog on APIs.io includes 1 Spectral governance ruleset.


  TNT House''s developer surface includes documentation, API reference, authentication, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: TNT House API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 2
  slug: tnt-audit-com-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.95
  coverage:
    artifact_dirs: 16
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 56.5
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TNT House Authentication
  slug: tnt-audit-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TNT House Domain Security
  slug: tnt-audit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tnt-audit-com
tags:
- AI Audits
- Token Audits
- Solana
- DAO
website: https://tnt-audit.com/
---
