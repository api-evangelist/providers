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
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vantage provides an MCP JSON-RPC API for checking AI citation visibility. Documentation is at the Docs page and the API endpoint is at /mcp.
  name: Vantage MCP
  slug: vantage-mcp
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/vantagemcp-dev/changelog/vantagemcp-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vantagemcp-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vantagemcp-dev/security/vantagemcp-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vantagemcp-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vantagemcp-dev/conformance/vantagemcp-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vantagemcp-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vantagemcp-dev/llms/vantagemcp-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vantagemcp-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/vantagemcp-dev/mcp/vantagemcp-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vantagemcp-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vantagemcp-dev/well-known/vantagemcp-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vantagemcp-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/vantagemcp-dev/well-known/vantagemcp-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vantagemcp-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/vantagemcp-dev/hosts/vantagemcp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vantagemcp-dev-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://vantagemcp.dev/signup/free
- group: other
  title: ''
  type: Leadership
  url: https://vantagemcp.dev/checkout/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://vantagemcp.dev/changelog/
- group: auth
  href: https://artifacts.apis.io/vantagemcp-dev/security/vantagemcp-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vantagemcp-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vantagemcp-dev/security/vantagemcp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vantagemcp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vantagemcp.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://vantagemcp.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://vantagemcp.dev/#pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@vantagemcp.dev
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://vantagemcp.dev/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vantage provides an MCP server that checks whether AI models such as ChatGPT, Gemini, Perplexity, and Google AI Overview cite a given brand or website. Users can run free checks or subscribe to paid plans for higher volume, integrating the service into various AI clients like Claude, Cursor, and VS Code. The platform offers a simple API, documentation, pricing details, and support contact, aiming to improve brand visibility in AI-generated content.
image: https://vantagemcp.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at vantagemcp.dev requiring an API key.
  name: Vantage MCP Server
  slug: vantagemcp-dev-mcp-yml
modified: '2026-11-27'
name: Vantage
nav: Providers
network: true
overview: 'Vantage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Visibility, MCP, and Branding.


  Vantage''s developer surface includes changelog, signup flow, documentation, pricing, support, and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    base: 19.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vantage Domain Security
  slug: vantagemcp-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vantage Vulnerability Disclosure
  slug: vantagemcp-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vantagemcp-dev
tags:
- Company
- Artificial Intelligence
- Visibility
- MCP
- Branding
website: https://vantagemcp.dev/
---
