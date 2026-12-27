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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Symvanta provides a code knowledge graph MCP server for AI agents.
  name: Symvanta MCP
  slug: symvanta-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/symvanta-com/plans/symvanta-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/symvanta-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://symvanta.com/security#incident-response
- group: agent
  href: https://artifacts.apis.io/symvanta-com/llms/symvanta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/symvanta-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/symvanta-com/mcp/symvanta-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/symvanta-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/symvanta-com/well-known/symvanta-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/symvanta-com-security.txt
- group: agent
  href: https://artifacts.apis.io/symvanta-com/well-known/symvanta-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/symvanta-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/symvanta-com/hosts/symvanta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/symvanta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/symvanta-com/vendors/symvanta-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/symvanta-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://symvanta.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://symvanta.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://symvanta.statuspage.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://symvanta.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Symvanta
- group: auth
  href: https://artifacts.apis.io/symvanta-com/security/symvanta-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/symvanta-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/symvanta-com/security/symvanta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/symvanta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://symvanta.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://symvanta.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://symvanta.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://symvanta.com/signup
coverage:
  checked: '2026-11-26'
  detail: The provider’s website https://symvanta.com/ offers documentation but no publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://symvanta.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Symvanta provides a code knowledge graph MCP server for AI agents, enabling them to understand and navigate large codebases. It indexes repositories, maps function calls, and tracks breaking changes, improving AI answer accuracy and reducing token usage. The platform offers integrations with popular AI models and development tools, and includes pricing, documentation, and a free trial for developers.
image: https://symvanta.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.symvanta.com requiring OAuth.
  name: Symvanta MCP Server
  slug: symvanta-com-mcp-yml
modified: '2026-11-26'
name: Symvanta
nav: Providers
network: true
overview: 'Symvanta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Code Graph, MCP, and Developer Tools.


  Symvanta''s developer surface includes pricing, engineering blog, signup flow, and 16 more developer resources.'
plans:
- name: Symvanta Plans Pricing
  plan_count: 2
  slug: symvanta-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 23.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 26.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Symvanta Domain Security
  slug: symvanta-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Symvanta Vulnerability Disclosure
  slug: symvanta-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: symvanta-com
tags:
- Company
- Artificial Intelligence
- Code Graph
- MCP
- Developer Tools
website: https://symvanta.com/
---
