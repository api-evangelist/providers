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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Elecz Agentic Access
  operation_count: 6
  slug: elecz-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://elecz.com
  baseurl_source: declared
  description: The Go API from Elecz — 1 operation(s) for go.
  name: Elecz Go API
  slug: elecz-com-go-api
- baseURL: https://elecz.com
  baseurl_source: declared
  description: The Health API from Elecz — 1 operation(s) for health.
  name: Elecz Health API
  slug: elecz-com-health-api
- baseURL: https://elecz.com
  baseurl_source: declared
  description: The Signal API from Elecz — 4 operation(s) for signal.
  name: Elecz Signal API
  slug: elecz-com-signal-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/elecz-com/agentic-access/elecz-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elecz-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/elecz-com/rules/elecz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/elecz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/elecz-com/errors/elecz-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elecz-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elecz-com/conformance/elecz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elecz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elecz-com/llms/elecz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elecz-com-llms.txt
- group: build
  href: https://artifacts.apis.io/elecz-com/mcp/elecz-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/elecz-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/elecz-com/mcp/elecz-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/elecz-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/elecz-com/well-known/elecz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elecz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/elecz-com/hosts/elecz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elecz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/elecz-com/vendors/elecz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elecz-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/elecz-com/packages/elecz-com-packages.yml
  title: ''
  type: SDKs
  url: packages/elecz-com-packages.yml
- group: build
  href: https://artifacts.apis.io/elecz-com/packages/elecz-com-packages.yml
  title: ''
  type: Packages
  url: packages/elecz-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://elecz.com/support/
- group: auth
  href: https://artifacts.apis.io/elecz-com/security/elecz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elecz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elecz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://elecz.com/electricity-price-api/
- group: docs
  title: ''
  type: APIReference
  url: https://elecz.com/electricity-price-mcp/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elecz.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elecz.com/privacy/
created: '2026-11-06'
description: Elecz provides real-time electricity intelligence for AI agents, offering price data, cheapest hours, and contract comparison across 40+ countries. The service is free, requires no authentication, and is built for integration with ChatGPT and other AI tools, enabling automated decision‑making and cost‑optimization.
image: https://elecz.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at elecz.com.
  name: Elecz MCP Server
  slug: elecz-com-mcp-yml
modified: '2026-11-06'
name: Elecz
nav: Providers
network: true
overview: 'Elecz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Go API, Health API, and Signal API. Tagged areas include Energy, Artificial Intelligence, Electricity, Pricing, and Comparison.


  The Elecz catalog on APIs.io includes 1 Spectral governance ruleset.


  Elecz''s developer surface includes support, documentation, API reference, and 16 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Elecz API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: elecz-com-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 34.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.04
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
    contract_quality: 48.4
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Elecz Domain Security
  slug: elecz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elecz-com
tags:
- Energy
- Artificial Intelligence
- Electricity
- Pricing
- Comparison
website: https://elecz.com/
---
