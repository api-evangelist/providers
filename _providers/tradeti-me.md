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
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trade Time Agentic Access
  operation_count: 7
  slug: tradeti-me-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.tradeti.me
  baseurl_source: declared
  description: The Exchanges API from Trade Time — 5 operation(s) for exchanges.
  name: Trade Time Exchanges API
  slug: tradeti-me-exchanges-api
- baseURL: https://api.tradeti.me
  baseurl_source: declared
  description: The Health API from Trade Time — 1 operation(s) for health.
  name: Trade Time Health API
  slug: tradeti-me-health-api
- baseURL: https://api.tradeti.me
  baseurl_source: declared
  description: The Status API from Trade Time — 1 operation(s) for status.
  name: Trade Time Status API
  slug: tradeti-me-status-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/tradeti-me/agentic-access/tradeti-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradeti-me-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tradeti-me/rules/tradeti-me-rules.yml
  title: ''
  type: Spectral
  url: rules/tradeti-me-rules.yml
- group: build
  href: https://artifacts.apis.io/tradeti-me/cli/tradeti-me-cli.yml
  title: ''
  type: CLI
  url: cli/tradeti-me-cli.yml
- group: design
  href: https://artifacts.apis.io/tradeti-me/errors/tradeti-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradeti-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradeti-me/conformance/tradeti-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradeti-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradeti-me/llms/tradeti-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradeti-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradeti-me/mcp/tradeti-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tradeti-me-mcp.yml
- group: other
  href: https://artifacts.apis.io/tradeti-me/hosts/tradeti-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradeti-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradeti-me/vendors/tradeti-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradeti-me-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tradeti.me/help
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tradeti.me</code
- group: auth
  href: https://artifacts.apis.io/tradeti-me/security/tradeti-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeti-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradeti.me/
- group: docs
  title: ''
  type: Documentation
  url: https://tradeti.me/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.tradeti.me/v1/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradeti.me/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradeti.me/developers
created: '2026-11-26'
description: Trade Time is a free, keyless market-hours service offering a REST API and MCP server that provides real‑time open/close status, next‑open times, holidays, and session information for 30 global stock exchanges. Operated by Danish engineer Nicolai Johannesen, the service is open‑source, MIT‑licensed, and requires no authentication, making it ideal for developers and AI agents needing reliable exchange timing data.
image: https://tradeti.me/public/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tradeti.me.
  name: Trade Time MCP Server
  slug: tradeti-me-mcp-yml
modified: '2026-11-26'
name: Trade Time
nav: Providers
network: true
overview: 'Trade Time publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Exchanges API, Health API, and Status API. Tagged areas include Finance, Markets, Open Source, Free, and Timezone.


  The Trade Time catalog on APIs.io includes 1 Spectral governance ruleset.


  Trade Time''s developer surface includes CLI, support, documentation, API reference, and 13 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Trade Time API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: tradeti-me-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 35.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 48.6
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Trade Time Domain Security
  slug: tradeti-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradeti-me
tags:
- Finance
- Markets
- Open Source
- Free
- Timezone
website: https://tradeti.me/
---
