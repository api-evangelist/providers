---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: G86 Racing Agentic Access
  operation_count: 1
  slug: g86racing-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: MCP JSON-RPC transport and tools for G86 Racing
  name: G86 Racing MCP
  slug: g86-racing-mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/g86racing-com/agentic-access/g86racing-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/g86racing-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/g86racing-com/rules/g86racing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/g86racing-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/g86racing-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/g86racing-com/errors/g86racing-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/g86racing-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/g86racing-com/conformance/g86racing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/g86racing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/g86racing-com/llms/g86racing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/g86racing-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/g86racing-com/mcp/g86racing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/g86racing-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/g86racing-com/well-known/g86racing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/g86racing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/g86racing-com/hosts/g86racing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/g86racing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/g86racing-com/vendors/g86racing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/g86racing-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/g86racing-com/packages/g86racing-com-packages.yml
  title: ''
  type: SDKs
  url: packages/g86racing-com-packages.yml
- group: build
  href: https://artifacts.apis.io/g86racing-com/packages/g86racing-com-packages.yml
  title: ''
  type: Packages
  url: packages/g86racing-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://g86racing.com/data-logger
- group: docs
  title: ''
  type: APIReference
  url: https://g86racing.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/g86racing-com/scopes/g86racing-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/g86racing-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/g86racing-com/authentication/g86racing-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/g86racing-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/g86racing-com/security/g86racing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/g86racing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://g86racing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://g86racing.com/guides/
- group: operate
  title: ''
  type: Support
  url: https://g86racing.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://g86racing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://g86racing.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.g86racing.com/mcp
  - status: 200
    url: https://g86racing.com/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: G86 Racing provides lap timing, telemetry, and onboard video solutions for motorsport enthusiasts. Their platform offers free phone-based lap timing, optional Pro features for detailed data analysis, and team live telemetry via a pit wall dashboard. Users can record sessions offline, export data in multiple formats, and integrate external GPS and engine data for advanced insights.
image: https://g86racing.com/assets/images/pitwall.webp
layout: provider
mcp_servers:
- description: Remote MCP server at api.g86racing.com requiring OAuth.
  name: G86 Racing MCP Server
  slug: g86racing-com-mcp-yml
modified: '2026-11-09'
name: G86 Racing
nav: Providers
network: true
overview: 'G86 Racing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Motorsports, Telemetry, Lap Timing, Mobile App, and Data Export.


  The G86 Racing catalog on APIs.io includes 1 Spectral governance ruleset.


  G86 Racing''s developer surface includes getting-started guide, API reference, authentication, documentation, support, and 17 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: G86 Racing API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: g86racing-com-rules
scopes:
- name: G86 Racing Scopes
  scope_count: 6
  slug: g86racing-com-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 25.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/g86racing-com/g86racing-com-2026-12-08T211222.png
security:
- kind: authentication
  name: G86 Racing Authentication
  slug: g86racing-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: G86 Racing Domain Security
  slug: g86racing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: g86racing-com-mcp
  slug: g86racing-com-mcp
  url: https://artifacts.apis.io/g86racing-com/skills/g86racing-com-mcp.md
slug: g86racing-com
tags:
- Motorsports
- Telemetry
- Lap Timing
- Mobile App
- Data Export
website: https://g86racing.com/
---
