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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Indicative US personal auto insurance prices for AI agents acting on behalf of a consumer in New York.
  name: New York Insurance API
  slug: new-york-insurance-api
- baseURL: https://newyorkautoquotes.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'New York Insurance: Indicative US personal auto insurance prices for AI agents acting on behalf of a consumer in New York, and a consented path to licensed agents. Call /v1/eligibility first. Read /v1'
  name: New York Insurance Api API
  slug: new-york-insurance-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/newyorkautoquotes-com/rules/newyorkautoquotes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/newyorkautoquotes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/newyorkautoquotes-com/conformance/newyorkautoquotes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newyorkautoquotes-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/newyorkautoquotes-com/errors/newyorkautoquotes-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/newyorkautoquotes-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/newyorkautoquotes-com/llms/newyorkautoquotes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newyorkautoquotes-com-llms.txt
- group: other
  href: https://artifacts.apis.io/newyorkautoquotes-com/a2a/newyorkautoquotes-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/newyorkautoquotes-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/newyorkautoquotes-com/mcp/newyorkautoquotes-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/newyorkautoquotes-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/newyorkautoquotes-com/well-known/newyorkautoquotes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newyorkautoquotes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/newyorkautoquotes-com/hosts/newyorkautoquotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newyorkautoquotes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/newyorkautoquotes-com/vendors/newyorkautoquotes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newyorkautoquotes-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/newyorkautoquotes-com/security/newyorkautoquotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newyorkautoquotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newyorkautoquotes.com/
- group: docs
  title: ''
  type: APIReference
  url: https://newyorkautoquotes.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://newyorkautoquotes.com/?format=md
- group: operate
  title: ''
  type: Support
  url: https://newyorkautoquotes.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://newyorkautoquotes.com/rates
- group: start
  title: ''
  type: SignUp
  url: https://newyorkautoquotes.com/join
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://newyorkautoquotes.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: New York Auto Quotes provides auto insurance quotes in New York from licensed agents without requiring a phone number. Users can obtain price estimates by entering vehicle and driver information, and the service connects them with up to four licensed agents who confirm the quotes. The platform emphasizes privacy, allowing users to withdraw requests and ensuring no personal data is sold without consent. It is operated by TheChattyAI under the CoverIntent brand.
layout: provider
mcp_servers:
- description: Remote MCP server at newyorkautoquotes.com.
  name: newyorkautoquotes-com MCP Server
  slug: newyorkautoquotes-com-mcp-yml
modified: '2026-10-30'
name: newyorkautoquotes-com
nav: Providers
network: true
overview: 'newyorkautoquotes-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including New York Insurance Api API, and 1 more. Tagged areas include Insurance, Quotes, New York, Artificial Intelligence, and Platform.


  The newyorkautoquotes-com catalog on APIs.io includes 1 Spectral governance ruleset.


  newyorkautoquotes-com''s developer surface includes API reference, getting-started guide, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: newyorkautoquotes-com API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: newyorkautoquotes-com-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 16.6
      score: 5.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 40.7
    developer_ergonomics: 29.5
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/newyorkautoquotes-com/newyorkautoquotes-com-2026-11-03T140151.png
security:
- kind: domain-security
  name: newyorkautoquotes-com Domain Security
  slug: newyorkautoquotes-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: newyorkautoquotes-com
tags:
- Insurance
- Quotes
- New York
- Artificial Intelligence
- Platform
website: https://newyorkautoquotes.com/
---
