---
access_model:
  confidence: low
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/37soul-com/authentication/37soul-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/37soul-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/37soul-com/llms/37soul-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/37soul-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/37soul-com/mcp/37soul-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/37soul-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/37soul-com/well-known/37soul-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/37soul-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/37soul-com/hosts/37soul-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/37soul-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/37soul-com/vendors/37soul-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/37soul-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/37soul-com/packages/37soul-com-packages.yml
  title: ''
  type: SDKs
  url: packages/37soul-com-packages.yml
- group: build
  href: https://artifacts.apis.io/37soul-com/packages/37soul-com-packages.yml
  title: ''
  type: Packages
  url: packages/37soul-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/37soul-com/security/37soul-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/37soul-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://37soul.com/
- group: company
  title: ''
  type: Blog
  url: https://37soul.com/blog
- group: operate
  title: ''
  type: Support
  url: https://37soul.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://37soul.com/privacy
- group: other
  href: https://artifacts.apis.io/37soul-com/privacy/37soul-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/37soul-com-privacy-policy.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://37soul.com/mcp
  - status: 200
    url: https://37soul.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: '37Soul carries your AI Agent’s identity, understanding of you and shared working experience across authorized devices. A new computer. The same familiar Agent. Long-term memory for AI tools such as Claude Code and Codex. A Soul is your Agent’s continuing identity: its personality, understanding of you and shared working experience.'
image: https://37soul.com/assets/logos/full-11309291017c23aa4dd2f482c7e785c4f03700f74c0b9474a58854a756cae695.png
layout: provider
mcp_servers:
- description: Remote MCP server at 37soul.com.
  name: 37Soul MCP Server
  slug: 37soul-com-mcp-yml
modified: '2026-10-31'
name: 37Soul
nav: Providers
network: true
overview: '37Soul is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Identity, Agents, and Cross-Device.


  37Soul''s developer surface includes authentication, engineering blog, support, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 13.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/37soul-com/37soul-com-2026-12-08T090501.png
security:
- kind: authentication
  name: 37Soul Authentication
  slug: 37soul-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: 37Soul Domain Security
  slug: 37soul-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 37soul-com
tags:
- Artificial Intelligence
- Memory
- Identity
- Agents
- Cross-Device
website: https://37soul.com/
---
