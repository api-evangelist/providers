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
  band: human-only
  dimensions:
    agent_card: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/parallaxvinc-com/llms/parallaxvinc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parallaxvinc-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/parallaxvinc-com/mcp/parallaxvinc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parallaxvinc-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/parallaxvinc-com/hosts/parallaxvinc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parallaxvinc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parallaxvinc-com/vendors/parallaxvinc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parallaxvinc-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://parallaxvinc.com/solutions/security
- group: commercial
  title: ''
  type: Pricing
  url: https://parallaxvinc.com/forge/pricing-modeler
- group: start
  title: ''
  type: Login
  url: https://parallaxvinc.com/login
- group: auth
  href: https://artifacts.apis.io/parallaxvinc-com/security/parallaxvinc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallaxvinc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parallaxvinc.com/
- group: company
  title: ''
  type: Blog
  url: https://parallaxvinc.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parallaxvinc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parallaxvinc.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://parallaxvinc.com/contact
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://parallaxvinc.com/mcp
  - status: 200
    url: https://parallaxvinc.com/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: Parallax Ventures Inc builds and runs AI systems for businesses, offering AI‑native websites, OpenClaw security setup, ClawGuard scanner, and products like METTLE for coaches and artists. The company provides AI agent teams, a music label, and consulting services, emphasizing rapid deployment and AI‑driven automation across enterprise and creative domains.
layout: provider
mcp_servers:
- description: Remote MCP server at parallaxvinc.com.
  name: Parallax Ventures Inc MCP Server
  slug: parallaxvinc-com-mcp-yml
modified: '2026-11-20'
name: Parallax Ventures Inc
nav: Providers
network: true
overview: 'Parallax Ventures Inc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Enterprise, Creative, and Sports.


  Parallax Ventures Inc''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parallax Ventures Inc Domain Security
  slug: parallaxvinc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parallaxvinc-com
tags:
- Artificial Intelligence
- Automation
- Enterprise
- Creative
- Sports
website: https://parallaxvinc.com/
---
