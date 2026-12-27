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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP JSON-RPC interface providing 62 tools across domains such as carbon, energy, telecom, health, and compute. Anonymous access allows 120 requests per minute with limited result rows.
  name: Trustbase Lab MCP API
  slug: trustbase-lab-mcp-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://trustbaselab.com/about
- group: agent
  href: https://artifacts.apis.io/trustbaselab-com/llms/trustbaselab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustbaselab-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trustbaselab-com/a2a/trustbaselab-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trustbaselab-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trustbaselab-com/mcp/trustbaselab-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trustbaselab-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trustbaselab-com/well-known/trustbaselab-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustbaselab-com-security.txt
- group: agent
  href: https://artifacts.apis.io/trustbaselab-com/well-known/trustbaselab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustbaselab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustbaselab-com/hosts/trustbaselab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustbaselab-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustbaselab.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://trustbaselab.com/console/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustbaselab.com/privacy
- group: auth
  href: https://artifacts.apis.io/trustbaselab-com/security/trustbaselab-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trustbaselab-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trustbaselab-com/security/trustbaselab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustbaselab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustbaselab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://trustbaselab.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://trustbaselab.com/en/ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://trustbaselab.com/en/ai/
- group: other
  title: ''
  type: Methodology
  url: https://trustbaselab.com/en/methodology/
- group: docs
  title: ''
  type: Specification
  url: https://trustbaselab.com/standard/
coverage:
  checked: '2026-11-27'
  detail: The provider offers a MCP JSON‑RPC API but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is publicly available.
  evidence:
  - status: 404
    url: https://trustbaselab.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Trustbase Lab provides a platform for citable, verifiable industry facts. Each fact carries a stable ID, confidence grade, and first‑party source, enabling both machine consumption and human verification. The service offers APIs for developers to integrate reliable data across sectors such as carbon, health, and compute.
image: https://trustbaselab.com/assets/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at trustbaselab.com.
  name: Trustbase Lab MCP Server
  slug: trustbaselab-com-mcp-yml
modified: '2026-11-27'
name: Trustbase Lab
nav: Providers
network: true
overview: 'Trustbase Lab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Verification, Industry, and Platform.


  Trustbase Lab''s developer surface includes sandbox, documentation, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 19.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 9.5
  previous_composite: 20.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trustbase Lab Domain Security
  slug: trustbaselab-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Trustbase Lab Vulnerability Disclosure
  slug: trustbaselab-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trustbaselab-com
tags:
- Data
- Verification
- Industry
- Platform
website: https://trustbaselab.com/
---
