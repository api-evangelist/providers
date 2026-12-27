---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RTK Motion Agentic Access
  operation_count: 10
  slug: rtkmotion-io-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://api.rtkmotion.io
  baseurl_source: declared
  description: The Catalog API from RTK Motion — 1 operation(s) for catalog.
  name: RTK Motion Catalog API
  slug: rtkmotion-io-catalog-api
- baseURL: https://api.rtkmotion.io
  baseurl_source: declared
  description: The Paid API from RTK Motion — 8 operation(s) for paid.
  name: RTK Motion Paid API
  slug: rtkmotion-io-paid-api
- baseURL: https://api.rtkmotion.io
  baseurl_source: declared
  description: The .well Known API from RTK Motion — 1 operation(s) for .well known.
  name: RTK Motion .well Known API
  slug: rtkmotion-io-well-known-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/rtkmotion-io/agentic-access/rtkmotion-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rtkmotion-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rtkmotion-io/plans/rtkmotion-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rtkmotion-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rtkmotion-io/rules/rtkmotion-io-rules.yml
  title: ''
  type: Spectral
  url: rules/rtkmotion-io-rules.yml
- group: design
  href: https://artifacts.apis.io/rtkmotion-io/errors/rtkmotion-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rtkmotion-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rtkmotion-io/conformance/rtkmotion-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rtkmotion-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rtkmotion-io/llms/rtkmotion-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rtkmotion-io-llms.txt
- group: other
  href: https://artifacts.apis.io/rtkmotion-io/a2a/rtkmotion-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rtkmotion-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rtkmotion-io/mcp/rtkmotion-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rtkmotion-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rtkmotion-io/well-known/rtkmotion-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rtkmotion-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/rtkmotion-io/well-known/rtkmotion-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rtkmotion-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/rtkmotion-io/hosts/rtkmotion-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rtkmotion-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/rtkmotion-io/vendors/rtkmotion-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rtkmotion-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://rtkmotion.io/developers/
- group: auth
  href: https://artifacts.apis.io/rtkmotion-io/security/rtkmotion-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rtkmotion-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rtkmotion.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rtkmotion.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://rtkmotion.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://rtkmotion.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spotter.rtkmotion.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spotter.rtkmotion.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RTKMotion/motion-intelligence
created: '2026-11-24'
description: RTK Motion provides AI‑powered physical‑world intelligence for autonomous agents, robots, and health applications. It captures 4D motion data, biomechanical analysis, and situational awareness signals, delivering structured JSON via its MCP protocol. The platform offers free sample tools, a data catalog, and USDC micropayment licensing without requiring API keys or subscriptions. It serves verticals such as Motion Capture, Clinical Intelligence, Situational Threat Monitoring, and Fleet Intelligence, aiming to empower developers and enterprises with real‑time motion insights.
layout: provider
mcp_servers:
- description: Remote MCP server at api.rtkmotion.io.
  name: RTK Motion MCP Server
  slug: rtkmotion-io-mcp-yml
modified: '2026-11-24'
name: RTK Motion
nav: Providers
network: true
overview: 'RTK Motion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Catalog API, Paid API, and .well Known API. Tagged areas include Company, Artificial Intelligence, Motion Capture, Health, and Robotics.


  The RTK Motion catalog on APIs.io includes 1 Spectral governance ruleset.


  RTK Motion''s developer surface includes API reference, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: RTK Motion Plans Pricing
  plan_count: 12
  slug: rtkmotion-io-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: RTK Motion API Rules
  rule_count: 32
  severity_counts:
    error: 27
    hint: 0
    info: 4
    warn: 1
  slug: rtkmotion-io-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 38.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 47.1
    developer_ergonomics: 27.9
    discoverability: 81.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: RTK Motion Domain Security
  slug: rtkmotion-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rtkmotion-io
tags:
- Company
- Artificial Intelligence
- Motion Capture
- Health
- Robotics
website: https://rtkmotion.io/
---
