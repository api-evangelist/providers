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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trustailaw-com/llms/trustailaw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustailaw-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trustailaw-com/mcp/trustailaw-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trustailaw-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trustailaw-com/well-known/trustailaw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustailaw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustailaw-com/hosts/trustailaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustailaw-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustailaw-com/vendors/trustailaw-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustailaw-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://trustailaw.com/sandbox
- group: start
  title: ''
  type: Login
  url: https://trustailaw.com/login
- group: auth
  href: https://artifacts.apis.io/trustailaw-com/security/trustailaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustailaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustailaw.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://trustailaw.com/#price
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustailaw.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustailaw.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://trustailaw.com/contact
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://trustailaw.com/api/mcp
  - status: 200
    url: https://trustailaw.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: TrustAI provides a legal AI platform that assists law firms and legal professionals with citation checking, contract analysis, and evidence verification. The service offers tools for trust and estate, personal injury, and immigration law, delivering AI‑generated drafts, citation checks, and compliance documentation without requiring a subscription.
image: https://trustailaw.com/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at trustailaw.com.
  name: TrustAI MCP Server
  slug: trustailaw-com-mcp-yml
modified: '2026-11-27'
name: TrustAI
nav: Providers
network: true
overview: 'TrustAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Citation Checking, Contract Analysis, and Trust and Estate.


  TrustAI''s developer surface includes sandbox, pricing, support, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrustAI Domain Security
  slug: trustailaw-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trustailaw-com
tags:
- Legal Tech
- Artificial Intelligence
- Citation Checking
- Contract Analysis
- Trust and Estate
website: https://trustailaw.com/
---
