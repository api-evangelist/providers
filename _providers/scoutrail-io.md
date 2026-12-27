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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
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
    mcp_registry_listing: hosted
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ScoutRail Agentic Access
  operation_count: 6
  slug: scoutrail-io-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://scoutrail.io/api/agent/v1
  baseurl_source: declared
  description: The Agent API from ScoutRail — 6 operation(s) for agent.
  name: ScoutRail Agent API
  slug: scoutrail-io-agent-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/scoutrail-io/capabilities/scoutrail-io-capability-edges.yml
  title: ScoutRail Business Capability Map
  type: CapabilityMap
  url: capabilities/scoutrail-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scoutrail-io/agentic-access/scoutrail-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scoutrail-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scoutrail-io/rules/scoutrail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/scoutrail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/scoutrail-io/errors/scoutrail-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scoutrail-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scoutrail-io/conformance/scoutrail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scoutrail-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/scoutrail-io/mcp/scoutrail-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/scoutrail-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scoutrail-io/mcp/scoutrail-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scoutrail-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/scoutrail-io/hosts/scoutrail-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scoutrail-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/scoutrail-io/vendors/scoutrail-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scoutrail-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scoutrail.io/terms
- group: operate
  title: ''
  type: Support
  url: https://scoutrail.io/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scoutrail.io/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://scoutrail.io/developers
- group: auth
  href: https://artifacts.apis.io/scoutrail-io/authentication/scoutrail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scoutrail-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scoutrail-io/security/scoutrail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoutrail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scoutrail.io/
created: '2026-11-23'
description: ScoutRail is a South African platform that connects businesses with verified providers and customers through AI-powered chat and QR‑code solutions. It offers AI Builder tools, AI QR devices, and website embedding APIs to facilitate lead generation, prospect research, and transaction handling, all compliant with local data protection laws.
image: https://scoutrail.io/og.png?v=rail-20261112
layout: provider
mcp_servers:
- description: Remote MCP server at scoutrail.io.
  name: ScoutRail MCP Server
  slug: scoutrail-io-mcp-yml
modified: '2026-11-23'
name: ScoutRail
nav: Providers
network: true
overview: 'ScoutRail publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Company, Artificial Intelligence, QR Codes, Lead Generation, and South Africa.


  The ScoutRail catalog on APIs.io includes 1 Spectral governance ruleset.


  ScoutRail''s developer surface includes support, API reference, authentication, and 13 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: ScoutRail API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: scoutrail-io-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 43.3
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScoutRail Authentication
  slug: scoutrail-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ScoutRail Domain Security
  slug: scoutrail-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scoutrail-io
tags:
- Company
- Artificial Intelligence
- QR Codes
- Lead Generation
- South Africa
website: https://scoutrail.io/
---
