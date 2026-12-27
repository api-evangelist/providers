---
access_model:
  confidence: low
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: flavored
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
  score: 4.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sats4ai-com/plans/sats4ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sats4ai-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/cnghockey/sats4ai-mcp-server/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/sats4ai-com/llms/sats4ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sats4ai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sats4ai-com/a2a/sats4ai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sats4ai-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/sats4ai-com/mcp/sats4ai-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sats4ai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sats4ai-com/mcp/sats4ai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sats4ai-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sats4ai-com/well-known/sats4ai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sats4ai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sats4ai-com/well-known/sats4ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sats4ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sats4ai-com/hosts/sats4ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sats4ai-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sats4ai.com/terms
- group: auth
  href: https://artifacts.apis.io/sats4ai-com/security/sats4ai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sats4ai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sats4ai-com/security/sats4ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sats4ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sats4ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sats4ai.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sats4ai.com/docs
- group: company
  title: ''
  type: Blog
  url: https://sats4ai.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://sats4ai.com/roadmap
created: '2026-11-23'
description: Sats4AI provides a marketplace of AI tools—phone calls, SMS, fax, translation, text‑to‑speech, image and video generation—paid exclusively with Bitcoin Lightning. No signup, KYC, or accounts are required. The platform supports L402 and MCP standards for AI agents, offering over 40 tools across 600+ languages and media types, enabling developers to integrate AI services with micropayments.
image: https://sats4ai.com/og-image?title=Your+Agent%27s+Favorite+Tools&subtitle=40%2B+tools+your+AI+can+actually+use.+No+account.+Paid+in+Bitcoin.
layout: provider
mcp_servers:
- description: Remote MCP server at sats4ai.com.
  name: Sats4AI MCP Server
  slug: sats4ai-com-mcp-yml
modified: '2026-11-23'
name: Sats4AI
nav: Providers
network: true
overview: 'Sats4AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Bitcoin, L402, and MCP.


  Sats4AI''s developer surface includes documentation, API reference, engineering blog, and 14 more developer resources.'
plans:
- name: Sats4AI Plans Pricing
  plan_count: 1
  slug: sats4ai-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sats4AI Domain Security
  slug: sats4ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sats4AI Vulnerability Disclosure
  slug: sats4ai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sats4ai-com
tags:
- Company
- Artificial Intelligence
- Bitcoin
- L402
- MCP
website: https://sats4ai.com/
---
