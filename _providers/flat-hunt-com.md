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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/flat-hunt-com/conformance/flat-hunt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flat-hunt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flat-hunt-com/llms/flat-hunt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flat-hunt-com-llms.txt
- group: build
  href: https://artifacts.apis.io/flat-hunt-com/mcp/flat-hunt-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flat-hunt-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flat-hunt-com/mcp/flat-hunt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flat-hunt-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flat-hunt-com/well-known/flat-hunt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flat-hunt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flat-hunt-com/hosts/flat-hunt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flat-hunt-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.flat-hunt.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://flat-hunt.com/blog/guides/
- group: auth
  href: https://artifacts.apis.io/flat-hunt-com/security/flat-hunt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flat-hunt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flat-hunt.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flat-hunt.com/mcp/
- group: company
  title: ''
  type: Blog
  url: https://flat-hunt.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flat-hunt.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flat-hunt.com/privacy/
coverage:
  checked: '2026-11-08'
  detail: The provider's documentation pages (e.g., the MCP portal) are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://flat-hunt.com/mcp/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FlatHunt is a Berlin-focused furnished housing discovery and comparison platform that aggregates apartment, studio, and room listings from multiple housing providers. It offers fast alerts via Telegram and Email for expats, tech professionals, and students seeking temporary housing in Berlin. The service is free and operates as a web application.
image: https://flat-hunt.com/assets/og-share.png
layout: provider
mcp_servers:
- description: Remote MCP server at flat-hunt.com requiring OAuth.
  name: FlatHunt MCP Server
  slug: flat-hunt-com-mcp-yml
modified: '2026-11-08'
name: FlatHunt
nav: Providers
network: true
overview: 'FlatHunt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Housing, Berlin, Expats, and Apartments.


  FlatHunt''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 17.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flat-hunt-com/flat-hunt-com-2026-12-08T205811.png
security:
- kind: domain-security
  name: FlatHunt Domain Security
  slug: flat-hunt-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flat-hunt-com
tags:
- Real Estate
- Housing
- Berlin
- Expats
- Apartments
website: https://flat-hunt.com/
---
