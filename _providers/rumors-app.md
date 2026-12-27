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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Rumors Dating Agentic Access
  operation_count: 5
  slug: rumors-app-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- description: Public API for Rumors Dating providing phrase library, copy counts, and MCP server.
  name: Rumors Public API
  slug: rumors-public-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/rumors-app/agentic-access/rumors-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rumors-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rumors-app/rules/rumors-app-rules.yml
  title: ''
  type: Spectral
  url: rules/rumors-app-rules.yml
- group: design
  href: https://artifacts.apis.io/rumors-app/conformance/rumors-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rumors-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rumors-app/llms/rumors-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rumors-app-llms.txt
- group: other
  href: https://artifacts.apis.io/rumors-app/a2a/rumors-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rumors-app-a2a.yml
- group: build
  href: https://artifacts.apis.io/rumors-app/mcp/rumors-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rumors-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rumors-app/mcp/rumors-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rumors-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rumors-app/well-known/rumors-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rumors-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/rumors-app/hosts/rumors-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rumors-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/rumors-app/vendors/rumors-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rumors-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rumors.app/terms-of-service.html
- group: operate
  title: ''
  type: Support
  url: https://rumors.app/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rumors.app/privacy-policy.html
- group: company
  title: ''
  type: Blog
  url: https://rumors.app/blog/
- group: auth
  href: https://artifacts.apis.io/rumors-app/security/rumors-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rumors-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rumors.app/
created: '2026-11-24'
description: Rumors Dating is an AI‑assisted dating and social discovery platform for adults. It offers personalized recommendations, private communication, safety tools, and AI‑driven features to help users find connections. The service emphasizes privacy, user control, and modern matchmaking technology, positioning itself as a next‑gen social app in the online dating market.
image: https://rumors.app/assets/img/og-cover.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at rumors.app.
  name: Rumors Dating MCP Server
  slug: rumors-app-mcp-yml
modified: '2026-11-24'
name: Rumors Dating
nav: Providers
network: true
overview: 'Rumors Dating is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dating, Artificial Intelligence, Social, Mobile, and Privacy.


  The Rumors Dating catalog on APIs.io includes 1 Spectral governance ruleset.


  Rumors Dating''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Rumors Dating API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: rumors-app-rules
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 15.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rumors Dating Domain Security
  slug: rumors-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rumors-app
tags:
- Dating
- Artificial Intelligence
- Social
- Mobile
- Privacy
website: https://rumors.app/
---
