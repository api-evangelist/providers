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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Paid, anonymous subdomain availability and price quotes for AI agents, settled in USDC on Base.
  name: Popdot AI Wire API
  slug: popdot-ai-wire-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/popdot-ai/security/popdot-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/popdot-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/popdot-ai/conformance/popdot-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/popdot-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/popdot-ai/llms/popdot-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popdot-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/popdot-ai/a2a/popdot-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/popdot-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/popdot-ai/mcp/popdot-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/popdot-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/popdot-ai/well-known/popdot-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popdot-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/popdot-ai/well-known/popdot-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/popdot-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/popdot-ai/hosts/popdot-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/popdot-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/popdot-ai/vendors/popdot-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/popdot-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popdot.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popdot.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://developer.popdot.ai/
- group: auth
  href: https://artifacts.apis.io/popdot-ai/security/popdot-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/popdot-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/popdot-ai/security/popdot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popdot-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://popdot.ai/
created: '2026-11-21'
description: Popdot AI rents idle domains to AI agents by the hour, day, or month. Owners keep full ownership and earn recurring revenue with zero maintenance. The platform helps monetize unused domains, offering a free listing and a 90% revenue share paid in USDC on Base.
image: https://popdot.ai/popdot_og.png
layout: provider
mcp_servers:
- description: Remote MCP server at popdot.ai.
  name: Popdot AI MCP Server
  slug: popdot-ai-mcp-yml
modified: '2026-11-21'
name: Popdot AI
nav: Providers
network: true
overview: 'Popdot AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Domain Monetization, Fintech, Marketplace, and Web3.


  Popdot AI''s developer surface includes documentation and 14 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 15.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Popdot AI Domain Security
  slug: popdot-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Popdot AI Vulnerability Disclosure
  slug: popdot-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: popdot-ai
tags:
- Artificial Intelligence
- Domain Monetization
- Fintech
- Marketplace
- Web3
website: https://popdot.ai/
---
